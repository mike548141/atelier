"""Stdlib-only tests for secretscan (no pytest needed): `python3 -m unittest`.

Every credential-looking literal here is fictional/example-shaped — the point of
the test is the *shape*, not any real value.
"""

import contextlib
import hashlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import pathlib
import re
import unicodedata
import unittest
from pathlib import Path

# 160/320 RC10: runnable by module name from the repo root
# (`python3 -m unittest tools.test_secretscan`), like the other tests.
sys.path.insert(0, str(Path(__file__).resolve().parent))

import secretscan as ss
import memprobe
import test_support_regex as rxsupport
from test_support_verdict import ThreeStateVerdict

REPO_ROOT = Path(__file__).resolve().parent.parent

TOOLS_DIR = Path(__file__).resolve().parent


def scan(text, disabled=frozenset()):
    return ss.scan_text("t", text, disabled)


def rules(text, disabled=frozenset()):
    return {f.rule for f in scan(text, disabled)}


# ===========================================================================
# THE CANARY SUITE — credential SHAPES that must ALWAYS flag.
#
# CONTRACT: a canary going quiet is a DETECTION REGRESSION, never a fixture to
# update casually. If a gate change makes one of these pass clean, the gate
# change is wrong until a principal rules otherwise — do not edit the canary to
# match the new behaviour, and do not delete one to make a suite green.
#
# Why it exists (SF3, ruled 2026-07-28): the acceptance test for the 2026-07-28
# gate change was "re-scan the estate's corpus". That is a sound regression
# floor and an INSUFFICIENT acceptance test — a suppression validated against
# one estate's true secrets (all mixed-class, as it happened) cannot see the
# credential shapes that estate does not hold. SF1 is the live demonstration: a
# new kebab-slug exemption silently un-flagged diceware-style passphrases, and
# the corpus re-scan could not have noticed because no repo held one. This set
# would have caught it — the passphrase canaries below are red at that commit.
#
# The five families are the ruled ones: env-var assignment, hex, base64,
# passphrase, connection string. Adding a family is welcome. Removing one, or
# weakening one, is a decision, not a refactor.
# ===========================================================================
CANARIES = (
    # --- env-var assignment: the single most common shape a real credential
    # takes in compose/.env files. `_` is a word character, which is how every
    # prefixed env var was once exempt (2026-07-28, 15 live assignments).
    ("env-var, prefixed", "REDIS_PASSWORD: Qw82Lmfhtxz47"),
    ("env-var, exported", "export DB_TOKEN=Zx91Kdms4hq82Tvb"),
    ("env-var, camelCase key", "redisPassword: Gk8xQvie2mNfR7pL"),

    # --- hex: single-case hex reads as a git SHA to every variety-based gate,
    # so both leading forms are pinned. Letter-leading was the proven gap
    # (E6c/SF2); digit-leading flagged only by accident of the identifier rule
    # requiring a letter start, which is not a guarantee worth trusting.
    ("hex, digit-leading", "password = 0f3a1c2b4d5e6f7a8b9c0d1e2f3a4b5c"),
    ("hex, letter-leading", "api_key = deadbeefcafef00d0123456789abcdef"),
    ("hex, uppercase", "SECRET_KEY=ABCDEF0123456789ABCDEF0123456789"),

    # --- base64 / base64url key material, assigned and context-free.
    ("base64url, assigned", "client_secret: aB3dE5fG7hJ9kL1mN3pQ5rS7tU9vW1xY3zA5bC7"),
    ("base64, padded blob", "auth_token = QUJDREVGR0hJSktMTU5PUFFSU1RVVldYWVow=="),
    ("base64, context-free blob", "blob aB3dE5fG7hJ9kL1mN3pQ5rS7tU9vW1xY3zA5bC7"),

    # --- passphrase: the SF1 shape. BOTH spellings, because the kebab
    # exemption and its snake twin each swallow one of them.
    ("passphrase, hyphenated", "password=correct-horse-battery-staple"),
    ("passphrase, underscored", "password=correct_horse_battery_staple"),

    # --- connection string: the credential is embedded in a URL, so no key
    # name announces it.
    ("connection string, postgres",
     "DATABASE_URL=postgres://svc:s3cr3tpwd@db.internal:5432/app"),
    ("connection string, amqp", "broker = amqp://worker:Hq83zLmt4x@rabbit:5672/"),

    # --- vendor formats: unambiguous by construction, and the cheapest thing
    # in the tool to break with a regex tidy-up.
    ("vendor, AWS key id", "aws_access_key_id = AKIAIOSFODNN7EXAMPLE"),
    ("vendor, GitHub token", "token: ghp_012345678901234567890123456789abcdef"),
    ("vendor, private-key header", "-----BEGIN OPENSSH PRIVATE KEY-----"),
)


class CanarySuite(unittest.TestCase):
    """Standing detection canaries — see the CONTRACT comment above CANARIES.

    Run beside the corpus re-scan on every gate change. The corpus proves you
    did not break this estate; the canaries prove you did not break detection.
    """

    def test_every_canary_flags(self):
        for name, line in CANARIES:
            with self.subTest(canary=name):
                found = scan(line)
                self.assertTrue(
                    found,
                    f"CANARY WENT QUIET: {name!r} no longer flags. This is a "
                    f"detection regression in the gate, not a stale fixture — "
                    f"fix the gate, do not edit this canary.")

    def test_canary_set_is_not_silently_shrunk(self):
        """Deleting a canary is the easy way to make this suite green again.

        The count is pinned so that doing it has to be deliberate: raise the
        number when you ADD a family, and treat any need to lower it as a
        decision for a principal, with the reason written down.
        """
        self.assertGreaterEqual(len(CANARIES), 16)
        self.assertEqual(len(set(CANARIES)), len(CANARIES), "duplicate canary")


class Named(unittest.TestCase):
    def test_private_key_header(self):
        self.assertIn("private-key-header",
                      rules("-----BEGIN OPENSSH PRIVATE KEY-----"))

    def test_pgp_private_key(self):
        self.assertIn("pgp-private-key",
                      rules("-----BEGIN PGP PRIVATE KEY BLOCK-----"))

    def test_aws_access_key_id(self):
        self.assertIn("aws-access-key-id", rules("id AKIAIOSFODNN7EXAMPLE here"))

    def test_aws_temporary_key(self):
        self.assertIn("aws-access-key-id", rules("ASIAIOSFODNN7EXAMPLE"))

    def test_github_token(self):
        tok = "ghp_012345678901234567890123456789abcdef"
        self.assertIn("github-token", rules(f"gh {tok}"))

    def test_github_pat(self):
        self.assertIn("github-token",
                      rules("github_pat_11ABCDE0123456789_abcdefghij"))

    def test_slack_token(self):
        self.assertIn("slack-token", rules("xoxb-1234567890-abcdefghijklmno"))

    def test_slack_webhook(self):
        self.assertIn("slack-webhook",
                      rules("post to https://hooks.slack.com/services/T00/B00/xyz"))

    def test_google_api_key(self):
        self.assertIn("google-api-key",
                      rules("AIzaSyD-abcdefghijklmnopqrstuvwxyz01234"))

    def test_stripe_key(self):
        self.assertIn("stripe-key", rules("sk_live_0123456789abcdefghijklmn"))

    def test_anthropic_key(self):
        self.assertIn("anthropic-key", rules("sk-ant-api03-abcdefghijklmnopqrst"))

    def test_jwt(self):
        tok = "eyJhbGciOi.eyJzdWIiOi.SflKxwRJSM"
        self.assertIn("jwt", rules(f"auth {tok}"))

    def test_basic_auth_url(self):
        self.assertIn("basic-auth-url",
                      rules("db at postgres://user:s3cr3tpw@host/db"))


class Assigned(unittest.TestCase):
    def test_high_entropy_password(self):
        self.assertIn("assigned-secret",
                      rules('password = "Gk8xQvie2mNfR7pLzW3dTaHb"'))

    def test_api_key_assignment(self):
        self.assertIn("assigned-secret",
                      rules("api_key: 7f3Kd9Lm2Qp8Rt5Vx1Zc4Nb6Wg0Hs"))

    def test_client_secret_hyphen(self):
        self.assertIn("assigned-secret",
                      rules("client-secret=aB3dE5fG7hJ9kL1mN3pQ5rS7"))

    def test_placeholder_not_flagged(self):
        self.assertNotIn("assigned-secret", rules("password = changeme"))
        self.assertNotIn("assigned-secret", rules("token = your-token-here"))

    def test_env_indirection_not_flagged(self):
        self.assertNotIn("assigned-secret", rules("api_key = ${API_KEY}"))
        self.assertNotIn("assigned-secret", rules("secret = $SECRET"))

    def test_tiki_secret_reference_not_flagged(self):
        # the CORRECT pattern — a reference to the secret store, not the secret
        self.assertEqual(set(), rules('psk = "!secret wg_home"'))

    def test_path_value_not_flagged(self):
        self.assertNotIn("assigned-secret",
                         rules("private_key = /etc/ssl/server.key"))

    def test_generic_key_word_not_flagged(self):
        # bare `key`/`id` are too generic to be the secret-name half
        self.assertNotIn("assigned-secret",
                         rules("primary_key = Gk8xQvie2mNfR7pLzW3dTaHb"))

    def test_variable_reference_not_flagged(self):
        # `password=admin_password` passes a variable, not a literal
        self.assertNotIn("assigned-secret",
                         rules("host=h, password=admin_password, port=80"))

    def test_attribute_access_not_flagged(self):
        self.assertNotIn("assigned-secret",
                         rules("auth=(self.conn.username, self.conn.password)"))

    def test_function_call_value_not_flagged(self):
        self.assertNotIn("assigned-secret",
                         rules("password = inv.effective(device).factory_password"))

    def test_mixed_class_identifier_still_flagged(self):
        # an alphanumeric value with the key-material signature is NOT a code ref
        self.assertIn("assigned-secret",
                      rules("password = Gk8xQvie2mNfR7pLzW3dTaHb"))


class BlindSpots2026_07_28(unittest.TestCase):
    """Four ways a REAL credential slipped past this gate, found together on
    2026-07-28 when a live NetBox config scanned clean while the commented-out
    secret-store reference above it was reported high-severity. Each test below
    failed before that day's fix. They are grouped rather than scattered because
    they share one root cause: a suppression rule matching on a FRAGMENT (a word
    boundary, an opening marker, a stray bracket) instead of a whole shape."""

    # A — `_` is a word character, so `\b` never matched between the prefix and
    # the keyword. Every prefixed env var was exempt: 15 live assignments went
    # unflagged across the estate.
    def test_prefixed_env_var_flagged(self):
        self.assertIn("assigned-secret", rules("REDIS_PASSWORD: Qw82Lmfhtxz47"))

    def test_camel_case_key_flagged(self):
        self.assertIn("assigned-secret", rules("redisPassword: Gk8xQvie2mNfR7pL"))

    def test_bypass_still_not_a_password_key(self):
        # the camelCase hump must stay case-SENSITIVE, or `BYPASS` matches `PASS`
        # and re-introduces the false positives the word boundary existed to stop
        self.assertNotIn("assigned-secret", rules("if bypass: SomeValue123abc"))

    # B — the extension requirement meant the secret-store form we WANT people to
    # use was reported as a high-severity secret.
    def test_extensionless_secret_mount_not_flagged(self):
        self.assertNotIn("assigned-secret",
                         rules("SECRET_KEY: /run/secrets/netbox_key"))

    def test_base64_blob_containing_slash_still_flagged(self):
        # a path-shaped exemption must not become a way to smuggle key material
        self.assertIn("assigned-secret",
                      rules("password: /aB3dE5fG7hJ9kL1mN3pQ5rS7tU9vW1xY3zA5bC7/x"))

    # C — an OPENING templating marker anywhere in a value wrote it off as a
    # template. A random key containing the two characters `$(` was exempt.
    # The value below is SYNTHETIC — same shape as the live key that exposed
    # this (symbol-rich, `$(` and unbalanced parens, no closing brace), never
    # the value itself. Quoting a real credential to prove a scanner catches
    # real credentials would leak it into a public repo.
    def test_real_key_containing_unclosed_template_marker_flagged(self):
        self.assertIn("assigned-secret",
                      rules("SECRET_KEY: k(z)4tPwqBn$(_x7M2v9c(HdRuLjjbse31"
                            "y5TgKmpa%2QW#n!8ZX@+U6Fh1B"))

    def test_closed_template_still_not_flagged(self):
        self.assertNotIn("assigned-secret", rules("password: ${DB_PASSWORD}"))
        self.assertNotIn("assigned-secret", rules("password: $(vault read pw)"))

    # D — same fragment bug in the code-reference test: a stray `(` or `)`
    # anywhere meant "function call".
    def test_stray_bracket_in_key_material_flagged(self):
        self.assertIn("assigned-secret", rules("password: Gk8(Qvie2mNfR7pLzW3d"))

    def test_genuine_call_still_not_flagged(self):
        self.assertNotIn("assigned-secret", rules("password: get_secret()"))

    # The three false positives the fix itself introduced, caught by re-scanning
    # the estate before landing. Each is a shape the old stray-bracket test had
    # been quietly absorbing.
    def test_js_function_expression_not_flagged(self):
        # vendored minified JS: `password:function(a){return a.nodeName…}`
        self.assertNotIn("assigned-secret",
                         rules("password:function(a){return a.nodeName}"))
        self.assertNotIn("assigned-secret",
                         rules("const token = Buffer.from(JSON.stringify({"))

    def test_kebab_case_enum_not_flagged(self):
        self.assertNotIn("assigned-secret",
                         rules('_home(require_message_auth="yes-access-request")'))

    def test_prose_after_key_word_not_flagged(self):
        self.assertNotIn("assigned-secret",
                         rules("# without password= (live-proven 2026-07-04); and"))


class LowVarietyIsNotInnocence(unittest.TestCase):
    """E6c — in credential-key context, low character variety is NOT evidence
    of innocence (ruled 2026-07-28, generalising the SF1+SF2 carve-outs).

    Every suppression in the assigned path reads low variety as innocence: the
    identifier rule, the slug rule, the mixed-class hoist, the entropy floor.
    That is sound with no context and unsound once a key name has said
    "credential" — the key name has already done the filtering.

    THE SIX-SHAPE PROBE, reconstructed. Mike ruled on a live probe of six
    credential-shaped assignments: four passed CLEAN before this change — both
    passphrase spellings and both letter-leading hex values — while only the
    digit-leading hex and the mixed-class password flagged. All six flag now.
    Re-run against `secretscan.py` before this change and the four marked below
    are red legs.
    """

    # --- probe 1/6: flagged before, by accident of the identifier rule
    # requiring a letter/underscore start. Pinned so the accident becomes a
    # guarantee.
    def test_probe_digit_leading_hex(self):
        self.assertIn("assigned-secret",
                      rules("password = 0f3a1c2b4d5e6f7a8b9c0d1e2f3a4b5c"))

    # --- probe 2/6 and 3/6: RED LEGS. Letter-leading hex was the proven gap —
    # roughly 6 in 16 random hex keys start with a letter.
    def test_probe_letter_leading_hex(self):
        self.assertIn("assigned-secret",
                      rules("api_key = deadbeefcafef00d0123456789abcdef"))

    def test_probe_letter_leading_hex_env_var(self):
        self.assertIn("assigned-secret",
                      rules("DB_PASSWORD=abcdef0123456789abcdef0123456789"))

    # --- probe 4/6 and 5/6: RED LEGS. The SF1 shape. The kebab exemption
    # un-flagged the hyphenated spelling; the identifier rule had long exempted
    # the snake twin. Both are diceware shapes real people really use.
    def test_probe_hyphenated_passphrase(self):
        self.assertIn("assigned-secret",
                      rules("password=correct-horse-battery-staple"))

    def test_probe_underscored_passphrase(self):
        self.assertIn("assigned-secret",
                      rules("password=correct_horse_battery_staple"))

    # --- probe 6/6: the control — flagged before and still flags.
    def test_probe_mixed_class_password(self):
        self.assertIn("assigned-secret",
                      rules("password = Gk8xQvie2mNfR7pLzW3dTaHb"))

    # --- the generalisation: shapes the ruling did not have to enumerate but
    # which are the same error. E6c is a rule, not two carve-outs.
    def test_uppercase_hex_value(self):
        self.assertIn("assigned-secret",
                      rules("SECRET_KEY=ABCDEF0123456789ABCDEF0123456789"))

    def test_base32_seed_value(self):
        # a TOTP seed: uppercase + digits, no lowercase → identifier-shaped to
        # every variety gate
        self.assertIn("assigned-secret",
                      rules("totp_secret: JBSWY3DPEHPK3PXPJBSWY3DPEHPK3PXP"))

    def test_all_lowercase_key_material(self):
        self.assertIn("assigned-secret",
                      rules("auth_token = qwertzuiopasdfghjklyxcvbnmqwertz"))

    def test_five_word_passphrase(self):
        self.assertIn("assigned-secret",
                      rules("passphrase: staple-battery-horse-correct-blue"))

    # --- the blocking set only WIDENS: everything the suppressions exist for
    # still passes. The discriminator is whole shape (length, part count), not
    # character variety.
    def test_code_reference_still_not_flagged(self):
        self.assertNotIn("assigned-secret",
                         rules("host=h, password=admin_password, port=80"))
        self.assertNotIn("assigned-secret",
                         rules("password = inv.effective(device).factory_password"))
        self.assertNotIn("assigned-secret", rules("password: get_secret()"))

    def test_three_part_slug_still_not_flagged(self):
        # `yes-access-request` and `require_message_auth` are names. Four parts
        # is the line, and it is the ruled one.
        self.assertNotIn("assigned-secret",
                         rules('_home(require_message_auth="yes-access-request")'))

    def test_placeholder_wins_over_the_carve_out(self):
        # placeholder/indirection/path are statements about what a value is
        # FOR, not about its variety, so they stay above E6c.
        self.assertNotIn("assigned-secret",
                         rules("password = changeme-changeme-changeme-changeme"))
        self.assertNotIn("assigned-secret",
                         rules("password = example-value-goes-here"))
        self.assertNotIn("assigned-secret", rules("password: ${DB_PASSWORD}"))
        self.assertNotIn("assigned-secret",
                         rules("SECRET_KEY: /run/secrets/netbox_key"))

    def test_context_free_blocking_set_is_unchanged(self):
        # E6c is scoped to credential-key context; nothing it did makes a bare
        # git SHA in prose BLOCK, because nothing named it a credential.
        #
        # CONTRACT CHANGED DELIBERATELY, 2026-08-06 (E6b). This test read
        # `assertEqual(set(), ...)` — no finding of any kind — which was the
        # right assertion while `block` was the only response a finding could
        # carry. E6b gives the context-free path a second response, and the git
        # SHA is precisely what it reports: E6c's own comment said "in the
        # context-free net (where they do live) nothing changes", and E6b is the
        # ruled change. So the claim is narrowed to the one E6c actually made —
        # the CRY-WOLF case stays out of the gate — and the advisory half is
        # asserted a few lines down rather than left unpinned.
        for line in ("commit 9f3a1c2b4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f90",
                     "sha256 deadbeefcafef00d0123456789abcdef"):
            self.assertEqual([], [f.rule for f in scan(line) if f.blocks], line)
        # The passphrase shape stays SILENT context-free — not advisory either.
        # Four-part kebab slugs are everywhere in prose and filenames, so
        # widening to them would be the cry-wolf tax the tier exists to avoid,
        # and E6b widened the alphanumeric-run shape only.
        self.assertEqual(set(), rules("slug: correct-horse-battery-staple"))


class HighEntropy(unittest.TestCase):
    def test_mixed_class_blob_flagged(self):
        self.assertIn("high-entropy",
                      rules("blob aB3dE5fG7hJ9kL1mN3pQ5rS7tU9vW1xY3zA5bC7"))

    def test_git_sha_not_flagged(self):
        # single-case hex → excluded by the mixed-class requirement
        self.assertNotIn("high-entropy",
                         rules("9f3a1c2b4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f90"))

    def test_allcaps_constant_not_flagged(self):
        self.assertNotIn("high-entropy",
                         rules("CONST ABCDEFGHIJKLMNOPQRSTUVWXYZ012345"))

    def test_short_token_not_flagged(self):
        self.assertNotIn("high-entropy", rules("id aB3dE5fG"))

    def test_url_path_not_flagged(self):
        # `/` is not in the token class, so a URL path can't form one long span
        self.assertNotIn("high-entropy",
                         rules('url = "https://github.com/someUser42/repo/blob/main/CHANGELOG.md"'))

    def test_ssh_public_key_not_flagged(self):
        self.assertNotIn("high-entropy",
                         rules("sshkey: ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIE4y7EHsSkv3kR1TE1iLzJfjUMR"))

    def test_public_key_field_not_flagged(self):
        self.assertNotIn("high-entropy",
                         rules("public_key: ANS5EE79aBcDeFgHiJkLmNoPqRsTuVwXyZ012345678="))


class UrlEntropyExclusion(unittest.TestCase):
    """320/290, defect 1 — a published URL is not a credential.

    A documentation link's path commonly hyphenates several words into one
    segment, which is exactly `HIGH_ENTROPY_RX`'s shape (32+ mixed-class
    characters, no separator) — so a rigorously-sourced document blocked on
    its own citations. Filed from a private child via `PROPAGATION.md`
    § *Pointing up*, reproduced here rather than taken on report.
    """

    def test_hyphenated_doc_path_not_flagged(self):
        self.assertEqual(
            set(), rules("doc: https://docs.example.org/guides/how-to-"
                         "Configure-OAuth2-Bearer-Tokens-For-Api"))

    def test_nested_hyphenated_path_segment_not_flagged(self):
        self.assertEqual(
            set(), rules("source: https://docs.example.org/guides/nested/"
                         "nginx-Reverse-Proxy-Setup-With-TLS13-And-HSTS-"
                         "Enabled-Headers-Guide"))

    def test_the_bare_segment_alone_would_have_flagged(self):
        # Proves the exclusion is doing real work rather than describing a
        # shape that was already clean — the same discipline as the
        # fingerprint/public-key carve-outs' own "alone" control tests.
        self.assertIn(
            "high-entropy",
            rules("plain text: how-to-Configure-OAuth2-Bearer-Tokens-For-"
                 "Api-Requests-Now"))

    def test_bare_high_entropy_token_with_no_url_still_flagged(self):
        # The carve-out must not have widened past URL shapes: an ordinary
        # high-entropy blob with no scheme anywhere on the line is unaffected.
        self.assertIn("high-entropy",
                      rules("blob aB3dE5fG7hJ9kL1mN3pQ5rS7tU9vW1xY3zA5bC7"))

    def test_query_string_token_still_caught_by_assigned_rule(self):
        # The item's own requirement: a credential in a URL query string must
        # STILL be caught by whichever rule catches it today. The
        # assigned-secret rule runs over the whole line regardless of URL
        # shape and is unaffected by this exclusion.
        fs = scan("GET https://api.example.com/v1/data?token="
                 "aB3dE5fG7hJ9kL1mN3pQ5rS7tU9vW1xY3z")
        self.assertEqual(["assigned-secret"], [f.rule for f in fs])
        self.assertTrue(all(f.blocks for f in fs))

    def test_query_string_api_key_still_caught_by_assigned_rule(self):
        fs = scan('curl "https://api.example.com/v1/data?api_key='
                 'aB3dE5fG7hJ9kL1mN3pQ5rS7tU9vW1xY3z"')
        self.assertEqual(["assigned-secret"], [f.rule for f in fs])
        self.assertTrue(all(f.blocks for f in fs))

    def test_bare_scheme_glued_to_a_secret_with_no_host_still_flagged(self):
        # Evasion probe named in the item: a mere `http://` prefix glued to a
        # real-looking secret must not buy suppression for free. `URL_RX`
        # requires the run after `://` to contain a `.` or `/` — host/path
        # shape — so a bare scheme with nothing resembling a host is not
        # treated as a URL at all, and the value behind it is still scored.
        self.assertIn(
            "high-entropy",
            rules("http://Gk8xQvie2mNfR7pLzW3dTaHbXy4Wz9Qm"))

    def test_userinfo_token_is_never_inside_the_url_span(self):
        # 160/320 RC2: a token between `://` and an at-sign is a user name or
        # password. It was inside the excluded span and passed; it blocks now,
        # with and without a path, and the host+path after it stays excluded.
        token = "Gk8xQvie2mNfR7pLzW3dTaHbQ9rT4uWx"
        for line in ("clone https://%s@git.example.com/repo" % token,
                     "get ftp://%s@files.example.com" % token):
            self.assertIn("high-entropy", rules(line), line)
        self.assertEqual(
            set(), rules("see https://user@docs.example.org/guides/how-to-"
                         "Configure-OAuth2-Bearer-Tokens-For-Api"))
        # An at-sign in the path is not userinfo: the path stays excluded.
        self.assertEqual(
            set(), rules("https://docs.example.org/@team/how-to-Configure-"
                         "OAuth2-Bearer-Tokens-For-Api"))

    def test_url_with_a_dot_but_no_credential_intent_still_excluded(self):
        # A realistic vendor publication path (dated upload, government
        # style) — the third shape the item's own table measured.
        self.assertEqual(
            set(), rules("https://gov.example.govt.nz/publications/2026/"
                         "Budget-Statement-Appendix-C-Detailed-Tables-And-"
                         "Notes-Final"))

    def test_url_token_suppression_is_counted(self):
        # Rule (b) of `method/GUARDS.md`: every suppression this file makes
        # is counted, never silent — the same contract as the fingerprint and
        # public-key-line carve-outs beside it.
        tally = ss.Tally()
        ss.scan_text(
            "t", "https://docs.example.org/guides/how-to-Configure-OAuth2-"
                "Bearer-Tokens-For-Api\n", frozenset(), tally)
        self.assertEqual(1, tally.url_tokens)
        self.assertIn("1 by published-url token", tally.summary())

    def test_zero_count_is_still_printed(self):
        self.assertIn("0 by published-url token", ss.Tally().summary())


class UrlExclusionScopedToHostAndPath(unittest.TestCase):
    """320/290, tightened before merge on a coordinator's ruling.

    The first cut of the URL exclusion suppressed the WHOLE matched run,
    query string and fragment included — and a signed-URL query value is
    exactly where a credential lives in practice (`?sig=`, `?token=` on a
    presigned download link; `#access_token=` on an OAuth implicit-grant
    redirect). Tightened so the exclusion stops at the URL's first `?` or
    `#`: only the scheme+host+path portion is excluded, and everything from
    the separator onward stays a live entropy candidate exactly as if the
    URL prefix in front of it did not exist.

    Fixing this also surfaced a second, independent, pre-existing gap:
    `HIGH_ENTROPY_RX`'s lookbehind excluded `=` from a token's own class,
    which meant NO `key=value` assignment under an unrecognised key name —
    URL query or not — could ever start a match; `?sig=<value>` hit this as
    well as the (now-fixed) URL scope. That lookbehind fix is monotonic (it
    can only surface a match a preceding `=` used to hide, never remove one
    that already fired), so it does not touch `BlockingSetNeverShrinks`.
    """

    def test_query_string_sig_value_flags(self):
        # The coordinator's own example: a signed-URL query credential under
        # a key name secretscan does not recognise (`sig`, not `token`/
        # `api_key`/…) has no assigned-secret path to fall back on — the
        # context-free net is the ONLY thing that can catch it, and before
        # this fix it was invisible to that too (both the URL scope AND the
        # `=`-lookbehind gap hid it).
        fs = scan("https://api.example.com/download?sig="
                 "aB3dE5fG7hJ9kL1mN3pQ5rS7tU9vW1xY3z")
        self.assertIn("high-entropy", {f.rule for f in fs})
        self.assertTrue(any(f.blocks for f in fs))

    def test_fragment_value_flags(self):
        # An OAuth implicit-grant style redirect puts the credential after
        # `#`, never `?` — the same live-candidate rule must apply there too.
        fs = scan("https://app.example.com/reset#"
                 "aB3dE5fG7hJ9kL1mN3pQ5rS7tU9vW1xY3z")
        self.assertIn("high-entropy", {f.rule for f in fs})
        self.assertTrue(any(f.blocks for f in fs))

    def test_long_hyphenated_doc_path_with_no_query_still_passes(self):
        # The tightening must not have reopened defect 1: a URL with no query
        # or fragment at all is still fully excluded end to end.
        self.assertEqual(
            set(), rules("doc: https://docs.example.org/guides/how-to-"
                         "Configure-OAuth2-Bearer-Tokens-For-Api"))

    def test_host_and_path_before_the_query_are_still_excluded(self):
        # Only the query/fragment stop being excluded — the host+path prefix
        # in front of a query credential is still not itself scored, so the
        # ONE finding on this line is the query value, not the hostname.
        fs = scan("https://api.example.com/download?sig="
                 "aB3dE5fG7hJ9kL1mN3pQ5rS7tU9vW1xY3z")
        self.assertEqual(1, len(fs))

    def test_query_key_value_assignment_gap_is_general_not_url_specific(self):
        # The `=`-lookbehind half of this fix is not a URL mechanism at all —
        # it applies wherever an unrecognised key is assigned a high-entropy
        # value with '=', proven here with no URL/scheme anywhere on the line.
        self.assertIn("high-entropy",
                      rules("sig=aB3dE5fG7hJ9kL1mN3pQ5rS7tU9vW1xY3z"))

    def test_url_suppression_still_counted_up_to_the_query(self):
        # A short domain+path like `api.example.com/download` never forms a
        # 32+ char entropy candidate on its own (`.`/`/` break it into
        # shorter pieces) — nothing there to suppress. Pair the hyphenated
        # path shape from defect 1 with a query credential so BOTH halves
        # have something to count: the path segment is still one suppressed
        # URL token, and the query value is a live finding, not a suppression.
        tally = ss.Tally()
        findings = ss.scan_text(
            "t", "https://docs.example.org/guides/how-to-Configure-OAuth2-"
                "Bearer-Tokens-For-Api?sig=aB3dE5fG7hJ9kL1mN3pQ5rS7tU9vW1xY3z\n",
            frozenset(), tally)
        self.assertEqual(1, tally.url_tokens)
        self.assertEqual(["high-entropy"], [f.rule for f in findings])


class AdvisoryTier(unittest.TestCase):
    """E6b — a second response, and the coverage it buys.

    The item's own test, which the roadmap asked to be tested rather than
    assumed: *does an advisory tier weaken the gate?* The answer has two halves
    and both are pinned below — the blocking set is byte-for-byte unchanged
    (`BlockingSetNeverShrinks`), and the tier only ever ADDS findings that did
    not exist before.
    """

    # Shapes that were SILENT before the tier and are now reported. Each is a
    # single-case run at key-material length: exactly what `HIGH_ENTROPY_RX`'s
    # mixed-class requirement excluded, which the E6 intent cold pass (EI4)
    # named as the real narrowing site.
    WIDENED = (
        ("lowercase hex, 40 (git SHA / sha1)",
         "commit 9f3a1c2b4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f90"),
        ("lowercase hex, 64 (sha256 digest / hex-encoded key)",
         "digest 4a44dc15364204a80fe80e9039455cc1608281820fe2b24f1e5233ade6af1dd5"),
        ("uppercase hex", "CONST DEADBEEFCAFEF00D0123456789ABCDEF0123456789ABCDEF01"),
        ("uppercase alnum (base32 seed, no key name)",
         "seed JBSWY3DPEHPK3PXPJBSWY3DPEHPK3PXP"),
        ("lowercase alnum", "blob qwertzuiopasdfghjklyxcvbnmqwertz"),
        ("all-caps constant at length",
         "CONST ABCDEFGHIJKLMNOPQRSTUVWXYZ012345"),
    )

    def test_widened_shapes_are_reported(self):
        for name, line in self.WIDENED:
            with self.subTest(shape=name):
                found = scan(line)
                self.assertTrue(found, f"{name}: reported nothing at all")
                self.assertEqual([ss.LOW_VARIETY_RULE], [f.rule for f in found])

    def test_widened_shapes_never_block(self):
        for name, line in self.WIDENED:
            with self.subTest(shape=name):
                self.assertEqual([], [f.rule for f in scan(line) if f.blocks])

    def test_findings_default_to_blocking(self):
        """A rule that forgets to state its response must fail INTO the gate."""
        f = ss.Finding("t", 1, "r", "named", "high", "x")
        self.assertEqual(ss.RESPONSE_BLOCK, f.response)
        self.assertTrue(f.blocks)

    def test_advisory_only_run_exits_zero(self):
        findings = scan("commit 9f3a1c2b4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f90")
        self.assertTrue(findings)
        self.assertFalse(any(f.blocks for f in findings))

    def test_short_run_still_silent(self):
        # The length bar is E6c's ruled 32, not a number fitted to this tree.
        self.assertEqual(set(), rules("commit 9f3a1c2b4d5e6f7a"))

    def test_placeholder_is_not_even_advisory(self):
        self.assertEqual(set(), rules("x xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"))
        self.assertEqual(set(), rules("v exampleexampleexampleexampleexample"))

    def test_public_key_line_is_not_even_advisory(self):
        self.assertEqual(
            set(),
            rules("sshkey: ssh-ed25519 aaaac3nzac1lzdi1nte5aaaaie4y7ehsskv3kr1te1"))

    def test_allow_marker_reaches_the_advisory_rule_by_name(self):
        # Rule (a) of GUARDS.md: the narrowest allowance that covers the case.
        line = ("commit 9f3a1c2b4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f90"
                f"  # secretscan:allow:{ss.LOW_VARIETY_RULE}: a commit id")
        self.assertEqual([], scan(line))

    def test_disable_reaches_the_advisory_rule(self):
        self.assertIn(ss.LOW_VARIETY_RULE, ss.ALL_RULES)
        self.assertEqual(
            set(), rules("commit 9f3a1c2b4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f90",
                         frozenset({ss.LOW_VARIETY_RULE})))

    def test_disabling_advisory_leaves_the_blocking_net_alone(self):
        self.assertIn("high-entropy",
                      rules("blob aB3dE5fG7hJ9kL1mN3pQ5rS7tU9vW1xY3zA5bC7",
                            frozenset({ss.LOW_VARIETY_RULE})))

    def test_a_blocking_hit_wins_dedupe_over_an_advisory_hit(self):
        # The same 32-char hex run is BOTH an assigned-secret (blocking, E6c)
        # and a low-variety context-free run (advisory). Reported once, as the
        # blocking finding — a line that blocks must never also appear in the
        # advisory list, where a reader could take it for the whole story.
        fs = scan("api_key = deadbeefcafef00d0123456789abcdef")
        self.assertEqual(["assigned-secret"], [f.rule for f in fs])
        self.assertTrue(all(f.blocks for f in fs))


class AdvisoryRender(unittest.TestCase):
    """The reader must never mistake an advisory finding for a blocking one.

    That is a claim about OUTPUT, so it is tested on output. EI1's warning was
    that an advisory finding nobody reads is cover rather than coverage; a block
    that reads like the blocking block is the same failure by another route.
    """

    def _advisory(self):
        return scan("commit 9f3a1c2b4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f90")

    def test_clean_run_with_advisory_still_says_clean(self):
        out = ss.render_human(self._advisory(), ss.Tally())
        self.assertIn("✓ secretscan clean", out)
        self.assertNotIn("commit blocked", out)

    def test_advisory_block_states_it_does_not_block(self):
        out = ss.render_human(self._advisory(), ss.Tally())
        self.assertIn("none of these blocked anything", out)
        self.assertIn("🟡", out)
        self.assertIn(ss.LOW_VARIETY_RULE, out)

    def test_advisory_never_wears_the_blocking_markers(self):
        out = ss.render_human(self._advisory(), ss.Tally())
        for blocking_marker in ("✗", "commit blocked"):
            self.assertNotIn(blocking_marker, out)

    def test_both_kinds_together_stay_separable(self):
        findings = scan("aws AKIAIOSFODNN7EXAMPLE") + self._advisory()
        out = ss.render_human(findings, ss.Tally())
        self.assertIn("✗ secretscan: 1 finding(s) — commit blocked.", out)
        self.assertIn(f"{ss.ADVISORY_COUNT_PREFIX} 1 finding(s)", out)
        # The blocking count must not absorb the advisory one.
        self.assertNotIn("2 finding(s) — commit blocked", out)

    def test_count_line_is_machine_readable_for_the_board(self):
        out = ss.render_human(self._advisory(), ss.Tally())
        self.assertIn(f"{ss.ADVISORY_COUNT_PREFIX} 1 finding(s)", out)

    def test_zero_advisory_still_prints_the_count(self):
        """The known-zero rule, and the board's drift guard.

        A count line printed only when non-zero makes "no line" ambiguous
        between nothing-found and wording-drifted — and floor.py's board reads
        this line. Printing the zero is what turns a vanished count into a
        visible defect instead of a quiet green."""
        out = ss.render_human([], ss.Tally())
        self.assertIn(f"{ss.ADVISORY_COUNT_PREFIX} 0 finding(s)", out)
        self.assertNotIn("🟡", out)     # no detail block with nothing to detail


class BlockingSetNeverShrinks(unittest.TestCase):
    """The E6b invariant, pinned as an invariant rather than argued in prose.

    CONTRACT: every input here exited NON-ZERO before the advisory tier existed
    and must exit non-zero after it, with the same rule firing. A line moving
    from this set into the advisory set is a gate weakening — it is a decision
    for a principal, never a test edit.

    E3 is the ONE ruled subtraction (2026-08-04, Mike) and it is scoped to a
    whole shape that is public material by definition; `Fingerprints` below
    pins both of its directions.
    """

    def test_every_canary_still_blocks(self):
        # The canary suite proves detection; this proves the RESPONSE those
        # canaries earn did not quietly soften underneath them.
        for name, line in CANARIES:
            with self.subTest(canary=name):
                self.assertTrue(
                    any(f.blocks for f in scan(line)),
                    f"{name!r} still reports, but no longer BLOCKS — the "
                    f"advisory tier has absorbed a blocking finding.")

    def test_mixed_class_entropy_blob_still_blocks(self):
        fs = scan("blob aB3dE5fG7hJ9kL1mN3pQ5rS7tU9vW1xY3zA5bC7")
        self.assertEqual(["high-entropy"], [f.rule for f in fs])
        self.assertTrue(all(f.blocks for f in fs))

    def test_assigned_low_variety_still_blocks_not_advises(self):
        # E6c's carve-outs live in ASSIGNED context and are blocking findings.
        # The advisory tier must not have captured them on its way past.
        for line in ("api_key = deadbeefcafef00d0123456789abcdef",
                     "password=correct-horse-battery-staple",
                     "SECRET_KEY=ABCDEF0123456789ABCDEF0123456789"):
            with self.subTest(line=line):
                fs = scan(line)
                self.assertEqual(["assigned-secret"], [f.rule for f in fs])
                self.assertTrue(all(f.blocks for f in fs))


class Fingerprints(unittest.TestCase):
    """E3 — public-key fingerprints are public material and are suppressed.

    RULED 2026-08-04 (Mike): suppress the shape, whole-shape never fragment,
    with canaries BOTH directions so the suppression cannot quietly widen. The
    second direction is the one that matters: a value that merely resembles a
    fingerprint, or wears its prefix, is a credential until its whole shape says
    otherwise.

    Every value below is synthetic. A fingerprint is not itself sensitive, but
    quoting a real one would tie this public repo to a real key, and the shape
    is the entire point of the test.
    """

    # Synthetic 43-char base64 bodies — the length ssh-keygen prints for a
    # SHA-256 digest (32 bytes, unpadded base64).
    FP256 = "aB3dE5fG7hJ9kL1mN3pQ5rS7tU9vW1xY3zA5bC7dE9f"
    FPMD5 = "16:27:ac:a5:76:28:2d:36:63:1b:56:4d:eb:df:a6:48"

    def test_fixture_body_is_the_real_fingerprint_length(self):
        """If this drifts, every suppression test below proves nothing."""
        self.assertEqual(43, len(self.FP256))

    # --- direction 1: the shape is suppressed, and would otherwise have blocked
    def test_sha256_fingerprint_alone_is_suppressed(self):
        self.assertEqual([], scan(f"SHA256:{self.FP256}"))

    def test_sha256_fingerprint_in_a_keygen_line_is_suppressed(self):
        self.assertEqual([], scan(f"2048 SHA256:{self.FP256} user@host (RSA)"))

    def test_the_body_alone_would_have_blocked(self):
        # Proves the suppression is doing real work rather than describing a
        # line that was already clean.
        self.assertIn("high-entropy", rules(f"blob {self.FP256}"))

    def test_md5_hex_fingerprint_is_recognised_both_spellings(self):
        self.assertEqual([], scan(f"MD5:{self.FPMD5}"))
        self.assertEqual([], scan(f"fingerprint {self.FPMD5}"))
        self.assertTrue(ss.FINGERPRINT_RX.search(f"MD5:{self.FPMD5}"))
        self.assertTrue(ss.FINGERPRINT_RX.search(self.FPMD5))

    def test_suppression_is_counted_never_silent(self):
        # GUARDS.md rule (b): find first, subtract second, and report the
        # subtraction. A carve-out nobody can see growing is the failure mode.
        tally = ss.Tally()
        ss.scan_text("t", f"host key SHA256:{self.FP256}\n", frozenset(), tally)
        self.assertEqual(1, tally.fingerprints)
        self.assertIn("1 public-key fingerprint(s)", tally.summary())

    def test_zero_count_is_still_printed(self):
        self.assertIn("0 public-key fingerprint(s)", ss.Tally().summary())

    # --- direction 2: a NEAR-fingerprint that is a credential must still flag.
    # This is the half that stops the carve-out widening in silence.
    def test_wrong_body_length_still_blocks(self):
        for body in (self.FP256 + "ZZZZ", self.FP256[:-6]):
            with self.subTest(length=len(body)):
                fs = scan(f"SHA256:{body}")
                self.assertTrue(any(f.blocks for f in fs),
                                "a SHA256: prefix is not a fingerprint on its own")

    def test_prefix_without_the_separator_still_blocks(self):
        self.assertTrue(any(f.blocks for f in scan(f"SHA256{self.FP256}")))

    def test_a_credential_under_a_key_name_still_blocks(self):
        # The carve-out lives on the context-free entropy path only. A value a
        # key name has already called a credential is never reached by it.
        self.assertIn("assigned-secret",
                      rules("api_key = Gk8xQvie2mNfR7pLzW3dTaHbXy4Wz9Qm"))

    def test_a_fingerprint_shaped_value_under_a_credential_key_blocks(self):
        """AB1. The composite `key: SHA256:<body>` gives the assigned rule a
        value of just `SHA256` (its class stops at ':'), so the key name never
        saw the body; the carve-out then ate the body and the line scanned fully
        clean. The prior test's claim held only for values the key regex can
        capture whole. A credential-named key on the line now switches the
        carve-out off for that line, so the body reaches the entropy net."""
        for line in (f"api_key: SHA256:{self.FP256}",
                     f"password = SHA256:{self.FP256}",
                     f'{{"token": "SHA256:{self.FP256}"}}',
                     f"REDIS_PASSWORD='SHA256:{self.FP256}'",
                     f"client_secret: sha256:{self.FP256}"):
            with self.subTest(line=line):
                fs = scan(line)
                self.assertTrue(any(f.blocks for f in fs), line)
                self.assertIn("high-entropy", [f.rule for f in fs])

    def test_a_fingerprint_beside_a_credential_key_is_not_counted_suppressed(self):
        tally = ss.Tally()
        ss.scan_text("t", f"api_key: SHA256:{self.FP256}\n", frozenset(), tally)
        self.assertEqual(0, tally.fingerprints)

    def test_a_fingerprint_in_prose_context_is_still_suppressed(self):
        """The other direction: the ruling (fingerprints in prose context stop
        blocking) is intact. Key names that merely CONTAIN a credential word
        (`key_fingerprint`, `token_fingerprint`) are not credential keys."""
        for line in (f"key_fingerprint: SHA256:{self.FP256}",
                     f"ssh_host_key_fingerprint = SHA256:{self.FP256}",
                     f"token_fingerprint: SHA256:{self.FP256}",
                     f"The host key is SHA256:{self.FP256}; verify it."):
            with self.subTest(line=line):
                self.assertEqual([], scan(line))

    def test_suppressions_are_located_not_only_counted(self):
        """AB3. A reader who sees the count grow can find which lines grew it:
        human output and JSON both carry path:line, bounded, count exact."""
        tally = ss.Tally()
        text = (f"one\nhost key SHA256:{self.FP256}\n"
                f"two\nhost key SHA256:{self.FP256}\n")
        ss.scan_text("keys.txt", text, frozenset(), tally)
        self.assertEqual([("keys.txt", 2), ("keys.txt", 4)], tally.fingerprint_at)
        out = ss.render_human([], tally)
        self.assertIn("public-key fingerprint(s) suppressed at: "
                      "keys.txt:2, keys.txt:4", out)
        # zero suppressions print no extra line
        self.assertNotIn("suppressed at:", ss.render_human([], ss.Tally()))

    def test_two_on_one_line_say_why_the_count_exceeds_the_list(self):
        """160/1220 TL11: a count of 3 beside two places, with no word why."""
        tally = ss.Tally()
        ss.scan_text("k.txt", f"SHA256:{self.FP256} SHA256:{self.FP256}\n"
                              f"host key SHA256:{self.FP256}\n", frozenset(), tally)
        self.assertEqual((3, 2), (tally.fingerprints, len(tally.fingerprint_at)))
        self.assertIn("suppressed at: k.txt:1, k.txt:2 (3 on 2 line(s): a line with "
                      "more than one is listed once)", ss.render_human([], tally))

    def test_the_location_list_is_bounded_and_the_count_stays_exact(self):
        tally = ss.Tally()
        cap = ss.FINGERPRINT_LOCATIONS_CAP
        n = cap + 7
        text = "".join(f"host key SHA256:{self.FP256}\n" for _ in range(n))
        ss.scan_text("k.txt", text, frozenset(), tally)
        self.assertEqual(n, tally.fingerprints)
        self.assertEqual(cap, len(tally.fingerprint_at))
        self.assertIn("count above is exact", ss.render_human([], tally))

    def test_the_json_carries_the_fingerprint_locations(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "keys.txt"
            p.write_text(f"host key SHA256:{self.FP256}\n")
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                ss.main(["--root", d, "--json", str(p)])
        sup = json.loads(buf.getvalue())["suppressed"]
        self.assertEqual(1, sup["public_key_fingerprints"])
        self.assertEqual([{"path": "keys.txt", "line": 1}],
                         sup["public_key_fingerprint_locations"])

    def test_a_vendor_token_beside_a_fingerprint_still_blocks(self):
        fs = scan(f"SHA256:{self.FP256} AKIAIOSFODNN7EXAMPLE")
        self.assertEqual(["aws-access-key-id"], [f.rule for f in fs])

    def test_short_hex_pair_run_is_not_a_fingerprint(self):
        # Fifteen pairs, not sixteen — a MAC address or a truncated dump is
        # not a digest, and the whole-shape rule is what says so.
        short = ":".join(["ab"] * 15)
        self.assertIsNone(ss.FINGERPRINT_RX.search(short))

    def test_private_key_header_is_untouched_by_the_public_carve_out(self):
        self.assertIn("private-key-header",
                      rules("-----BEGIN OPENSSH PRIVATE KEY-----"))


class PublicKeyLineIsCounted(unittest.TestCase):
    """The `PUBLIC_KEY_RX` line carve-out, brought under rule (b) 2026-08-09.

    It was the last silent subtraction in the tool: a line naming public key
    material had its whole entropy pass skipped, so the spans it wrote off
    appeared in no tally and a clean tick could not be told apart from a growing
    pile of write-offs. Both halves are pinned here — the suppression still
    suppresses (it is a real allowance, not a formality), and it is now counted.

    Bodies are synthetic. A public key is publishable by definition, but
    quoting a real one would tie this public repo to a real key, and the shape
    is the whole point.
    """

    # Mixed-class, 32+, entropy well over the floor — a blocking hit anywhere
    # the carve-out does not reach. `test_the_body_alone_would_block` is the
    # control that keeps that claim honest.
    BODY = "AAAAC3NzaC1lZDI1NTE5AAAAIQvie2mNfR7pLzW3dTaHbXk8u"

    # --- direction 1: still suppressed, and the suppression does real work
    def test_the_body_alone_would_block(self):
        self.assertIn("high-entropy", rules(f"blob {self.BODY}"))

    def test_public_key_line_still_suppresses(self):
        for line in (f"ssh-ed25519 {self.BODY}",
                     f"public_key: {self.BODY}",
                     f"authorized_keys entry {self.BODY}"):
            with self.subTest(line=line):
                self.assertEqual([], scan(line))

    # --- the half this item added: the write-off is visible
    def test_suppressed_span_is_counted(self):
        tally = ss.Tally()
        ss.scan_text("t", f"ssh-ed25519 {self.BODY}\n", frozenset(), tally)
        self.assertEqual(1, tally.public_key_spans)
        self.assertIn("1 by public-key line", tally.summary())

    def test_zero_count_is_still_printed(self):
        # Report fields stay stable across runs so two runs compare side by
        # side — a field that vanishes at zero breaks that.
        self.assertIn("0 by public-key line", ss.Tally().summary())

    def test_counted_per_span_not_per_line(self):
        tally = ss.Tally()
        ss.scan_text("t", f"ssh-rsa {self.BODY} {self.BODY}\n", frozenset(), tally)
        self.assertEqual(2, tally.public_key_spans)

    def test_advisory_span_on_a_public_key_line_is_counted_too(self):
        # A single-case run is advisory-tier coverage, not blocking — but it is
        # still a finding the carve-out removes, so it still gets counted.
        tally = ss.Tally()
        single_case = "aaaac3nzac1lzdi1nte5aaaaie4y7ehsskv3kr1te1"
        self.assertEqual({ss.LOW_VARIETY_RULE}, rules(f"blob {single_case}"))
        self.assertEqual([], ss.scan_text("t", f"sshkey: {single_case}\n",
                                         frozenset(), tally))
        self.assertEqual(1, tally.public_key_spans)

    def test_it_reaches_the_clean_render(self):
        tally = ss.Tally()
        tally.note_public_key_span()
        out = ss.render_human([], tally)
        self.assertIn("clean", out)
        self.assertIn("1 by public-key line", out)

    def test_json_reports_it(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "keys.txt"
            p.write_text(f"ssh-ed25519 {self.BODY}\n")
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                code = ss.main(["--root", d, "--json", str(p)])
            self.assertEqual(0, code)
            payload = json.loads(buf.getvalue())
            self.assertEqual(1, payload["suppressed"]["by_public_key_line"])
            self.assertEqual([], payload["findings"])

    # --- direction 2: the carve-out must not have widened on the way in
    def test_a_fingerprint_on_a_public_key_line_counts_once(self):
        # Both carve-outs match. Public-key is checked first, as it always was,
        # so the span is counted once and attributed to the wider mechanism —
        # never counted twice, never counted as neither.
        tally = ss.Tally()
        fp = Fingerprints.FP256
        ss.scan_text("t", f"ssh-ed25519 key SHA256:{fp}\n", frozenset(), tally)
        self.assertEqual(1, tally.public_key_spans)
        self.assertEqual(0, tally.fingerprints)

    def test_a_named_credential_on_a_public_key_line_still_blocks(self):
        # The carve-out is the WIDEST in the tool — one keyword exempts every
        # entropy span on the line — so what it must never reach is the named
        # and assigned detectors, which run outside it.
        fs = scan("# public_key note  AKIAIOSFODNN7EXAMPLE")
        self.assertEqual(["aws-access-key-id"], [f.rule for f in fs])

    def test_an_assigned_secret_on_a_public_key_line_still_blocks(self):
        self.assertIn("assigned-secret",
                      rules("pubkey backup: api_key = Gk8xQvie2mNfR7pLzW3dTaHbXy4Wz9Qm"))

    def test_private_key_line_is_not_a_public_key_line(self):
        fs = scan(f"private_key = {self.BODY}")
        self.assertTrue(any(f.blocks for f in fs))


class Dedupe(unittest.TestCase):
    def test_named_suppresses_entropy_on_same_line(self):
        # a github token is high-entropy AND named — report once, as named
        fs = scan("token ghp_012345678901234567890123456789abcdef")
        kinds = {f.kind for f in fs}
        self.assertIn("named", kinds)
        self.assertNotIn("entropy", kinds)


class AssignedRuleHasTwoSpellings(unittest.TestCase):
    """320/840. The assigned-value rule's findings are named `assigned-secret`;
    `--disable` has always taken `assigned`. The marker, the flag and the
    "naming no rule" count must read one list, and a marker that exempts a line
    must never be counted as naming no rule."""

    LINE = 'password = "Gk8xQvie2mNfR7pLzW3dTaHb"'

    def _run(self, marker_scope, disabled=frozenset()):
        tally = ss.Tally()
        tag = f"secretscan:allow:{marker_scope}" if marker_scope else "secretscan:allow"
        fs = ss.scan_text("t", f"{self.LINE}  # {tag}: synthetic fixture\n",
                          disabled, tally)
        return fs, tally

    def test_finding_name_marker_exempts_and_is_not_counted_inert(self):
        fs, tally = self._run("assigned-secret")
        self.assertEqual([], fs)                       # the marker works
        self.assertEqual(0, tally.unknown_scope_markers)
        self.assertIn("0 marker(s) naming no rule", tally.summary())
        self.assertEqual({"assigned-secret": 1}, tally.by_marker)

    def test_short_name_marker_exempts_and_is_not_counted_inert(self):
        fs, tally = self._run("assigned")
        self.assertEqual([], fs)
        self.assertEqual(0, tally.unknown_scope_markers)
        self.assertEqual({"assigned-secret": 1}, tally.by_marker)

    def test_unscoped_marker_still_exempts(self):
        fs, tally = self._run("")
        self.assertEqual([], fs)
        self.assertEqual(0, tally.unknown_scope_markers)

    def test_every_marker_that_exempts_is_never_counted(self):
        # The invariant, over every spelling of every rule the scanner lists:
        # if a marker of that scope leaves the line exempt, it is not counted
        # as naming no rule.
        for name in sorted(ss.ALL_RULES):
            fs, tally = self._run(name)
            if not [f for f in fs if f.rule == ss.ASSIGNED_RULE]:
                self.assertEqual(0, tally.unknown_scope_markers, name)

    def test_a_real_typo_still_exempts_nothing_and_is_counted(self):
        fs, tally = self._run("assigned-secrets")
        self.assertIn("assigned-secret", [f.rule for f in fs])
        self.assertEqual(1, tally.unknown_scope_markers)
        self.assertIn("1 marker(s) naming no rule", tally.summary())

    def test_a_marker_in_the_wrong_case_exempts_nothing_and_is_counted(self):
        # 160/1370 YB3: the match is case-sensitive here, so the count is too.
        # Before, `ASSIGNED` was counted as naming a rule while it exempted
        # nothing; now the count and the match agree in both directions.
        for spelling in ("ASSIGNED", "Assigned-Secret"):
            with self.subTest(spelling=spelling):
                fs, tally = self._run(spelling)
                self.assertIn("assigned-secret", [f.rule for f in fs])
                self.assertEqual(1, tally.unknown_scope_markers)

    def test_both_spellings_disabled_together_count_as_one_rule(self):
        # 160/1370 YB8: "2 rule(s) disabled" for one rule.
        t = ss.Tally(disabled_rules=("assigned", "assigned-secret"))
        self.assertIn("1 rule(s) disabled", t.summary())
        t = ss.Tally(disabled_rules=("assigned", "high-entropy"))
        self.assertIn("2 rule(s) disabled", t.summary())

    def test_another_rules_name_does_not_exempt_this_one(self):
        fs, _ = self._run("high-entropy")
        self.assertIn("assigned-secret", [f.rule for f in fs])

    def test_both_spellings_disable_the_rule(self):
        for spelling in ("assigned", "assigned-secret"):
            self.assertEqual(
                set(), rules(self.LINE, frozenset({spelling})), spelling)
        self.assertIn("assigned-secret", rules(self.LINE))

    def test_both_spellings_pass_the_unknown_rule_check_on_the_cli(self):
        import subprocess
        for spelling in ("assigned", "assigned-secret"):
            with tempfile.TemporaryDirectory() as d:
                (Path(d) / "f.txt").write_text(self.LINE + "\n")
                r = subprocess.run(
                    [sys.executable, str(Path(ss.__file__)), "--root", d,
                     "--disable", spelling, "f.txt"],
                    capture_output=True, text=True)
                self.assertEqual(0, r.returncode, (spelling, r.stdout, r.stderr))
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "f.txt").write_text(self.LINE + "\n")
            r = subprocess.run(
                [sys.executable, str(Path(ss.__file__)), "--root", d,
                 "--disable", "assigned-secrets", "f.txt"],
                capture_output=True, text=True)
            self.assertEqual(2, r.returncode)

    def test_json_and_findings_keep_the_finding_name(self):
        self.assertEqual("assigned-secret", ss.canonical_rule("assigned"))
        self.assertEqual("assigned-secret", ss.canonical_rule("assigned-secret"))
        self.assertEqual("high-entropy", ss.canonical_rule("high-entropy"))


class Disable(unittest.TestCase):
    def test_disable_high_entropy_keeps_named(self):
        text = "AKIAIOSFODNN7EXAMPLE and aB3dE5fG7hJ9kL1mN3pQ5rS7tU9vW1xY3z"
        got = rules(text, frozenset({"high-entropy"}))
        self.assertIn("aws-access-key-id", got)
        self.assertNotIn("high-entropy", got)

    def test_disable_assigned(self):
        self.assertEqual(
            set(), rules('password = "Gk8xQvie2mNfR7pLzW3dTaHb"',
                         frozenset({"assigned", "high-entropy"})))

    def test_disable_named_rule(self):
        self.assertNotIn("aws-access-key-id",
                         rules("AKIAIOSFODNN7EXAMPLE",
                               frozenset({"aws-access-key-id"})))


class Allow(unittest.TestCase):
    def test_inline_allow_marker_exempts_line(self):
        self.assertEqual(
            [], scan("aws AKIAIOSFODNN7EXAMPLE  # secretscan:allow: doc example"))

    # Rule (c) — reasoned. Tightened 2026-08-05: a marker with no reason is a
    # mention, not an exemption.
    def test_bare_marker_without_reason_does_not_exempt(self):
        found = scan("aws AKIAIOSFODNN7EXAMPLE  # secretscan:allow")
        self.assertEqual(["aws-access-key-id"], [f.rule for f in found])

    def test_marker_with_empty_reason_does_not_exempt(self):
        self.assertTrue(scan("aws AKIAIOSFODNN7EXAMPLE  # secretscan:allow:"))

    def test_dual_marker_needs_its_own_reason(self):
        # The exact loose form found live on 2026-08-05: only the SECOND
        # marker carried a reason, and the first was silently honoured anyway.
        self.assertTrue(
            scan("aws AKIAIOSFODNN7EXAMPLE  # secretscan:allow / leakscan:allow: fixture"))
        self.assertEqual([], scan(
            "aws AKIAIOSFODNN7EXAMPLE  # secretscan:allow: fixture / leakscan:allow: fixture"))

    # Rule (a) — narrow.
    def test_scoped_marker_exempts_only_its_own_rule(self):
        found = scan("aws AKIAIOSFODNN7EXAMPLE and ghp_012345678901234567890123456789abcdef"
                     "  # secretscan:allow:aws-access-key-id: documented example")
        self.assertNotIn("aws-access-key-id", {f.rule for f in found})
        self.assertIn("github-token", {f.rule for f in found})

    def test_scoped_marker_naming_no_real_rule_exempts_nothing(self):
        self.assertTrue(scan("aws AKIAIOSFODNN7EXAMPLE  # secretscan:allow:not-a-rule: typo"))


class Suppression(unittest.TestCase):
    """Rule (b) — a suppressed finding is counted, never silently dropped."""

    def test_marker_suppressions_are_counted_per_rule(self):
        tally = ss.Tally()
        ss.scan_text("t", "aws AKIAIOSFODNN7EXAMPLE  # secretscan:allow: fixture\n",
                     frozenset(), tally)
        self.assertEqual({"aws-access-key-id": 1}, tally.by_marker)

    def test_suppression_count_is_taken_after_dedupe(self):
        # A named hit and an entropy hit fire on the same token; dedupe drops
        # the entropy one. Counting before dedupe would report 2 suppressions
        # where the scan only ever had 1 finding to suppress.
        tally = ss.Tally()
        ss.scan_text("t", "github: ghp_012345678901234567890123456789abcdef"
                          "  # secretscan:allow: fixture\n", frozenset(), tally)
        self.assertEqual(1, tally.marker_total)

    def test_clean_tally_reports_known_zeros(self):
        summary = ss.Tally().summary()
        self.assertIn("0 by allow-marker", summary)
        self.assertIn("0 file(s) by .secretscanignore", summary)
        self.assertIn("0 rule(s) disabled", summary)

    def test_render_reports_suppression_on_a_clean_run(self):
        tally = ss.Tally()
        tally.note_marker("github-token")
        out = ss.render_human([], tally)
        # 020/040: a run that excused something is not headlined `clean`.
        self.assertIn("all accepted", out.splitlines()[0])
        self.assertNotIn("secretscan clean", out)
        self.assertIn("1 by allow-marker", out)
        self.assertIn("clean", ss.render_human([], ss.Tally()))


class Redact(unittest.TestCase):
    def test_named_keeps_prefix_not_full_value(self):
        out = ss.redact("AKIAIOSFODNN7EXAMPLE", "named")
        self.assertTrue(out.startswith("AKIA"))
        self.assertNotIn("EXAMPLE", out)

    def test_entropy_hides_value(self):
        out = ss.redact("Gk8xQvie2mNfR7pLzW3dTaHb", "entropy")
        self.assertNotIn("Gk8x", out)
        self.assertIn("entropy", out)


class Helpers(unittest.TestCase):
    def test_shannon_zero_for_uniform(self):
        self.assertEqual(0.0, ss.shannon("aaaa"))

    def test_shannon_higher_for_random(self):
        self.assertGreater(ss.shannon("aB3dE5fG7hJ9"), ss.shannon("aaaabbbb"))

    def test_indirection_detection(self):
        self.assertTrue(ss._is_indirection("!secret foo"))
        self.assertTrue(ss._is_indirection("${VAR}"))
        self.assertFalse(ss._is_indirection("Gk8xQvie2mNf"))

    def test_placeholder_detection(self):
        self.assertTrue(ss._is_placeholder("changeme"))
        self.assertTrue(ss._is_placeholder("xxxxxxxx"))
        self.assertFalse(ss._is_placeholder("Gk8xQvie2mNfR7pL"))


class Ignore(unittest.TestCase):
    def test_exact_glob(self):
        self.assertTrue(ss._ignored("tools/test_secretscan.py",
                                    ["tools/test_secretscan.py"]))

    def test_subtree_glob(self):
        self.assertTrue(ss._ignored("secrets/prod.yaml", ["secrets/"]))

    def test_non_match(self):
        self.assertFalse(ss._ignored("src/real.py", ["secrets/"]))


class WholeTree(unittest.TestCase):
    """Whole-tree walk guards from the 2026-07-11 child-CI-floor review
    (findings N1–N3): no masked content dirs, no phantom-success on a bad
    path, and the ignore hatch working however the caller invokes it."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def _write(self, rel, text):
        p = self.tmp / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)

    def _main(self, argv):
        with contextlib.redirect_stdout(io.StringIO()), \
                contextlib.redirect_stderr(io.StringIO()):
            return ss.main(argv)

    def test_content_dir_named_build_is_walked(self):
        # Regression (N1): `build`/`dist` are NOT hardcode-skipped — a content
        # dir sharing the name (atelier's own docs/build/) must be scanned; a
        # real build-output dir uses .secretscanignore instead.
        self._write("docs/build/note.md", "key = AKIAJ7Q2XR4TP9WNB5KD\n")
        fs = ss.scan_paths([self.tmp], self.tmp)
        self.assertEqual(["aws-access-key-id"], [f.rule for f in fs])

    def test_nonexistent_path_is_an_error_not_a_pass(self):
        # Regression (N2), the linkscan L1 class: a typo'd path scanning
        # nothing must never exit 0.
        self.assertEqual(2, self._main(["--root", str(self.tmp),
                                        str(self.tmp / "gone")]))

    def test_ignore_hatch_lives_when_cwd_is_not_root(self):
        # Regression (N3): CI runs the floor from the workspace with
        # `--root repo`, not from inside the repo — the scanned repo's own
        # .secretscanignore globs are root-relative by contract and must still
        # match. Sanity first: without the hatch the planted key flags.
        #
        # The comment here used to say floor.yml passes `--root repo repo`. It
        # does not: floor.py pre-resolves every target to an ABSOLUTE path
        # before calling a scanner, which is exactly why the relative-target
        # defect (roadmap 010/110) was never exercised by any machine caller.
        # The target is spelled `.` since 2026-08-23 — a relative target now
        # resolves against --root, so `repo` means `repo/repo`.
        self._write("repo/docs/fixture.md", "key = AKIAJ7Q2XR4TP9WNB5KD\n")
        old = os.getcwd()
        os.chdir(self.tmp)
        try:
            self.assertEqual(1, self._main(["--root", "repo", "."]))
            self._write("repo/.secretscanignore", "# a reasoned fixture exemption\ndocs/fixture.md\n")
            self.assertEqual(0, self._main(["--root", "repo", "."]))
            self.assertEqual(2, self._main(["--root", "repo", "repo"]))
        finally:
            os.chdir(old)


class SecretscanVerdict(ThreeStateVerdict, unittest.TestCase):
    """020/040: clean, all accepted and blocked are three states, two exit codes."""
    module = ss
    NAME = "secretscan"
    KEY = "key = AKIAJ7Q2XR4TP9WNB5KD"
    CLEAN = {"a.md": "plain words\n"}
    EXCUSED = {"b.md": KEY + "  # secretscan:allow: documented example\n"}
    LIVE = {"c.md": KEY + "\n"}

    def test_an_ignored_file_makes_the_run_accepted(self):
        files = {"d.md": self.KEY + "\n",
                 ".secretscanignore": "# a reasoned fixture exemption\nd.md\n"}
        rc, out = self.run_scan(files)
        self.assertEqual(0, rc)
        self.assertIn("1 file(s) by .secretscanignore", out.splitlines()[0])
        rc, doc = self.run_json(files)
        self.assertEqual(("accepted", 1), (doc["verdict"], doc["accepted"]))

    def test_a_disabled_rule_alone_stays_clean(self):
        root = self.build({"e.md": self.KEY + "\n"})
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = ss.main(["--root", str(root), "--disable", "aws-access-key-id",
                          "--json", "."])
        doc = json.loads(buf.getvalue())
        self.assertEqual((0, "clean", 0), (rc, doc["verdict"], doc["accepted"]))

    def test_the_built_in_public_key_carve_out_is_not_an_excuse(self):
        # The scanner's own carve-outs are counted on `suppressed:`, but the
        # repo wrote nothing down, so a run that used one is not `accepted`.
        t = ss.Tally(fingerprints=3, public_key_spans=2, url_tokens=4,
                     unknown_scope_markers=1, disabled_rules=("x",))
        self.assertEqual([], [p for p in t.accepted_parts() if p[0]])
        self.assertIn("✓ secretscan clean", ss.render_human([], t))


class CoverageLine(unittest.TestCase):
    """115/130: the run says how many files it read and how many lines a rule
    evaluated, on the blocked path as on the clean one, on the whole-tree and
    the staged plane alike, and an exempt file read only for private keys
    counts as read. Exit codes are those the same runs already had."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def _write(self, rel, text):
        p = self.tmp / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)

    def _main(self, *argv):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            rc = ss.main(["--root", str(self.tmp), *argv])
        return rc, out.getvalue()

    def test_a_clean_run_counts_files_and_lines(self):
        self._write("a.md", "one\ntwo\n")
        self._write("b.md", "three\n")
        rc, out = self._main(str(self.tmp))
        self.assertEqual(0, rc)
        self.assertIn("  coverage: 2 file(s) opened \u00b7 3 line(s) read", out)
        self.assertNotIn("scanned nothing", out)

    def test_the_blocked_path_prints_it_and_still_exits_1(self):
        self._write("a.md", "key = AKIAJ7Q2XR4TP9WNB5KD\n")
        rc, out = self._main(str(self.tmp))
        self.assertEqual(1, rc)
        self.assertIn("aws-access-key-id", out)
        self.assertIn("  coverage: 1 file(s) opened \u00b7 1 line(s) read", out)

    def test_a_run_over_an_empty_tree_says_scanned_nothing_and_exits_0(self):
        rc, out = self._main(str(self.tmp))
        self.assertEqual(0, rc)
        self.assertIn("coverage: 0 file(s) opened \u00b7 0 line(s) read", out)
        self.assertIn("scanned nothing", out)

    def test_an_exempt_file_read_for_private_keys_counts_as_read(self):
        self._write(".secretscanignore", "# a stated fixture exemption\nfx/*.py\n")
        self._write("fx/t.py", "x = 1\ny = 2\n")
        rc, out = self._main(str(self.tmp))
        self.assertEqual(0, rc)
        # the ignore file itself, and the exempt fixture
        self.assertIn("coverage: 2 file(s) opened \u00b7 4 line(s) read", out)

    def test_the_staged_plane_counts_the_added_lines(self):
        subprocess.run(["git", "-C", str(self.tmp), "init", "-q"], check=True)
        self._write("a.md", "one\ntwo\nthree\n")
        subprocess.run(["git", "-C", str(self.tmp), "add", "--", "a.md"],
                       check=True)
        old = os.getcwd()
        os.chdir(self.tmp)
        try:
            rc, out = self._main("--staged")
        finally:
            os.chdir(old)
        self.assertEqual(0, rc)
        self.assertIn("coverage: 1 file(s) opened \u00b7 3 line(s) read", out)

    def test_json_carries_the_same_coverage(self):
        self._write("a.md", "one\n")
        rc, out = self._main("--json", str(self.tmp))
        self.assertEqual({"files_opened": 1, "lines_read": 1,
                          "scanned_nothing": False},
                         json.loads(out)["coverage"])


class SelfTest(unittest.TestCase):
    def test_selftest_passes(self):
        self.assertEqual(0, ss._selftest())


class StagedSpacedPathAndMultiHunkTest(unittest.TestCase):
    """320/290, defect 2 — `--staged` mis-locates a finding when a path has a
    space, and (found in the same reproduction) mis-locates it whenever a
    file is touched in more than one place at all, space or no space.

    Both were confirmed against REAL git output before either fix, not
    inferred from the diff format: git appends a bare trailing TAB to the
    `+++ b/<path>` header when the path contains whitespace (there is no
    timestamp field here, unlike POSIX `diff -u` — the tab is the only thing
    that can trail the path), and the old code numbered every added line
    sequentially from 1 as if the whole diff were one hunk starting at the
    top of the file, so a SECOND hunk's lines reported at their offset within
    that blob rather than their real line in the file.
    """

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        self._git("init", "-q")
        self._git("config", "user.email", "test@example.com")
        self._git("config", "user.name", "test")

    def _git(self, *args):
        import subprocess
        return subprocess.run(["git", "-c", "commit.gpgsign=false", *args],
                              cwd=self.tmp, check=True,
                              capture_output=True, text=True)

    def _staged_from(self):
        # staged_added_lines() shells out to `git diff --cached` against the
        # PROCESS cwd (it takes no repo argument) — the real caller is the
        # pre-commit hook, always invoked from inside the repo.
        old = os.getcwd()
        os.chdir(self.tmp)
        try:
            return ss.staged_added_lines()
        finally:
            os.chdir(old)

    def test_spaced_path_reports_the_clean_path_and_real_line(self):
        lines = [f"line {i}" for i in range(1, 1000)]
        lines[229] = "some css rule that is not a secret {}"
        lines[994] = "token = aB3dE5fG7hJ9kL1mN3pQ5rS7tU9vW1xY3z"
        target_dir = self.tmp / "some dir"
        target_dir.mkdir()
        (target_dir / "01 Report.html").write_text("\n".join(lines) + "\n")
        self._git("add", "some dir/01 Report.html")

        staged = self._staged_from()
        path = "some dir/01 Report.html"
        self.assertEqual({path}, set(staged.keys()))
        self.assertFalse(path.endswith("\t"), "trailing tab leaked into the path")

        findings = ss.scan_lines(path, staged[path])
        self.assertEqual(["assigned-secret"], [f.rule for f in findings])
        self.assertEqual(path, findings[0].path)
        self.assertEqual(995, findings[0].line)

    def test_multi_hunk_diff_reports_the_real_line_not_the_blob_offset(self):
        # Same class of bug, reproduced with NO space in the path at all —
        # proof the line-number defect is independent of the filename one.
        lines = [f"line {i}" for i in range(1, 1000)]
        target = self.tmp / "report.html"
        target.write_text("\n".join(lines) + "\n")
        self._git("add", "report.html")
        self._git("commit", "-q", "-m", "init")

        lines[4] = "some css rule that is not a secret {}"       # real line 5
        lines[994] = "token = aB3dE5fG7hJ9kL1mN3pQ5rS7tU9vW1xY3z"  # real line 995
        target.write_text("\n".join(lines) + "\n")
        self._git("add", "report.html")

        staged = self._staged_from()
        self.assertEqual(2, len(staged["report.html"]))
        findings = ss.scan_lines("report.html", staged["report.html"])
        self.assertEqual(["assigned-secret"], [f.rule for f in findings])
        self.assertEqual(995, findings[0].line)

    def test_end_to_end_through_main_json_output(self):
        # The full `--staged --json` path a real pre-commit hook takes,
        # exercised through `main()` rather than the internal helper alone.
        lines = [f"line {i}" for i in range(1, 1000)]
        lines[994] = "token = aB3dE5fG7hJ9kL1mN3pQ5rS7tU9vW1xY3z"
        target_dir = self.tmp / "some dir"
        target_dir.mkdir()
        (target_dir / "01 Report.html").write_text("\n".join(lines) + "\n")
        self._git("add", "some dir/01 Report.html")

        old = os.getcwd()
        os.chdir(self.tmp)
        try:
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                code = ss.main(["--staged", "--root", str(self.tmp), "--json"])
        finally:
            os.chdir(old)
        self.assertEqual(1, code)
        payload = json.loads(buf.getvalue())
        finding = payload["findings"][0]
        self.assertEqual("some dir/01 Report.html", finding["path"])
        self.assertEqual(995, finding["line"])


class StagedQuotedPathsTest(unittest.TestCase):
    """115/260 — `-c core.quotePath=false` keeps a non-ASCII path raw, but git
    still C-quotes a name holding a tab, newline, double quote or backslash,
    and the path was then taken with its quotes and escapes in it. The shared
    reader (`report.diff_header_path`) undoes that: each name arrives as the
    real path, and a planted secret is reported under it."""

    NAMES = ["café/notes.txt", 'say "hi".txt', "tab\tname.txt",
             "back\\slash.txt"]
    SECRET = "token = aB3dE5fG7hJ9kL1mN3pQ5rS7tU9vW1xY3z\n"

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        self._git("init", "-q")
        old = os.getcwd()
        os.chdir(self.tmp)
        self.addCleanup(os.chdir, old)

    def _git(self, *args):
        import subprocess
        return subprocess.run(["git", "-C", str(self.tmp), "-c", "commit.gpgsign=false", *args], check=True,
                              capture_output=True, text=True)

    def _stage(self, name, text):
        p = self.tmp / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
        self._git("add", "--", name)

    def test_added_lines_are_keyed_by_the_real_path(self):
        for name in self.NAMES:
            with self.subTest(name=name):
                self._stage(name, "x\n")
                self.assertIn(name, ss.staged_added_lines())

    def test_a_planted_secret_is_reported_under_the_real_path(self):
        for name in self.NAMES:
            with self.subTest(name=name):
                self._stage(name, "ok\n" + self.SECRET)
                buf = io.StringIO()
                with contextlib.redirect_stdout(buf):
                    code = ss.main(["--staged", "--root", str(self.tmp),
                                    "--json"])
                self.assertEqual(1, code)
                paths = {f["path"] for f in json.loads(buf.getvalue())["findings"]}
                self.assertIn(name, paths)
                self._git("rm", "-q", "-f", "--", name)


class StagedPosedHeaderTest(unittest.TestCase):
    """115/280 — an added line whose text begins `++ ` prints as `+++ …`. The
    old reader took it for a file header: every added line after it was
    attributed to the posed name (here an ignored path, so silently skipped on
    a blocking guard), and the posed line itself was dropped as "not added"."""

    SECRET = "token = aB3dE5fG7hJ9kL1mN3pQ5rS7tU9vW1xY3z"

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        self._git("init", "-q")
        (self.tmp / ".secretscanignore").write_text(
            "docs/ignored.md  # fixture: the path the posed header names\n")
        old = os.getcwd()
        os.chdir(self.tmp)
        self.addCleanup(os.chdir, old)

    def _git(self, *args):
        import subprocess
        return subprocess.run(["git", "-C", str(self.tmp), "-c", "commit.gpgsign=false", *args], check=True,
                              capture_output=True, text=True)

    def _stage(self, name, text):
        (self.tmp / name).write_text(text)
        self._git("add", "--", name)

    def _findings(self):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = ss.main(["--staged", "--root", str(self.tmp), "--json"])
        return code, [(f["path"], f["line"])
                      for f in json.loads(buf.getvalue())["findings"]]

    def test_a_posed_ignored_header_does_not_hide_the_lines_after_it(self):
        self._stage("posed.md",
                    f"ok\n++ b/docs/ignored.md\n{self.SECRET}\n")
        self.assertEqual({"posed.md": [(1, "ok"), (2, "++ b/docs/ignored.md"),
                                       (3, self.SECRET)]},
                         ss.staged_added_lines())
        self.assertEqual((1, [("posed.md", 3)]), self._findings())

    def test_a_posed_line_is_itself_scanned(self):
        self._stage("posed.md", f"++ {self.SECRET}\n")
        self.assertEqual((1, [("posed.md", 1)]), self._findings())

    def test_a_real_ignored_file_is_still_ignored(self):
        (self.tmp / "docs").mkdir()
        self._stage("docs/ignored.md", self.SECRET + "\n")
        self.assertEqual((0, []), self._findings())


class StagedAbsolutePathTest(unittest.TestCase):
    """An absolute path in --staged mode must be REFUSED, not silently obeyed.

    git lists staged paths relative to the repo root, so an absolute path
    matches no prefix: the filter empties the staged set and the scan exits 0
    having covered nothing. A boundary scan that covered nothing is
    indistinguishable from one that found nothing wrong — the silent-success
    class this tool already closes for a missing path (linkscan L1).

    Found for real on 2026-07-25: tools/floor.py's first draft rendered absolute
    paths on the staged plane and every boundary check passed green.
    """

    def _run(self, *args):
        import subprocess, sys
        return subprocess.run(
            [sys.executable, str(pathlib.Path(__file__).resolve().parent / "secretscan.py"), *args],
            capture_output=True, text=True, cwd=REPO_ROOT)

    def test_absolute_staged_path_is_refused(self):
        r = self._run("--staged", "--root", str(REPO_ROOT), "/tmp/anything")
        self.assertEqual(r.returncode, 2, "must be an environment error, not a pass")
        self.assertIn("absolute", r.stderr.lower())

    def test_error_names_the_working_form(self):
        """A refusal that doesn't say what to do instead just gets --no-verify'd."""
        r = self._run("--staged", "--root", str(REPO_ROOT), "/tmp/anything")
        self.assertIn("src/", r.stderr)


class BoundedMemory(unittest.TestCase):
    """020/370 — the machine-thrash defect (a real repo pushed `secretscan`
    to ~9 GB RSS and thrashed the principal's machine). Mike's ruling,
    verbatim: "it should not matter how much it scans it should no have this
    affect". The testable form: peak memory is bounded by a constant that
    does not grow with the size of the input.

    `tracemalloc` cannot prove this — it only sees Python-heap allocations,
    not the whole OS process (see `tools/memprobe.py`'s module docstring) —
    so this runs the real CLI as a SUBPROCESS via
    `memprobe.run_and_measure` and reads its peak RSS back from the kernel,
    the same number that thrashed the machine in the first place.

    Content is plain filler prose with no credential-shaped substring
    anywhere, so BOTH runs produce zero findings — the only thing that
    differs between them is how many bytes there are to read. A correctly
    streaming implementation shows close to zero growth for 7 MiB more
    input; the defect this item replaced held the whole file 3+ times over
    (`read_bytes()` → decoded `str` → `splitlines()` list) and did not.
    """

    SECRETSCAN = str(TOOLS_DIR / "secretscan.py")
    SMALL_BYTES = 1 * 1024 * 1024
    LARGE_BYTES = 8 * 1024 * 1024
    # Grounded in the FIX's design, not fitted to a measurement
    # (`ground-numeric-limits`): the one piece of per-file state the
    # streaming reader ever buffers is a single window of one physical line,
    # capped at `LINE_WINDOW_BYTES + LINE_WINDOW_OVERLAP` (~4.06 MiB) — see
    # `secretscan._iter_numbered_lines`. Neither run should need to hold more
    # than that at once, and both produce zero findings (so the
    # findings-cap machinery in `Tally.take_finding_slot` is inert here
    # too) — growth between them should be close to zero. Allowing 4x that
    # window leaves generous headroom for interpreter/allocator noise while
    # staying far below what a whole-file-buffered implementation shows for
    # this size delta (measured, while building this fix, at a bit over 2x
    # this bound for the pre-fix code — a fact recorded for context, not
    # what set the number).
    GROWTH_BOUND_BYTES = 4 * (ss.LINE_WINDOW_BYTES + ss.LINE_WINDOW_OVERLAP)

    @staticmethod
    def _build(target_bytes: int, path: Path) -> None:
        with open(path, "w") as f:
            written = 0
            i = 0
            while written < target_bytes:
                line = f"this is filler line number {i} — no secret-shaped content here at all\n"
                f.write(line)
                written += len(line)
                i += 1

    def _peak_rss_for(self, size_bytes: int) -> int:
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        self._build(size_bytes, tmp / "data.txt")
        # Safety (a previous probe thrashed the principal's machine doing
        # exactly this kind of measurement, 020/370's own incident): a hard
        # kill if the child ever exceeds ~900 MB, well short of the 1 GB the
        # task treats as the line not to cross, and a 60s ceiling so a
        # regression that reintroduces catastrophic behaviour fails the test
        # instead of hanging CI.
        result = memprobe.run_and_measure(
            [sys.executable, self.SECRETSCAN, "--root", str(tmp), str(tmp)],
            timeout=60, rss_limit_bytes=900 * 1024 * 1024)
        self.assertFalse(result.timed_out, "scan did not finish in time")
        self.assertFalse(result.killed_over_limit,
                         "scan exceeded the 900 MB safety limit")
        self.assertEqual(0, result.returncode,
                         "filler content must not itself flag anything")
        return result.peak_rss_bytes

    def test_peak_memory_does_not_scale_with_input_size(self):
        small_peak = self._peak_rss_for(self.SMALL_BYTES)
        large_peak = self._peak_rss_for(self.LARGE_BYTES)
        growth = large_peak - small_peak
        self.assertLess(
            growth, self.GROWTH_BOUND_BYTES,
            f"peak RSS grew {growth / 1e6:.1f} MB for a "
            f"{(self.LARGE_BYTES - self.SMALL_BYTES) / 1e6:.1f} MB larger input "
            f"(small={small_peak / 1e6:.1f} MB, large={large_peak / 1e6:.1f} MB) "
            "— memory is scaling with input size again (020/370).")


class LinkedWorktreeSkipped(unittest.TestCase):
    """020/160 (E9): `_walk_files` must prune a directory whose `.git` entry
    is a regular FILE (`gitdir: <path>`, the linked-worktree/submodule
    marker) — not just one literally named `.git` that is a directory.
    Before this fix a session's own gitignored `.claude/worktrees/<name>/`
    grew into a full second checkout of the tree that the walk descended
    into anyway, double-counting every finding (measured in `faves`
    2026-08-15: a whole-repo run reported findings once for the tree and
    once per live worktree, and `leakscan .` blocked a commit on 101
    findings already covered by `.leakscanignore` one layer up)."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def _write(self, rel, text):
        p = self.tmp / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)

    def _found(self):
        return {str(p.relative_to(self.tmp))
                for p in ss._walk_files(self.tmp)}

    def test_linked_worktree_directory_is_pruned(self):
        self._write("real.txt", "content\n")
        self._write(".claude/worktrees/wt1/.git",
                    "gitdir: /elsewhere/.git/worktrees/wt1\n")
        self._write(".claude/worktrees/wt1/real.txt", "content\n")
        found = self._found()
        self.assertIn("real.txt", found)
        self.assertNotIn(".claude/worktrees/wt1/real.txt", found)
        self.assertNotIn(".claude/worktrees/wt1/.git", found)

    def test_independent_nested_repos_own_git_dir_still_pruned(self):
        """Unaffected by this fix: a nested repo whose `.git` is a
        DIRECTORY, not a linked worktree, was already excluded by the
        existing skip-dir-names rule matching the bare name `.git` at any
        depth inside it — this pins that it still holds."""
        self._write("nested/.git/objects/pack/dummy", "not real git data\n")
        self._write("nested/real.txt", "content\n")
        found = self._found()
        self.assertIn("nested/real.txt", found)
        self.assertNotIn("nested/.git/objects/pack/dummy", found)

    def test_ordinary_dotgit_file_is_treated_as_a_marker_too(self):
        """Deliberate, not a bug: the check is file-ness only, never
        content (see `_walk_files`'s comment) — a bare regular file
        literally named `.git` anywhere is treated as a worktree/submodule
        marker and prunes its parent, even holding no real `gitdir:` line
        as here. Accepted cost of the item's own stated minimum fix:
        nothing else legitimately creates a file with that exact name."""
        self._write("weird/.git", "not a real worktree marker\n")
        self._write("weird/real.txt", "content\n")
        found = self._found()
        self.assertNotIn("weird/real.txt", found)


class ReaderLinear(unittest.TestCase):
    """110/140 — `_iter_numbered_lines` walks an offset instead of re-slicing
    the remaining buffer for every line. Two checks, neither timed (FW11):
    the new reader yields exactly what the old one did across chunk and
    window boundaries, and the characters it copies stay linear in the input.
    """

    @staticmethod
    def _old_reader(path):
        """The pre-110/140 loop, kept here as the oracle."""
        import codecs
        decoder = codecs.getincrementaldecoder("utf-8")(errors="replace")
        lineno = 1
        pending = ""
        with open(path, "rb") as fh:
            first_chunk = True
            while True:
                chunk = fh.read(ss.READ_CHUNK_BYTES)
                if first_chunk:
                    first_chunk = False
                    if ss._looks_binary(chunk):
                        return
                if not chunk:
                    break
                pending += decoder.decode(chunk)
                while True:
                    nl = pending.find("\n")
                    if nl == -1:
                        break
                    yield lineno, pending[:nl], True
                    pending = pending[nl + 1:]
                    lineno += 1
                if len(pending) >= ss.LINE_WINDOW_BYTES:
                    yield lineno, pending, False
                    pending = pending[-ss.LINE_WINDOW_OVERLAP:]
            pending += decoder.decode(b"", final=True)
            if pending:
                yield lineno, pending, True

    def _write(self, data: bytes) -> Path:
        d = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, d, True)
        p = d / "f.txt"
        p.write_bytes(data)
        return p

    def _small_windows(self, chunk=64):
        from unittest import mock
        for name, value in (("READ_CHUNK_BYTES", chunk),
                            ("LINE_WINDOW_BYTES", 300),
                            ("LINE_WINDOW_OVERLAP", 20)):
            patcher = mock.patch.object(ss, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)

    def test_new_reader_matches_old_across_boundaries(self):
        self._small_windows()
        cases = {
            "short lines": b"".join(b"line %d\n" % i for i in range(400)),
            "blank and crlf": b"\n\n\r\nabc\r\n\n" * 40,
            "no trailing newline": b"a\nbb\nccc",
            "only newlines": b"\n" * 200,
            "multibyte on edges": ("h\u00e9llo w\u00f6rld \u00fc\n" * 120).encode(),
            "invalid utf8": (b"ok\n\xff\xfe bad\n" * 80),
            "overlong then short": b"x" * 1000 + b"\n" + b"tail\n" * 50,
            "short then overlong": b"head\n" * 50 + b"y" * 1000,
            "chunk-sized lines": (b"z" * 63 + b"\n") * 30,
            "window-sized line": b"w" * 299 + b"\n" + b"w" * 300 + b"\n",
            "empty": b"",
        }
        for name, data in cases.items():
            with self.subTest(name):
                p = self._write(data)
                self.assertEqual(list(ss._iter_numbered_lines(p)),
                                 list(self._old_reader(p)))

    def test_new_reader_matches_old_when_pending_meets_the_window(self):
        # 160/660 LN4: with a 64-byte chunk `pending` steps 256 -> 320 and
        # never equals the 300 window, so "at least" against "more than" went
        # untested. A 60-byte chunk lands on 300 exactly. Seeded random
        # inputs, a later NUL, a byte-order mark and lone CRs widen the rest.
        import random
        self._small_windows(chunk=60)
        rng = random.Random(660)
        cases = {
            "exact window": b"q" * 300 + b"\n" + b"r" * 600 + b"\n",
            "nul after the first chunk": b"a" * 100 + b"\x00b\n" * 30,
            "byte-order mark": "\ufeffbom line\n".encode() * 40,
            "lone cr": b"one\rtwo\rthree\n" * 40,
        }
        pieces = [b"a", b"\n", b"\r\n", b"\xc3\xa9", b"\x00", b"\xff", b" "]
        for i in range(25):
            cases["random %d" % i] = b"q" * 64 + b"".join(
                rng.choice(pieces) * rng.randint(1, 120)
                for _ in range(rng.randint(1, 60)))
        for name, data in cases.items():
            with self.subTest(name):
                p = self._write(data)
                self.assertEqual(list(ss._iter_numbered_lines(p)),
                                 list(self._old_reader(p)))

    def test_characters_copied_stay_linear_across_many_chunks(self):
        # 160/660 LN4: the linearity check below reads one file smaller than
        # one read chunk; this one crosses some 1,300 chunks.
        self._small_windows()
        data = b"0123456789abcdef\n" * 5000
        p = self._write(data)
        n, copied = self._copied(ss._iter_numbered_lines, p)
        self.assertEqual(n, 5000)
        self.assertLessEqual(copied, 3 * len(data))

    @staticmethod
    def _counting_decoder(counter, real_factory):

        class CountingStr(str):
            def __getitem__(self, key):
                out = str.__getitem__(self, key)
                if isinstance(key, slice):
                    counter[0] += len(out)
                    return CountingStr(out)
                return out

            def __add__(self, other):
                return CountingStr(str.__add__(self, other))

            def __radd__(self, other):
                return CountingStr(str.__add__(other, self))

        inner = real_factory("utf-8")(errors="replace")

        class Decoder:
            def decode(self, data, final=False):
                return CountingStr(inner.decode(data, final))
        return Decoder()

    def _copied(self, reader, path):
        import codecs as codecs_module
        from unittest import mock
        counter = [0]
        real = codecs_module.getincrementaldecoder
        with mock.patch.object(ss.codecs, "getincrementaldecoder",
                               lambda *a, **k: (lambda **kw: self._counting_decoder(counter, real))):
            n = sum(1 for _ in reader(path))
        return n, counter[0]

    def test_characters_copied_are_linear_in_the_input(self):
        # Many short lines per chunk is the shape that was quadratic. Count
        # the characters the reader slices instead of timing it.
        data = b"0123456789abcdef\n" * 20000          # 340 KB, 20k lines
        p = self._write(data)
        n, copied = self._copied(ss._iter_numbered_lines, p)
        self.assertEqual(n, 20000)
        self.assertLessEqual(copied, 3 * len(data),
                             f"reader sliced {copied} characters for "
                             f"{len(data)} of input: not linear (110/140)")
        # The oracle must fail the same bound, or the check proves nothing.
        _, old_copied = self._copied(self._old_reader, p)
        self.assertGreater(old_copied, 10 * len(data))


class GatesAreNecessary(unittest.TestCase):
    """110/130 (lever 4) — each per-rule pre-filter in `ss.NAMED_GATES`, the
    `assigned` key-tail gate and the 32-character entropy floor must be
    NECESSARY for their rule: if the rule's regex matches a line, the gate
    must pass it. A gate that rejects a line its rule would match is a silent
    false negative in a credential scanner. Proven by gate-vs-regex on a
    corpus that reaches every gated rule, and by a gated scan equal to the
    same scan with every gate removed. Every value is synthetic."""

    POSITIVES = (
        "-----BEGIN PRIVATE KEY-----", "-----BEGIN OPENSSH PRIVATE KEY-----",
        "-----BEGIN PGP PRIVATE KEY BLOCK-----",
        "k AKIAABCDEFGHIJKLMNOP", "k ASIAABCDEFGHIJKLMNOP",
        "ghp_" + "a" * 36, "gho_" + "B" * 40, "github_pat_" + "A1b2C3d4E5" * 3,
        "xoxb-1234567890-abcdef",
        "https://hooks.slack.com/services/T000/B000/XXXXabcdef",
        "AIza" + "a1B2c3D4e5" * 3 + "abcde", "GOCSPX-" + "abcDEF123_" * 3,
        "sk_live_" + "a1B2c3D4e5" * 3, "rk_test_" + "a" * 24,
        "sk-ant-" + "abcdef-123456" * 2, "sk-proj-" + "abcdefghij1234567890ab",
        "sk-" + "a" * 22, "npm_" + "a1B2c3D4e5" * 3 + "abcdef",
        "SK" + "0123456789abcdef" * 2, "SG.abcdefghijklmnop.abcdefghijklmnop",
        "eyJhbGciOiJI.eyJzdWIiOiIx.abcdefghij",
        "postgres://user:s3cretpw@db.internal/x",
        "password = Gk8xQvie2mNfR7pLzW3d", "REDIS_PASSWORD=Abc123xyzQ9fgh",
        "api_key: 0123456789abcdef0123456789abcdef",
        "secret =\tcorrect-horse-battery-staple", "token: 'Gk8xQvie2mNfR7pL'",
        "val Gk8xQvie2mNfR7pLzW3dTaHbQq9xYzAbCd",
        "hex 0123456789abcdef0123456789abcdef0123abcd",
        "fp SHA256:abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMN012",
        "see https://api.example.com/download?sig=Gk8xQvie2mNfR7pLzW3dTaHbQq9xYz",
        "ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIGk8xQvie2mNfR7pLzW3dTaHbQq9xYzAbCd pubkey",
    )
    NOISE = (
        "gh", "github", "_", "sk", "SK", "k_", "://", "@", "AKIA", "ASIA", ".eyJ",
        "token", "pass", ":", "=", " = ", ": ", "\"", "'", " ", "\t", "-", ".",
        "x", "1", "a" * 33, "A" * 40, "example", "<redacted>", "${VAR}",
        "secretscan:allow: r", "secretscan:allow:assigned-secret: r",
        "secretscan:allow:high-entropy: r", "secretscan:allow",
        "\u212a", "\u017f", "\u0130", "\u00e9",
    )

    @classmethod
    def lines(cls, n=6000):
        import random
        rng = random.Random(130)
        out = list(cls.POSITIVES) + list(cls.NOISE)
        alphabet = "abcxyzAKIZ0123456789:-.,@=_ '\"`;\t/+()[]{}"
        for _ in range(n):
            parts = [rng.choice(cls.NOISE) for _ in range(rng.randint(0, 3))]
            p = rng.choice(cls.POSITIVES)
            if rng.random() < .5 and p:           # a near miss: break one char
                i = rng.randrange(len(p))
                p = p[:i] + rng.choice((alphabet[rng.randrange(len(alphabet))], "")) + p[i + 1:]
            parts.insert(rng.randint(0, len(parts)), p)
            out.append("".join(parts))
        return out

    def test_every_gate_names_a_real_rule(self):
        # A typo'd name would be a rule silently running ungated forever.
        self.assertLessEqual(set(ss.NAMED_GATES), {p.name for p in ss.NAMED})

    def test_a_rule_that_matches_always_passes_its_gate(self):
        exercised = set()
        for line in self.lines():
            for pat in ss.NAMED:
                gate = ss.NAMED_GATES.get(pat.name)
                if gate is None or not pat.regex.search(line):
                    continue
                exercised.add(pat.name)
                self.assertTrue(gate(line),
                                f"gate for {pat.name} rejects a line it matches: {line!r}")
            if ss.SECRET_KEY_RX.search(line):
                exercised.add("assigned")
                self.assertTrue(ss._ASSIGNED_TAIL_RX.search(line), line)
            if ss.HIGH_ENTROPY_RX.search(line):
                exercised.add("entropy")
                self.assertGreaterEqual(len(line), ss.HIGH_ENTROPY_MIN_LEN)
        # The corpus must reach every gated rule, or the check is vacuous.
        self.assertEqual(exercised, set(ss.NAMED_GATES) | {"assigned", "entropy"})

    def test_the_entropy_floor_is_the_patterns_own_minimum(self):
        # The `len(line) >= HIGH_ENTROPY_MIN_LEN` skip restates `{32,}`.
        self.assertIn("{%d,}" % ss.HIGH_ENTROPY_MIN_LEN, ss.HIGH_ENTROPY_RX.pattern)
        self.assertIsNotNone(ss.HIGH_ENTROPY_RX.search("a" * ss.HIGH_ENTROPY_MIN_LEN))
        self.assertIsNone(ss.HIGH_ENTROPY_RX.search("a" * (ss.HIGH_ENTROPY_MIN_LEN - 1)))

    def test_gated_scan_equals_ungated_scan(self):
        from unittest import mock
        import dataclasses
        lines = list(enumerate(self.lines(3000), start=1))
        for disabled in (frozenset(), frozenset({"assigned"}), frozenset({"high-entropy"}),
                         frozenset({"low-variety-entropy"}), frozenset({"jwt", "openai-key"})):
            t_gated = ss.Tally()
            gated = ss.scan_lines("p", lines, disabled, t_gated)
            # One home for the table (GT3): patching NAMED_GATES and the memo
            # is enough.
            with mock.patch.object(ss, "NAMED_GATES", {}), \
                    mock.patch.object(ss, "_ACTIVE_CACHE", {}), \
                    mock.patch.object(ss, "_ASSIGNED_TAIL_RX", re.compile("")), \
                    mock.patch.object(ss, "HIGH_ENTROPY_MIN_LEN", 0):
                t_plain = ss.Tally()
                plain = ss.scan_lines("p", lines, disabled, t_plain)
            self.assertTrue(plain, "the corpus must produce findings")
            self.assertEqual([dataclasses.asdict(f) for f in gated],
                             [dataclasses.asdict(f) for f in plain], disabled)
            self.assertEqual(dataclasses.asdict(t_gated), dataclasses.asdict(t_plain), disabled)

    def test_gates_hold_over_a_corpus_generated_from_the_regexes(self):
        """GT2 (160/720): built from each gated rule's own regex, one line per
        alternative of every alternation, so a branch added under the same
        name is exercised the day it is added."""
        for pat in ss.NAMED:
            gate = ss.NAMED_GATES.get(pat.name)
            if gate is None:
                continue
            with self.subTest(pat.name):
                rx = getattr(pat.regex, "original", pat.regex)
                matched = [t for t in rxsupport.samples(rx) if rx.search(t)]
                self.assertTrue(matched, f"no sample of {pat.name} matches it: "
                                "extend test_support_regex or add a POSITIVE")
                for line in matched:
                    self.assertTrue(gate(line),
                                    f"gate for {pat.name} rejects {line!r}")

    def test_every_top_level_alternative_of_a_gated_rule_passes_its_gate(self):
        seen = 0
        for pat in ss.NAMED:
            gate = ss.NAMED_GATES.get(pat.name)
            rx = getattr(pat.regex, "original", pat.regex)
            branches = rxsupport.top_level_branches(rx.pattern)
            if gate is None or len(branches) < 2:
                continue
            for src in branches:
                seen += 1
                brx = re.compile(src, rx.flags)
                got = [t for t in rxsupport.samples(brx) if brx.search(t)]
                with self.subTest(rule=pat.name, branch=src):
                    self.assertTrue(got)
                    self.assertTrue(all(gate(t) for t in got))
        self.assertGreaterEqual(seen, 2, "github-token has two top-level branches")

    def test_no_named_rule_is_case_insensitive(self):
        """GT2 (b): 'no NAMED rule carries (?i)' was a comment; every literal
        gate is case-sensitive because of it. A case-insensitive rule needs a
        flag-aware gate, which none of the literal gates is."""
        for pat in ss.NAMED:
            rx = getattr(pat.regex, "original", pat.regex)
            self.assertEqual(0, rx.flags & re.IGNORECASE,
                             f"{pat.name} is case-insensitive: its gate is not")

    def test_the_gate_is_declared_on_the_rule_and_the_table_is_derived(self):
        """GT3: one home."""
        self.assertEqual(ss.NAMED_GATES, {p.name: p.gate for p in ss.NAMED
                                          if p.gate is not None})
        self.assertFalse(hasattr(ss, "_NAMED_GATED"))

    def test_the_entropy_pass_is_not_a_continue_past_the_rest_of_the_loop(self):
        """GT4: a step added after the entropy pass must run on every line,
        not only on lines that had an entropy match. The pass used to end the
        loop body with `continue`, correct only while it was the last step."""
        import inspect
        src = inspect.getsource(ss.scan_lines)
        self.assertNotIn("if first is None:", src)
        self.assertIn("if first is not None:", src)

    def test_the_marker_regex_needs_the_marker_literal(self):
        # The `ALLOW_MARKER in line` guard in scan_lines rests on this.
        for line in self.lines(2000):
            if ss.ALLOW_RX.search(line):
                self.assertIn(ss.ALLOW_MARKER, line)
        self.assertIsNotNone(ss.ALLOW_RX.search("x secretscan:allow: reason"))


class StagedPositionalScope(unittest.TestCase):
    """115/360 — a staged positional is a repo-relative scope, and its
    spelling must not decide whether the scan runs. A bare `.` became the
    prefix `./`, matched no git path, emptied the set and printed clean over a
    planted finding. `.` now means no restriction, `./docs` means `docs`, and
    a path leaving the repo is refused. A scope that merely excludes every
    staged file is NOT refused: the hook plane passes the check's declared
    scope, and a commit touching only files outside it is a legitimate pass.
    Since 160/950 git decides what a positional names, so a spelling git does
    not know (a typo, the wrong case) is refused, never read as clean.
    """

    # Assembled so this file does not itself carry the shape it plants.
    BAD = "token = " + "aB3dE5fG7hJ9kL1m" + "N3pQ5rS7tU9vW1xY3z"

    def setUp(self):
        self.repo = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.repo, ignore_errors=True)
        subprocess.run(["git", "-C", str(self.repo), "init", "-q"], check=True)

        old = os.getcwd()
        os.chdir(self.repo)
        self.addCleanup(os.chdir, old)
        for d in ("docs", "src", "src-extra", "caf\u00e9"):
            (self.repo / d).mkdir()
        (self.repo / "src" / "keep.txt").write_text("kept\n")
        # `src` is tracked with nothing staged under it; `src-extra` shares
        # its name prefix and holds the planted finding (160/950 QS4/QU1).
        self._git("add", "--", "src/keep.txt")
        self._git("commit", "-q", "-m", "seed")
        (self.repo / "docs" / "a.txt").write_text(self.BAD + "\n")
        (self.repo / "src-extra" / "b.txt").write_text(self.BAD + "\n")
        (self.repo / "caf\u00e9" / "c.txt").write_text(self.BAD + "\n")
        self._git("add", "--", "docs/a.txt", "src-extra/b.txt", "caf\u00e9/c.txt")

    def _git(self, *args):
        # Host-independent: a fixture commit must not inherit the host's
        # signing or identity config (160/950 QS9).
        subprocess.run(
            ["git", "-C", str(self.repo), "-c", "user.name=t",
             "-c", "user.email=t",
             "-c", "commit.gpgsign=false", *args],
            check=True, capture_output=True)

    def _main(self, *paths):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = ss.main(["--staged", "--root", str(self.repo), *paths])
        return code, err.getvalue()

    def test_bare_dot_scans_the_staged_set(self):
        self.assertEqual(1, self._main(".")[0])
        self.assertEqual(1, self._main("./")[0])

    def test_dot_slash_prefix_means_the_same_path_without_it(self):
        self.assertEqual(1, self._main("./docs")[0])
        self.assertEqual(1, self._main("./docs/")[0])
        self.assertEqual(1, self._main("docs//")[0])
        self.assertEqual(1, self._main("docs")[0])

    def test_no_positional_still_scans(self):
        self.assertEqual(1, self._main()[0])

    def test_a_path_leaving_the_repo_is_refused(self):
        for p in ("..", "../x", "./../x", "docs/../../x"):
            with self.subTest(p=p):
                code, err = self._main(p)
                self.assertEqual(2, code, "an environment error, not a pass")
                self.assertIn("climb out of the repo", err)

    def test_prefix_boundary_is_a_directory_not_a_name_prefix(self):
        """`src` is the `src/` subtree, not every path starting `src`: the
        planted finding sits in `src-extra/` and a `src` scope must not reach
        it, while `src-extra` must (160/950 QS4)."""
        self.assertEqual(0, self._main("src")[0])
        self.assertEqual(1, self._main("src-extra")[0])
        self.assertEqual(1, self._main("src", "src-extra")[0])

    def test_an_exact_file_positional_is_that_file(self):
        """The file/directory distinction each guard copy must pin (QU1)."""
        self.assertEqual(1, self._main("docs/a.txt")[0])
        self.assertEqual(1, self._main("./docs/a.txt")[0])
        self.assertEqual(0, self._main("src/keep.txt")[0])

    def test_a_scope_with_nothing_staged_under_it_is_not_refused(self):
        """The hook plane's shape: a tracked directory this commit does not
        touch. Filtering to nothing here is scope, not spelling."""
        self.assertEqual(0, self._main("src")[0])
        self.assertEqual(0, self._main("./src")[0])

    def test_a_positional_git_does_not_know_is_refused(self):
        """160/950 QS1/QS2: a typo, a literal glob, an unexpanded `~`, or a
        spelling that differs from git's by CASE names no path git lists. It
        used to filter the set to nothing and exit 0 over a planted finding."""
        for p in ("no-such-dir", "docs/*", "~/docs", "Docs", "DOCS/a.txt",
                  "Docs/a.txt", "docs/A.txt"):
            with self.subTest(p=p):
                code, err = self._main(p)
                self.assertEqual(2, code, "an environment error, not a pass")
                self.assertIn("name nothing git knows", err)

    def test_one_unknown_positional_refuses_even_beside_a_known_one(self):
        code, err = self._main("docs", "Docs")
        self.assertEqual(2, code)
        self.assertIn("Docs", err)

    def test_a_unicode_variant_spelling_never_reads_clean(self):
        """160/950 QS1: the filesystem forgives a decomposed (NFD) spelling of
        the NFC directory git stores. Git resolves it (macOS precomposes) or
        the positional is refused; exit 0 over the planted finding is the bug."""
        nfd = unicodedata.normalize("NFD", "caf\u00e9")
        self.assertNotEqual(nfd, "caf\u00e9")
        for spelling in (nfd, nfd + "/c.txt"):
            with self.subTest(spelling=spelling):
                code, _err = self._main(spelling)
                self.assertIn(code, (1, 2))
        self.assertEqual(1, self._main("caf\u00e9")[0])

    def test_the_cwd_repo_must_be_the_root_repo(self):
        """160/950 QS3: the staged diff is the cwd repo's. A cwd in another
        repo with `--root` here read the wrong index and printed clean."""
        other = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, other, ignore_errors=True)
        subprocess.run(["git", "-C", str(other), "init", "-q"], check=True)
        os.chdir(other)
        for paths in ((), ("docs",)):
            with self.subTest(paths=paths):
                code, err = self._main(*paths)
                self.assertEqual(2, code, "an environment error, not a pass")
                self.assertIn("not the repo --root names", err)

    def test_a_subdirectory_cwd_reads_the_same_scope(self):
        """Positionals are repo-root-relative whatever the cwd (QS3)."""
        os.chdir(self.repo / "docs")
        self.assertEqual(1, self._main("docs")[0])
        self.assertEqual(1, self._main("docs/a.txt")[0])
        self.assertEqual(1, self._main(".")[0])
        code, err = self._main("a.txt")      # cwd-relative: not git's spelling
        self.assertEqual(2, code)
        self.assertIn("name nothing git knows", err)




# ===========================================================================
# 320/790 — the body of a PEM public certificate / public key.
#
# `PUBLIC_KEY_RX` exempted the BEGIN line and nothing under it, so a 14-line
# certificate gave one `[medium/entropy]` finding per body line, and the only
# route left was a whole-file `.secretscanignore` that blinds every rule. The
# block is now recognised as a unit. Every test below that guards the other
# direction (what must NOT be exempt) is written to fail on the naive version —
# "any line between a BEGIN and an END", or "any BEGIN CERTIFICATE to the end of
# the file" — not merely to pass on the careful one.
# ===========================================================================
import base64
import random

PEM_BEGIN_CERT = "-----BEGIN CERTIFICATE-----"
PEM_END_CERT = "-----END CERTIFICATE-----"
PEM_BEGIN_PUB = "-----BEGIN PUBLIC KEY-----"
PEM_END_PUB = "-----END PUBLIC KEY-----"
# The private headers are assembled so this file does not carry them whole.
PEM_PRIVATE_LABELS = ("PRIVATE KEY", "RSA PRIVATE KEY", "EC PRIVATE KEY",
                      "OPENSSH PRIVATE KEY", "ENCRYPTED PRIVATE KEY")


def der_blob(size, seed=13):
    """Random bytes wrapped as ONE DER SEQUENCE (tag, long-form length that
    accounts for every byte) opening with an inner SEQUENCE — the structure a certificate or a
    SubjectPublicKeyInfo has, with no real key behind it."""
    rng = random.Random(seed)
    # SubjectPublicKeyInfo's element sequence, `SEQUENCE, BIT STRING` (one of
    # the two public shapes, 160/1030 PM2), the BIT STRING sized so the body is
    # exactly `size` bytes
    for k in (10, 11):           # one of the two always fits a length-octet step
        first = bytes([0x30, k]) + rng.randbytes(k)
        rest = size - len(first)
        fits = [c for c in range(max(rest - 6, 1), rest)
                if len(_der(0x03, bytes(c))) == rest]
        if fits:
            break
    assert fits, size
    body = first + _der(0x03, b"\x00" + rng.randbytes(fits[0] - 1))
    assert len(body) == size, (len(body), size)
    n = len(body)
    if n < 0x80:
        head = bytes([0x30, n])
    elif n < 0x100:
        head = bytes([0x30, 0x81, n])
    elif n < 0x10000:
        head = bytes([0x30, 0x82]) + n.to_bytes(2, "big")
    else:
        head = bytes([0x30, 0x83]) + n.to_bytes(3, "big")
    return head + body


def pem_lines(label, raw, width=64):
    b64 = base64.b64encode(raw).decode()
    return ([f"-----BEGIN {label}-----"]
            + [b64[i:i + width] for i in range(0, len(b64), width)]
            + [f"-----END {label}-----"])


def flagged_lines(lines, **kw):
    """Line numbers carrying a finding, scanning `lines` as one file."""
    return {f.line for f in ss.scan_text("t", "\n".join(lines) + "\n", **kw)}


# A real self-signed certificate (CN=example.test) and its public key: public
# material by definition. The private half is NOT in this file — it would be real
# key material in a public repo, so the private-key shapes below are synthetic.
REAL_PEM_BODIES = {
    "CERT": (
        "MIICEjCCAbgCCQCO8Z6km5ufPjAKBggqhkjOPQQDAjAXMRUwEwYDVQQDDAxleGFt"
        "cGxlLnRlc3QwHhcNMjYxMTA2MDU0OTIwWhcNMjYxMjA2MDU0OTIwWjAXMRUwEwYD"
        "VQQDDAxleGFtcGxlLnRlc3QwggFLMIIBAwYHKoZIzj0CATCB9wIBATAsBgcqhkjO"
        "PQEBAiEA/////wAAAAEAAAAAAAAAAAAAAAD///////////////8wWwQg/////wAA"
        "AAEAAAAAAAAAAAAAAAD///////////////wEIFrGNdiqOpPns+u9VXaYhrxlHQaw"
        "zFOw9jvOPD4n0mBLAxUAxJ02CIbnBJNqZnjhE50mt4GffpAEQQRrF9Hy4SxCR/i8"
        "5uVjpEDydwN9gS3rM6D0oTlF2JjClk/jQuL+Gn+bjufrSnwPnhYrzjNXazFezsu2"
        "QGg3v1H1AiEA/////wAAAAD//////////7zm+q2nF56E87nKwvxjJVECAQEDQgAE"
        "YjbZY/g+eWuxWmYWBrPFo2t+qAQxJfAxmf1f2lFiIymVopw0uNvXjA/SLATyeOEH"
        "YBSIJbvrxnra3o7wEoFATjAKBggqhkjOPQQDAgNIADBFAiEAl+uV+HZOv0bxWQkB"
        "w0gLWKf4GGAa+5ZKz59wPh1/3MsCIDW9HFeTfEmcVt0IDM5fOFwEzjPgRthIXujZ"
        "g/n3Evzq"
    ),
    "PUB": (
        "MIIBSzCCAQMGByqGSM49AgEwgfcCAQEwLAYHKoZIzj0BAQIhAP////8AAAABAAAA"
        "AAAAAAAAAAAA////////////////MFsEIP////8AAAABAAAAAAAAAAAAAAAA////"
        "///////////8BCBaxjXYqjqT57PrvVV2mIa8ZR0GsMxTsPY7zjw+J9JgSwMVAMSd"
        "NgiG5wSTamZ44ROdJreBn36QBEEEaxfR8uEsQkf4vOblY6RA8ncDfYEt6zOg9KE5"
        "RdiYwpZP40Li/hp/m47n60p8D54WK84zV2sxXs7LtkBoN79R9QIhAP////8AAAAA"
        "//////////+85vqtpxeehPO5ysL8YyVRAgEBA0IABGI22WP4PnlrsVpmFgazxaNr"
        "fqgEMSXwMZn9X9pRYiMplaKcNLjb14wP0iwE8njhB2AUiCW768Z62t6O8BKBQE4="
    ),
}


def _der(tag, content):
    n = len(content)
    if n < 0x80:
        head = bytes([tag, n])
    else:
        octets = n.to_bytes((n.bit_length() + 7) // 8, "big")
        head = bytes([tag, 0x80 | len(octets)]) + octets
    return head + content


def _der_int(rng, size):
    """A positive INTEGER of `size` random bytes (a leading zero if needed)."""
    v = bytes([rng.randrange(1, 256)]) + rng.randbytes(size - 1)
    return _der(0x02, (b"\x00" + v) if v[0] & 0x80 else v)


OID_RSA = bytes.fromhex("2a864886f70d010101")        # rsaEncryption
OID_EC = bytes.fromhex("2a8648ce3d0201")             # id-ecPublicKey
OID_P256 = bytes.fromhex("2a8648ce3d030107")         # prime256v1


def synthetic_private_der(kind, seed=21):
    """Random bytes in the ASN.1 OUTLINE of each private-key form — SEQUENCE
    opening with an INTEGER version — and no key behind them. Sized like the
    real thing (EC about 170 bytes, RSA about 1200) so they span several body
    lines and trip the entropy net bare."""
    rng = random.Random(seed)
    if kind == "RSA_PKCS1":      # RSAPrivateKey
        ints = [_der(0x02, b"\x00"), _der_int(rng, 257), _der(0x02, b"\x01\x00\x01"),
                _der_int(rng, 256)] + [_der_int(rng, n) for n in (129, 129, 128, 128, 128)]
        return _der(0x30, b"".join(ints))
    if kind == "RSA_PKCS8":      # PrivateKeyInfo
        algo = _der(0x30, _der(0x06, OID_RSA) + _der(0x05, b""))
        return _der(0x30, _der(0x02, b"\x00") + algo + _der(0x04, rng.randbytes(1190)))
    if kind == "EC_PKCS8":
        algo = _der(0x30, _der(0x06, OID_EC) + _der(0x06, OID_P256))
        return _der(0x30, _der(0x02, b"\x00") + algo + _der(0x04, rng.randbytes(121)))
    if kind == "EC_SEC1":        # ECPrivateKey
        return _der(0x30, _der(0x02, b"\x01") + _der(0x04, rng.randbytes(32))
                    + _der(0xA0, _der(0x06, OID_P256))
                    + _der(0xA1, _der(0x03, b"\x00" + rng.randbytes(65))))
    if kind == "ENC_PKCS8":      # EncryptedPrivateKeyInfo: SEQUENCE{SEQUENCE, OCTET STRING}
        algo = _der(0x30, _der(0x06, bytes.fromhex("2a864886f70d01050d"))  # PBES2
                    + _der(0x30, rng.randbytes(60)))
        return _der(0x30, algo + _der(0x04, rng.randbytes(1200)))
    if kind == "ED_PKCS8":       # a 48-byte PrivateKeyInfo, under the bare-run floor
        algo = _der(0x30, _der(0x06, bytes.fromhex("2b6570")))
        return _der(0x30, _der(0x02, b"\x00") + algo
                    + _der(0x04, _der(0x04, rng.randbytes(32))))
    raise KeyError(kind)


class PublicPemBody(unittest.TestCase):
    CERT = pem_lines("CERTIFICATE", der_blob(476))     # 10 body lines
    BODY = CERT[1:-1]

    # --- the control: the claim is only meaningful if the bare body blocks
    def test_the_bare_body_blocks_on_every_line(self):
        self.assertEqual(set(range(1, len(self.BODY) + 1)), flagged_lines(self.BODY))

    # --- the fix
    def test_certificate_body_is_clean_and_counted(self):
        tally = ss.Tally()
        out = ss.scan_text("c.pem", "\n".join(self.CERT) + "\n", frozenset(), tally)
        self.assertEqual([], out)
        self.assertGreaterEqual(tally.public_key_spans, len(self.BODY) - 2)
        self.assertEqual(0, tally.marker_total)

    def test_public_key_body_is_clean(self):
        spki = pem_lines("PUBLIC KEY", der_blob(91, seed=3))
        self.assertEqual(set(), flagged_lines(spki))

    def test_summary_field_set_is_unchanged(self):
        # Reuses `public_key_spans`: no counter added, so two runs still compare.
        self.assertEqual(ss.Tally().summary().count(" · "),
                         ss.Tally(public_key_spans=5).summary().count(" · "))
        self.assertIn("5 by public-key line", ss.Tally(public_key_spans=5).summary())

    def test_crlf_and_indented_blocks_are_recognised(self):
        crlf = [ln + "\r" for ln in self.CERT]
        self.assertEqual(set(), flagged_lines(crlf))
        yaml = ["ca.crt: |"] + ["    " + ln for ln in self.CERT]
        self.assertEqual(set(), flagged_lines(yaml))

    # --- 1: a private key block is never covered, and still says so
    def test_private_key_blocks_stay_flagged(self):
        body = pem_lines("CERTIFICATE", der_blob(476))[1:-1]
        for label in PEM_PRIVATE_LABELS:
            with self.subTest(label=label):
                lines = [f"-----BEGIN {label}-----", *body, f"-----END {label}-----"]
                found = ss.scan_text("k", "\n".join(lines) + "\n")
                self.assertIn("private-key-header", {f.rule for f in found})
                self.assertEqual(set(range(2, len(body) + 2)) | {1},
                                 {f.line for f in found})

    def test_private_label_is_not_a_public_label(self):
        # A header merely CONTAINING the words must not open a block.
        for hdr in ("-----BEGIN PRIVATE KEY-----", "-----BEGIN RSA PUBLIC KEY-----",
                    "-----BEGIN X CERTIFICATE-----", "-----BEGIN CERTIFICATE REQUEST-----"):
            with self.subTest(hdr=hdr):
                lines = [hdr, *self.BODY, hdr.replace("BEGIN", "END")]
                self.assertTrue(set(range(2, len(self.BODY) + 2)) <= flagged_lines(lines))

    # --- 2: an unclosed block must not suppress to end of file
    def test_unclosed_block_suppresses_nothing(self):
        later = ["notes follow", *self.BODY]        # more pure base64 after it
        lines = [PEM_BEGIN_CERT, *self.BODY, *later]
        self.assertTrue(set(range(2, len(self.BODY) + 2)) <= flagged_lines(lines))
        self.assertTrue(set(range(len(self.BODY) + 3, len(lines) + 1))
                        <= flagged_lines(lines))

    def test_block_past_the_bound_suppresses_nothing(self):
        # It does close, but not within the bound (documented at 2048 lines of
        # body, ~96 KiB of DER): 2100 lines is over it by any reading.
        big = pem_lines("CERTIFICATE", der_blob(48 * 2100 - 5))
        self.assertEqual(2100, len(big) - 2)
        found = {f.line for f in ss.scan_text("big", "\n".join(big) + "\n")}
        self.assertTrue(found, "an over-long block must not be exempt")
        self.assertIn(2, found)
        # a certificate of the largest size in current use (SLH-DSA-256f, about
        # 50 KB, about 1,050 lines) is under it, and exempt
        slh = pem_lines("CERTIFICATE", der_blob(50_000))
        self.assertGreater(len(slh) - 2, 1000)
        self.assertEqual(set(), flagged_lines(slh))

    def test_empty_block_is_not_a_block(self):
        # 160/1030 PM4 (b): the old form asserted nothing an empty block could
        # change. An empty body is not DER, and the lines after an empty block
        # are outside it, so they are scanned.
        self.assertFalse(ss._pem_body_is_der([]))
        lines = [PEM_BEGIN_CERT, PEM_END_CERT, *self.BODY]
        self.assertEqual(set(range(3, len(self.BODY) + 3)), flagged_lines(lines))

    def test_an_indefinite_length_is_not_der(self):
        # 160/1030 PM4 (c): 0x80 is BER's indefinite length, never DER's.
        self.assertIsNone(ss._der_element(bytes([0x30, 0x80, 0, 0]), 0))
        self.assertIsNotNone(ss._der_element(bytes([0x30, 0x02, 0, 0]), 0))

    def test_a_begin_with_text_before_it_opens_no_block(self):
        # 160/1030 PM4 (d): the header must be the whole stripped line.
        lines = ["x" + PEM_BEGIN_CERT, *self.BODY, PEM_END_CERT]
        self.assertTrue(set(range(2, len(self.BODY) + 2)) <= flagged_lines(lines))

    def test_the_encrypted_pkcs8_outline_is_not_a_public_shape(self):
        # 160/1030 PM2: SEQUENCE{SEQUENCE, OCTET STRING} has a SEQUENCE first.
        self.assertFalse(ss._is_der_sequence(synthetic_private_der("ENC_PKCS8")))
        self.assertTrue(ss._is_der_sequence(base64.b64decode(REAL_PEM_BODIES["CERT"])))
        self.assertTrue(ss._is_der_sequence(base64.b64decode(REAL_PEM_BODIES["PUB"])))

    def test_a_line_too_long_to_hold_voids_the_block(self):
        # 160/1030 PM3: the buffer holds a body line whole, so its bound is set
        # by the longest line it will hold.
        pad = " " * (ss.PEM_MAX_HELD_LINE + 1 - len(self.BODY[2]))
        lines = [PEM_BEGIN_CERT, *self.BODY[:2], pad + self.BODY[2], *self.BODY[3:],
                 PEM_END_CERT]
        self.assertTrue({2, 3} <= flagged_lines(lines))
        ok = " " * (ss.PEM_MAX_HELD_LINE - len(self.BODY[2]))
        lines[3] = ok + self.BODY[2]
        self.assertEqual(set(), flagged_lines(lines))

    def test_an_open_block_holds_bounded_memory(self):
        # 160/1030 PM3, measured: 300 body lines each indented by 100 000
        # spaces were held whole (about 30 MB); each is now dropped at once.
        import tracemalloc
        body = self.BODY[0]

        def items():
            yield (1, PEM_BEGIN_CERT, None)
            for n in range(2, 302):
                yield (n, " " * 100_000 + body, None)
        tracemalloc.start()
        try:
            for _ in ss.pem_exempt_stream(items()):
                pass
            _cur, peak = tracemalloc.get_traced_memory()
        finally:
            tracemalloc.stop()
        self.assertLess(peak, 4 * 1024 * 1024, peak)

    def test_staged_pem_lines_never_holds_a_long_blob_line_whole(self):
        # 160/1030 PM3: measured through the reader the hook uses.
        import tracemalloc
        long_line = b" " * (20 * 1024 * 1024) + self.BODY[0].encode() + b"\n"
        blob = io.BytesIO(b"\n".join(ln.encode() for ln in self.CERT[:1])
                          + b"\n" + long_line
                          + b"\n".join(ln.encode() for ln in self.CERT[2:]) + b"\n")

        @contextlib.contextmanager
        def fake(_p):
            yield blob
        real = ss.report.staged_blob
        ss.report.staged_blob = fake
        tracemalloc.start()
        try:
            got = ss.staged_pem_lines("c.pem", [(3, self.BODY[1])])
            _cur, peak = tracemalloc.get_traced_memory()
        finally:
            tracemalloc.stop()
            ss.report.staged_blob = real
        self.assertEqual(frozenset(), got, "a line too long to hold voids the block")
        self.assertLess(peak, 4 * 1024 * 1024, peak)

    def test_the_staged_blob_is_read_under_the_cap(self):
        # 160/1030 PM3: `for raw in stream` held a line whole at any length.
        cap = ss.PEM_MAX_HELD_LINE
        stream = io.BytesIO(b"a\n" + b"x" * (5 * cap) + b"\nb\n" + b"y" * cap + b"\n")
        got = list(ss._bounded_blob_lines(stream))
        self.assertEqual([1, 2, 3, 4], [n for n, _l in got])
        self.assertEqual(cap + 1, len(got[1][1]))
        self.assertEqual(b"b\n", got[2][1])
        self.assertEqual(b"y" * cap + b"\n", got[3][1])

    # --- 3: a private BEGIN inside an open certificate block ends it at once
    def test_private_begin_inside_a_certificate_block(self):
        priv = "-----BEGIN OPENSSH " + "PRIVATE KEY-----"
        part = pem_lines("CERTIFICATE", der_blob(476))[1:-1]
        lines = [PEM_BEGIN_CERT, *part[:2], priv, *part[2:], PEM_END_CERT]
        found = ss.scan_text("t", "\n".join(lines) + "\n")
        flagged = {f.line for f in found}
        self.assertIn("private-key-header", {f.rule for f in found})
        # the private key's body, which a naive "until END CERTIFICATE" exempts
        self.assertTrue(set(range(5, 5 + len(part) - 2)) <= flagged, flagged)
        # and the certificate lines before it are voided too (fail closed)
        self.assertTrue({2, 3} <= flagged)

    def test_a_mismatched_end_label_voids_the_block(self):
        lines = [PEM_BEGIN_CERT, *self.BODY, "-----END PUBLIC KEY-----"]
        self.assertTrue(set(range(2, len(self.BODY) + 2)) <= flagged_lines(lines))

    # --- 4: only pure base64 lines are body; named rules still fire
    def test_a_credential_line_inside_voids_the_block(self):
        pw = "password=" + "Hunter2xyzQw82Lmfhtxz47Kdms4hq82"
        lines = [PEM_BEGIN_CERT, *self.BODY[:3], pw, *self.BODY[3:], PEM_END_CERT]
        found = ss.scan_text("t", "\n".join(lines) + "\n")
        self.assertIn("assigned-secret", {f.rule for f in found})
        self.assertTrue({2, 3, 4} <= {f.line for f in found})

    def test_an_aws_key_inside_still_fires(self):
        lines = [PEM_BEGIN_CERT, *self.BODY[:3], "key AKIAIOSFODNN7EXAMPLE",
                 *self.BODY[3:], PEM_END_CERT]
        self.assertIn("aws-access-key-id",
                      {f.rule for f in ss.scan_text("t", "\n".join(lines) + "\n")})

    def test_non_base64_entropy_line_inside_is_not_exempt(self):
        # `_` and `-` are in the entropy net's class and not in base64's. A line
        # of them between BEGIN and END is not body, and an implementation that
        # exempts "everything in the span" would let it through.
        sneaky = "Zx91Kdms4hq82Tvb_Qw82Lmfhtxz47-Gk8xQvie2mNf"
        lines = [PEM_BEGIN_CERT, *self.BODY[:3], sneaky, *self.BODY[3:], PEM_END_CERT]
        self.assertIn(5, flagged_lines(lines))

    def test_overlong_line_inside_is_not_body(self):
        # RFC 7468: at most 76 characters. 77 of pure base64 is not a body line.
        wide = pem_lines("CERTIFICATE", der_blob(476), width=77)
        self.assertEqual(77, len(wide[1]))
        self.assertTrue(flagged_lines(wide))

    def test_secret_in_a_forged_certificate_wrapper_is_not_exempt(self):
        # Pure base64, right line width, right headers — but it is not a DER
        # SEQUENCE, so it is not a certificate.
        secret = base64.b64encode(random.Random(1).randbytes(476)).decode()
        forged = [PEM_BEGIN_CERT, *[secret[i:i + 64] for i in range(0, len(secret), 64)],
                  PEM_END_CERT]
        self.assertTrue(flagged_lines(forged))

    def test_der_length_must_account_for_every_byte(self):
        raw = der_blob(476) + b"\x00"                 # trailing byte past the SEQUENCE
        self.assertTrue(flagged_lines(pem_lines("CERTIFICATE", raw)))
        raw = der_blob(476)[:-5]                      # truncated
        self.assertTrue(flagged_lines(pem_lines("CERTIFICATE", raw)))

    def test_named_rule_still_runs_on_an_exempt_line(self):
        found = ss.scan_lines("t", [(1, "AKIAIOSFODNN7EXAMPLE")],
                              pem_lines=frozenset({1}))
        self.assertEqual(["aws-access-key-id"], [f.rule for f in found])

    def test_line_numbers_must_be_consecutive(self):
        # What a staged diff of added lines looks like when the BEGIN and the
        # body come from different hunks: not one block.
        numbered = [(1, PEM_BEGIN_CERT)] + [(i + 10, t) for i, t in enumerate(self.BODY)]
        numbered.append((10 + len(self.BODY), PEM_END_CERT))
        self.assertTrue(ss.scan_lines("t", numbered))

    # --- a private key's DER is a SEQUENCE too; its first element is an INTEGER
    @staticmethod
    def _wrap(label, key):
        if key in REAL_PEM_BODIES:
            body = [REAL_PEM_BODIES[key][i:i + 64]
                    for i in range(0, len(REAL_PEM_BODIES[key]), 64)]
        else:
            body = pem_lines(label, synthetic_private_der(key))[1:-1]
        return [f"-----BEGIN {label}-----", *body, f"-----END {label}-----"]

    def test_real_certificate_and_public_key_are_exempt(self):
        self.assertEqual(set(), flagged_lines(self._wrap("CERTIFICATE", "CERT")))
        self.assertEqual(set(), flagged_lines(self._wrap("PUBLIC KEY", "PUB")))

    def test_private_key_shaped_bodies_under_a_public_header_are_flagged(self):
        # Synthetic PKCS#8 (EC and RSA), SEC1 and PKCS#1 outlines, no real key:
        # a mislabel, or an editor gluing a key under a certificate's header.
        # Each is SEQUENCE { INTEGER version, ... }, so the outer-SEQUENCE
        # check alone exempted them.
        # ENC_PKCS8 (160/1030 PM2): its first element IS a SEQUENCE, so the
        # first-element test alone exempted it; the element sequence does not.
        for key in ("EC_PKCS8", "RSA_PKCS8", "EC_SEC1", "RSA_PKCS1", "ENC_PKCS8"):
            for label in ("CERTIFICATE", "PUBLIC KEY"):
                with self.subTest(key=key, label=label):
                    lines = self._wrap(label, key)
                    bare = flagged_lines(lines[1:-1])
                    self.assertTrue(bare, "control: the bare body blocks")
                    self.assertEqual({n + 1 for n in bare}, flagged_lines(lines))

    def test_der_must_open_with_a_nested_sequence(self):
        self.assertTrue(ss._is_der_sequence(der_blob(100)))
        # outer SEQUENCE, first element an INTEGER
        self.assertFalse(ss._is_der_sequence(bytes([0x30, 6, 2, 1, 0, 4, 1, 0])))
        # inner SEQUENCE claims more than the outer body holds
        self.assertFalse(ss._is_der_sequence(bytes([0x30, 4, 0x30, 9, 0, 0])))
        # an outer SEQUENCE with no content
        self.assertFalse(ss._is_der_sequence(bytes([0x30, 0])))

    # --- 6: a chain
    def test_each_certificate_in_a_chain_is_its_own_span(self):
        a = pem_lines("CERTIFICATE", der_blob(476, seed=1))
        b = pem_lines("CERTIFICATE", der_blob(600, seed=2))
        c = pem_lines("CERTIFICATE", der_blob(300, seed=3))
        self.assertEqual(set(), flagged_lines([*a, *b, *c]))

    def test_a_bad_certificate_in_a_chain_does_not_spoil_its_neighbours(self):
        a = pem_lines("CERTIFICATE", der_blob(476, seed=1))
        secret = base64.b64encode(random.Random(5).randbytes(300)).decode()
        forged = [PEM_BEGIN_CERT, *[secret[i:i + 64] for i in range(0, len(secret), 64)],
                  PEM_END_CERT]
        c = pem_lines("CERTIFICATE", der_blob(300, seed=3))
        lines = [*a, *forged, *c]
        found = flagged_lines(lines)
        self.assertEqual(set(), found & set(range(1, len(a) + 1)))
        self.assertEqual(set(), found & set(range(len(a) + len(forged) + 1, len(lines) + 1)))
        self.assertTrue(found & set(range(len(a) + 2, len(a) + len(forged))))

    def test_a_certificate_after_an_unterminated_one_still_stands_alone(self):
        a = [PEM_BEGIN_CERT, *pem_lines("CERTIFICATE", der_blob(476, seed=2))[1:3]]  # two lines that flag bare
        b = pem_lines("CERTIFICATE", der_blob(476, seed=4))
        found = flagged_lines([*a, *b])
        self.assertEqual({2, 3}, found)


class PublicPemBodyWholeFile(unittest.TestCase):
    """The streaming reader (`_scan_file`) sees one line at a time; the verdict
    on a block arrives at its END line."""

    def _scan(self, name, lines):
        d = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, d, ignore_errors=True)
        (d / name).write_text("\n".join(lines) + "\n")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = ss.main(["--root", str(d), "--json", str(d / name)])
        return code, json.loads(buf.getvalue())

    def test_certificate_file_is_clean(self):
        code, out = self._scan("cert.pem", pem_lines("CERTIFICATE", der_blob(476)))
        self.assertEqual((0, []), (code, out["findings"]))
        self.assertGreater(out["suppressed"]["by_public_key_line"], 0)

    def test_private_key_file_still_blocks(self):
        code, out = self._scan("key.pem", pem_lines("PRIVATE KEY", der_blob(476)))
        self.assertEqual(1, code)
        self.assertIn("private-key-header", {f["rule"] for f in out["findings"]})

    def test_certificate_then_private_key_in_one_file(self):
        lines = (pem_lines("CERTIFICATE", der_blob(476, seed=1))
                 + pem_lines("PRIVATE KEY", der_blob(476, seed=4)))
        code, out = self._scan("bundle.pem", lines)
        self.assertEqual(1, code)
        n_cert = len(pem_lines("CERTIFICATE", der_blob(476, seed=1)))
        self.assertTrue(all(f["line"] > n_cert for f in out["findings"]), out["findings"])


class PublicPemBodyStaged(unittest.TestCase):
    """`--staged` sees only added lines. A diff that adds body lines to a
    certificate already in the file carries no BEGIN line; the block is found in
    the index copy of the file (choice recorded in 320/790), and a line whose
    block cannot be seen is scanned."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        self._git("init", "-q")
        self._git("config", "user.email", "test@example.com")
        self._git("config", "user.name", "test")

    def _git(self, *args):
        return subprocess.run(["git", "-c", "commit.gpgsign=false", *args],
                              cwd=self.tmp, check=True,
                              capture_output=True, text=True)

    def _staged_scan(self):
        old = os.getcwd()
        os.chdir(self.tmp)
        try:
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                code = ss.main(["--staged", "--root", str(self.tmp), "--json"])
        finally:
            os.chdir(old)
        return code, json.loads(buf.getvalue())

    def _write(self, name, lines):
        (self.tmp / name).write_text("\n".join(lines) + "\n")
        self._git("add", name)

    def test_a_whole_new_certificate_is_clean(self):
        self._write("cert.pem", pem_lines("CERTIFICATE", der_blob(476)))
        code, out = self._staged_scan()
        self.assertEqual((0, []), (code, out["findings"]))
        self.assertGreater(out["suppressed"]["by_public_key_line"], 0)

    def test_a_new_private_key_still_blocks(self):
        self._write("key.pem", pem_lines("PRIVATE KEY", der_blob(476)))
        code, out = self._staged_scan()
        self.assertEqual(1, code)
        self.assertIn("private-key-header", {f["rule"] for f in out["findings"]})

    def test_body_lines_added_to_an_existing_certificate_are_read_in_context(self):
        # Re-key the certificate in place, keeping its length: the commit adds
        # body lines only, no BEGIN and no END in the hunk.
        self._write("cert.pem", pem_lines("CERTIFICATE", der_blob(476, seed=1)))
        self._git("commit", "-q", "-m", "init")
        new = pem_lines("CERTIFICATE", der_blob(476, seed=4))
        self._write("cert.pem", new)
        staged = ss.staged_added_lines  # the hunk really has no BEGIN line
        old = os.getcwd()
        os.chdir(self.tmp)
        try:
            added = [t for _n, t in staged()["cert.pem"]]
        finally:
            os.chdir(old)
        self.assertNotIn(PEM_BEGIN_CERT, added)
        code, out = self._staged_scan()
        self.assertEqual((0, []), (code, out["findings"]))

    def test_body_lines_added_to_a_block_that_is_not_a_certificate_are_scanned(self):
        # The same hunk shape, but the file's block is a private key: the
        # enclosing block IS seen, and it is not a public one.
        self._write("k.pem", pem_lines("OPENSSH PRIVATE KEY", der_blob(476, seed=1)))
        self._git("commit", "-q", "-m", "init")
        self._write("k.pem", pem_lines("OPENSSH PRIVATE KEY", der_blob(476, seed=4)))
        code, out = self._staged_scan()
        self.assertEqual(1, code)
        self.assertTrue(len(out["findings"]) >= 2)

    def test_body_lines_with_no_enclosing_block_are_scanned(self):
        body = pem_lines("CERTIFICATE", der_blob(476))[1:-1]
        self._write("notes.txt", ["just some base64", *body])
        code, out = self._staged_scan()
        self.assertEqual(1, code)
        self.assertEqual(len(body), len(out["findings"]))

    def test_a_block_that_loses_its_end_in_the_commit_is_scanned(self):
        full = pem_lines("CERTIFICATE", der_blob(476, seed=1))
        self._write("cert.pem", full)
        self._git("commit", "-q", "-m", "init")
        self._write("cert.pem", pem_lines("CERTIFICATE", der_blob(476, seed=4))[:-1])
        code, out = self._staged_scan()
        self.assertEqual(1, code, "the staged file is an unterminated block")

    def test_a_blob_that_cannot_be_read_is_a_broken_scan(self):
        # 160/1030 PM4 (a): the docstring's "the caller exits 2 rather than
        # treat that as clean", pinned.
        self._write("cert.pem", pem_lines("CERTIFICATE", der_blob(476)))

        def boom(_p):
            raise subprocess.CalledProcessError(128, "git cat-file")
        real = ss.report.staged_blob
        ss.report.staged_blob = boom
        try:
            old = os.getcwd()
            os.chdir(self.tmp)
            try:
                with contextlib.redirect_stdout(io.StringIO()), \
                        contextlib.redirect_stderr(io.StringIO()):
                    code = ss.main(["--staged", "--root", str(self.tmp)])
            finally:
                os.chdir(old)
        finally:
            ss.report.staged_blob = real
        self.assertEqual(2, code)

    def test_a_non_certificate_file_never_reads_a_blob(self):
        self._write("a.txt", ["nothing here", "version = 1.2.3"])
        calls = []
        real = ss.report.staged_blob
        ss.report.staged_blob = lambda p: calls.append(p) or real(p)
        try:
            code, _out = self._staged_scan()
        finally:
            ss.report.staged_blob = real
        self.assertEqual((0, []), (code, calls))


# ===========================================================================
# 115/380 — an exempt file is still read for REAL private-key material.
#
# A `.secretscanignore` glob skips a file for every rule, on the promise that
# its fixtures are fictional. On 2026-11-06 a worker put four working private
# keys into the exempted `tools/test_secretscan.py`, every check passed, and
# only a human read caught it. The one check an exempt file now keeps is
# ADVISORY: it counts in the advisory line and never moves the exit code.
#
# Every key here is BUILT AT TEST TIME from `synthetic_private_der` (random
# bytes in a private key's ASN.1 outline, no key behind them), so this file
# carries no key-shaped base64 of its own — which the last test proves by
# scanning it.
# ===========================================================================
EXEMPT_RULE = "exempt-private-key"


def b64(raw):
    return base64.b64encode(raw).decode()


def py_fragments(raw, width=64, name="KEY"):
    """A key as a Python test writes it: adjacent quoted strings in parens."""
    s = b64(raw)
    parts = [s[i:i + width] for i in range(0, len(s), width)]
    return ([f"{name} = ("] + [f'    "{p}"' for p in parts[:-1]]
            + [f'    "{parts[-1]}")'])


def encrypted_pkcs8(seed=5):
    rng = random.Random(seed)
    return _der(0x30, _der(0x30, _der(0x06, OID_RSA) + _der(0x05, b""))
                + _der(0x04, rng.randbytes(120)))


class ExemptPrivateKeyBase(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        (self.tmp / ".secretscanignore").write_text(
            "# fixtures exempted on a stated ground, as the repo does\n"
            "fixtures/*.py\n")
        (self.tmp / "fixtures").mkdir()
        (self.tmp / "src").mkdir()

    def put(self, rel, lines):
        (self.tmp / rel).write_text("\n".join(lines) + "\n")

    def run_scan(self, *extra):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = ss.main(["--root", str(self.tmp), "--json", *extra, str(self.tmp)])
        return code, json.loads(buf.getvalue())

    def exempt_hits(self, rel_lines, rel="fixtures/t.py"):
        self.put(rel, rel_lines)
        code, out = self.run_scan()
        return code, [f for f in out["findings"] if f["rule"] == EXEMPT_RULE], out


class ExemptPem(ExemptPrivateKeyBase):
    def test_a_private_pem_block_in_an_exempt_file_is_an_advisory_hit(self):
        for label, kind in (("PRIVATE KEY", "EC_PKCS8"), ("PRIVATE KEY", "RSA_PKCS8"),
                            ("RSA PRIVATE KEY", "RSA_PKCS1"),
                            ("EC PRIVATE KEY", "EC_SEC1"),
                            ("PRIVATE KEY", "ED_PKCS8")):    # under the bare floor
            with self.subTest(label=label, kind=kind):
                lines = ["# fixture", *pem_lines(label, synthetic_private_der(kind))]
                code, hits, out = self.exempt_hits(lines)
                self.assertEqual(0, code, "advisory: the exit code does not move")
                self.assertEqual(1, len(hits))
                self.assertEqual(2, hits[0]["line"], "reported at the BEGIN line")
                self.assertEqual(
                    1, out["counts"]["advisory"], "counted in the advisory tier")
                self.assertEqual(0, out["counts"]["blocking"])

    def test_the_hit_never_prints_the_key(self):
        raw = synthetic_private_der("EC_PKCS8")
        _c, hits, _o = self.exempt_hits(pem_lines("PRIVATE KEY", raw))
        self.assertNotIn(b64(raw)[:24], json.dumps(hits))
        self.assertIn("bytes decoded", hits[0]["excerpt"])

    def test_encrypted_and_openssh_blocks_are_hits(self):
        ssh = b"openssh-key-v1\x00" + random.Random(2).randbytes(200)
        for label, raw in (("ENCRYPTED PRIVATE KEY", encrypted_pkcs8()),
                           ("OPENSSH PRIVATE KEY", ssh)):
            with self.subTest(label=label):
                _c, hits, _o = self.exempt_hits(pem_lines(label, raw))
                self.assertEqual(1, len(hits))

    def test_a_quoted_pem_in_python_is_a_hit_in_both_spellings(self):
        raw = synthetic_private_der("EC_PKCS8")
        s = b64(raw)
        one = ('PEM = "-----BEGIN PRIVATE KEY-----\\n' + s
               + '\\n-----END PRIVATE KEY-----\\n"')
        _c, hits, _o = self.exempt_hits([one])
        self.assertEqual(1, len(hits), "one-line escaped PEM")
        parts = [s[i:i + 64] for i in range(0, len(s), 64)]
        many = (['PEM = ("-----BEGIN PRIVATE KEY-----\\n"']
                + [f'    "{p}\\n"' for p in parts]
                + ['    "-----END PRIVATE KEY-----\\n")'])
        _c, hits, _o = self.exempt_hits(many)
        self.assertEqual(1, len(hits), "fragments between quoted header lines")

    def test_the_one_line_escaped_form_json_writes_is_a_hit(self):
        # XK1 (160/1040): `+` is a base64 character. Stripping it from a
        # one-line body corrupted every real key, so the form `json.dumps`
        # writes (a `\n` every 64 characters: a service-account file, a
        # Kubernetes value, a `.env` line) was missed. Each body here carries
        # a `+`, so the test pins the one-line path, not the bare-run rescue.
        def pem(label, raw):
            s = b64(raw)
            self.assertIn("+", s, "the body must carry the character at issue")
            return (f"-----BEGIN {label}-----\n"
                    + "\n".join(s[i:i + 64] for i in range(0, len(s), 64))
                    + f"\n-----END {label}-----\n")
        for label, raw in (("PRIVATE KEY", synthetic_private_der("RSA_PKCS8")),
                           ("RSA PRIVATE KEY", synthetic_private_der("RSA_PKCS1")),
                           ("EC PRIVATE KEY", synthetic_private_der("EC_SEC1")),
                           ("PRIVATE KEY", synthetic_private_der("ED_PKCS8")),
                           ("ENCRYPTED PRIVATE KEY", encrypted_pkcs8())):
            for shape, line in (
                    ("json.dumps", json.dumps({"private_key": pem(label, raw)})),
                    ("python repr", "KEY = " + repr(pem(label, raw)))):
                with self.subTest(label=label, shape=shape):
                    _c, hits, _o = self.exempt_hits([line])
                    self.assertEqual(1, len(hits))
                    self.assertIn(f"PEM {label} block", hits[0]["excerpt"])

    def test_literals_joined_by_plus_on_one_line_are_still_read(self):
        # Why `+` was in the strip at all: `"..." + "..."` on one line. The
        # operator goes as a unit, quote to quote.
        s = b64(synthetic_private_der("EC_PKCS8"))
        line = ('PEM = "-----BEGIN PRIVATE KEY-----\\n" + "' + s[:60] + '" + "'
                + s[60:] + '\\n-----END PRIVATE KEY-----"')
        _c, hits, _o = self.exempt_hits([line])
        self.assertEqual(1, len(hits))
        self.assertIn("PEM PRIVATE KEY block", hits[0]["excerpt"])

    def test_one_block_is_reported_once_not_as_pem_and_as_bare_run(self):
        # The RSA body is well over the bare-run floor, so (b) sees it too.
        _c, hits, _o = self.exempt_hits(
            pem_lines("RSA PRIVATE KEY", synthetic_private_der("RSA_PKCS1")))
        self.assertEqual(1, len(hits))

    def test_certificates_and_public_keys_are_not_hits(self):
        for label, raw in (("CERTIFICATE", der_blob(476)), ("PUBLIC KEY", der_blob(91, 3)),
                           ("CERTIFICATE", der_blob(2000, 8))):
            with self.subTest(label=label):
                _c, hits, _o = self.exempt_hits(pem_lines(label, raw))
                self.assertEqual([], hits)
        real = REAL_PEM_BODIES["CERT"] + REAL_PEM_BODIES["PUB"]
        _c, hits, _o = self.exempt_hits([f'X = "{REAL_PEM_BODIES["CERT"]}"',
                                         f'Y = "{REAL_PEM_BODIES["PUB"]}"', real[:0]])
        self.assertEqual([], hits, "a real certificate's body as a bare run")

    def test_an_unclosed_block_is_still_found_as_a_bare_run(self):
        body = pem_lines("X", synthetic_private_der("EC_PKCS8"))[1:-1]
        _c, hits, _o = self.exempt_hits(["-----BEGIN PRIVATE KEY-----", *body])
        self.assertEqual([2], [h["line"] for h in hits])
        self.assertIn("base64 run", hits[0]["excerpt"])

    def test_a_private_key_under_a_certificate_label_is_still_a_hit(self):
        # Mislabelled, or glued under the wrong header: judged on the bytes.
        raw = synthetic_private_der("RSA_PKCS8")
        _c, hits, _o = self.exempt_hits(pem_lines("CERTIFICATE", raw))
        self.assertEqual(1, len(hits))

    def test_random_bodies_under_the_encrypted_and_openssh_labels_are_not_hits(self):
        # 160/1040 XK8 (M4, M5): "a placeholder body cannot trip it" for the
        # two labels judged by their own test, not the DER outline.
        for label in ("ENCRYPTED PRIVATE KEY", "OPENSSH PRIVATE KEY"):
            with self.subTest(label=label):
                # one outer SEQUENCE of random bytes: past the first gate, so
                # only the label's own test can keep it out
                body = _der(0x30, random.Random(8).randbytes(300))
                _c, hits, _o = self.exempt_hits(pem_lines(label, body))
                self.assertEqual([], hits)

    def test_the_advisory_block_names_the_rule_and_its_remedy(self):
        # 160/1040 XK8 (M8), and XK14: the total is broken down by rule.
        self.put("fixtures/t.py", pem_lines("PRIVATE KEY", synthetic_private_der("EC_PKCS8")))
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            ss.main(["--root", str(self.tmp), str(self.tmp)])
        out = buf.getvalue()
        self.assertIn(f"{EXEMPT_RULE}: a file exempted by .secretscanignore", out)
        self.assertIn("Build a test", out)
        self.assertIn("key at run time instead of committing one", out)
        self.assertIn(f"secretscan advisory by rule: {EXEMPT_RULE} 1", out)

    def test_fictional_fixtures_are_not_hits(self):
        fake = b64(random.Random(4).randbytes(300))
        cut = b64(synthetic_private_der("EC_PKCS8"))[:90]       # truncated DER
        for name, lines in {
            "header only": ["-----BEGIN PRIVATE KEY-----"],
            "header and end": ["-----BEGIN RSA PRIVATE KEY-----",
                               "-----END RSA PRIVATE KEY-----"],
            "placeholder body": ["-----BEGIN PRIVATE KEY-----", "FAKEFAKEFAKEFAKEFAKE",
                                 "-----END PRIVATE KEY-----"],
            "random body": pem_lines("PRIVATE KEY", random.Random(4).randbytes(300)),
            "truncated der": ["-----BEGIN PRIVATE KEY-----", cut,
                              "-----END PRIVATE KEY-----"],
            "traditional encrypted headers": [      # the body is ciphertext
                "-----BEGIN RSA PRIVATE KEY-----", "Proc-Type: 4,ENCRYPTED",
                "DEK-Info: AES-128-CBC,0123456789ABCDEF0123456789ABCDEF", "",
                *pem_lines("X", random.Random(6).randbytes(600))[1:-1],
                "-----END RSA PRIVATE KEY-----"],
            "random base64 in a string": [f'FAKE = "{fake}"'],
        }.items():
            with self.subTest(name):
                _c, hits, out = self.exempt_hits(lines)
                self.assertEqual([], hits)
                self.assertEqual(0, out["counts"]["advisory"])


class ExemptBareRun(ExemptPrivateKeyBase):
    KINDS = ("RSA_PKCS1", "RSA_PKCS8", "EC_PKCS8", "EC_SEC1")

    def test_a_bare_run_of_each_form_is_an_advisory_hit(self):
        for kind in self.KINDS:
            with self.subTest(kind=kind):
                raw = synthetic_private_der(kind)
                self.assertGreaterEqual(len(raw), ss.EXEMPT_RUN_MIN_DECODED)
                code, hits, out = self.exempt_hits([f'KEY = "{b64(raw)}"'])
                self.assertEqual(0, code)
                self.assertEqual(1, len(hits))
                self.assertEqual(1, out["counts"]["advisory"])

    def test_the_form_is_named_without_the_key(self):
        for kind, name in (("EC_SEC1", "SEC1"), ("EC_PKCS8", "PKCS#8"),
                           ("RSA_PKCS1", "PKCS#1")):
            _c, hits, _o = self.exempt_hits([f'K = "{b64(synthetic_private_der(kind))}"'])
            self.assertIn(name, hits[0]["excerpt"])

    def test_adjacent_quoted_fragments_are_joined(self):
        for kind in self.KINDS:
            with self.subTest(kind=kind):
                lines = ["import x", *py_fragments(synthetic_private_der(kind))]
                code, hits, _o = self.exempt_hits(lines)
                self.assertEqual(0, code)
                self.assertEqual([3], [h["line"] for h in hits],
                                 "reported where the literal starts")

    def test_a_comma_ends_the_literal_so_neighbours_do_not_glue(self):
        # A list of separate strings: a hash, then a wrapped key. Gluing the
        # hash on the front would hide the key.
        raw = synthetic_private_der("EC_PKCS8")
        s = b64(raw)
        h = s[:60]
        lines = ["VALS = [", f'    "{h}",', f'    "{s[:100]}"', f'    "{s[100:]}",', "]"]
        _c, hits, _o = self.exempt_hits(lines)
        self.assertEqual([3], [x["line"] for x in hits])

    def test_fragments_split_by_commas_are_not_one_key(self):
        s = b64(synthetic_private_der("RSA_PKCS1"))
        parts = [s[i:i + 64] for i in range(0, len(s), 64)]
        lines = ["VALS = ["] + [f'    "{p}",' for p in parts] + ["]"]
        _c, hits, _o = self.exempt_hits(lines)
        self.assertEqual([], hits, "separate literals are separate values")

    def test_a_run_under_the_floor_is_not_judged(self):
        raw = synthetic_private_der("ED_PKCS8")
        self.assertLess(len(raw), ss.EXEMPT_RUN_MIN_DECODED)
        _c, hits, _o = self.exempt_hits([f'K = "{b64(raw)}"'])
        self.assertEqual([], hits, "the PEM form of a short key is the (a) case")

    def test_outlines_that_are_not_private_keys_are_not_hits(self):
        rng = random.Random(9)
        spki = _der(0x30, _der(0x30, _der(0x06, OID_EC) + _der(0x06, OID_P256))
                    + _der(0x03, b"\x00" + rng.randbytes(120)))
        digest = encrypted_pkcs8()      # SEQUENCE{SEQUENCE, OCTET STRING}, bare
        seq_only = _der(0x30, _der(0x02, b"\x00") + _der(0x04, rng.randbytes(60)))
        ver2 = _der(0x30, _der(0x02, b"\x02") + _der(0x04, rng.randbytes(120)))
        ints = _der(0x30, b"".join(_der_int(rng, 40) for _ in range(4)))
        for name, raw in {"public key": spki, "digestinfo-shaped": digest,
                          "short version-0 record": seq_only, "version 2": ver2,
                          "positive integers only": ints,
                          "random": rng.randbytes(300)}.items():
            with self.subTest(name):
                _c, hits, _o = self.exempt_hits([f'K = "{b64(raw)}"'])
                self.assertEqual([], hits)

    def test_a_bare_openssh_body_is_a_hit_in_each_shape(self):
        # 160/1040 XK3: `ssh-keygen`'s default output has no DER outline.
        raw = b"openssh-key-v1\x00" + random.Random(3).randbytes(300)
        s = b64(raw)
        shapes = {
            "one string": [f'K = "{s}"'],
            "fragments": py_fragments(raw),
            "dict value": [f'    "key": "{s}",'],
            "raw 76 columns": [s[i:i + 76] for i in range(0, len(s), 76)],
        }
        for name, lines in shapes.items():
            with self.subTest(name):
                _c, hits, _o = self.exempt_hits(lines)
                self.assertEqual(1, len(hits), hits)
                self.assertIn("OPENSSH", hits[0]["excerpt"])

    def test_a_pkcs8_outline_without_an_oid_is_not_a_hit(self):
        # 160/1040 XK8 (M12): the AlgorithmIdentifier must open with an OID.
        rng = random.Random(11)
        algo = _der(0x30, _der(0x02, b"\x05") + _der(0x05, b""))
        raw = _der(0x30, _der(0x02, b"\x00") + algo + _der(0x04, rng.randbytes(200)))
        _c, hits, _o = self.exempt_hits([f'K = "{b64(raw)}"'])
        self.assertEqual([], hits)

    def test_a_run_that_does_not_start_at_the_der_is_not_a_hit(self):
        # Judged from its first character: the stated gap.
        _c, hits, _o = self.exempt_hits(
            [f'K = "{b64(b"x" * 3)}{b64(synthetic_private_der("EC_PKCS8"))}"'])
        self.assertEqual([], hits)

    def test_escape_letters_do_not_misalign_a_run(self):
        s = b64(synthetic_private_der("EC_SEC1"))
        _c, hits, _o = self.exempt_hits([f"K = 'x\\n{s}\\ny'"])
        self.assertEqual(1, len(hits))


class ExemptBoundary(ExemptPrivateKeyBase):
    """Everything else about an exempt file stays exactly as it was."""

    def test_every_other_rule_is_still_skipped_for_the_file(self):
        self.put("fixtures/t.py", ["aws = AKIAIOSFODNN7EXAMPLE",       # secretscan:allow: fixture
                                   "password = Gk8xQvie2mNfR7pLzW3dTaHb",   # secretscan:allow: fixture
                                   "-----BEGIN PRIVATE KEY-----",
                                   "commit 9f3a1c2b4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f90"])
        code, out = self.run_scan()
        self.assertEqual((0, []), (code, out["findings"]))
        self.assertEqual(1, out["suppressed"]["files_by_ignore_glob"])

    def test_the_same_key_in_a_file_that_is_not_exempt_is_unchanged(self):
        lines = pem_lines("PRIVATE KEY", synthetic_private_der("EC_PKCS8"))
        self.put("src/t.py", lines)
        code, out = self.run_scan()
        rules = {f["rule"] for f in out["findings"]}
        self.assertEqual(1, code, "blocked by the rules that always applied")
        self.assertIn("private-key-header", rules)
        self.assertNotIn(EXEMPT_RULE, rules, "the new rule is for exempt files only")

    def test_exit_code_stays_zero_with_only_these_hits_and_the_count_line_has_them(self):
        self.put("fixtures/t.py", pem_lines("PRIVATE KEY", synthetic_private_der("EC_PKCS8")))
        self.put("fixtures/u.py", py_fragments(synthetic_private_der("RSA_PKCS1")))
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = ss.main(["--root", str(self.tmp), str(self.tmp)])
        out = buf.getvalue()
        self.assertEqual(0, code)
        self.assertIn(f"{ss.ADVISORY_COUNT_PREFIX} 2 finding(s)", out)
        self.assertIn("🟡 ADVISORY FINDINGS", out)
        self.assertIn(EXEMPT_RULE, out)
        self.assertNotIn("commit blocked", out)

    def test_summary_line_field_set_is_unchanged(self):
        self.put("fixtures/t.py", pem_lines("PRIVATE KEY", synthetic_private_der("EC_PKCS8")))
        tally = ss.Tally()
        ss.scan_paths([self.tmp], self.tmp, frozenset(), tally)
        self.assertEqual(1, tally.files_by_glob)
        self.assertEqual(ss.Tally(files_by_glob=1).summary(), tally.summary())

    def test_disabling_the_rule_stops_it_and_the_read(self):
        self.put("fixtures/t.py", pem_lines("PRIVATE KEY", synthetic_private_der("EC_PKCS8")))
        real = ss._iter_numbered_lines
        read = []
        ss._iter_numbered_lines = lambda p: read.append(Path(p).name) or real(p)
        try:
            code, out = self.run_scan("--disable", EXEMPT_RULE)
        finally:
            ss._iter_numbered_lines = real
        self.assertEqual((0, []), (code, out["findings"]))
        self.assertNotIn("t.py", read, "a disabled rule must not read the exempt file")
        self.assertIn(EXEMPT_RULE, out["suppressed"]["disabled_rules"])

    def test_the_rule_is_a_known_name(self):
        self.assertIn(EXEMPT_RULE, ss.ALL_RULES)
        self.assertEqual(EXEMPT_RULE, ss.EXEMPT_PRIVATE_KEY_RULE)

    def test_a_huge_line_is_bounded_and_reports_one_hit(self):
        # 6 MB on one line spans two read windows; the key sits in the first
        # and the overlap must not report it twice.
        s = b64(synthetic_private_der("EC_PKCS8"))
        self.put("fixtures/t.py", [f'K = "{s}{"A" * (6 * 1024 * 1024)}"'])
        _c, out = self.run_scan()
        self.assertEqual([EXEMPT_RULE], [f["rule"] for f in out["findings"]])

    def test_hostile_lines_cost_linear_time(self):
        # XK2 (160/1040): a lazy BEGIN...END regex retried from every BEGIN
        # (quadratic in markers: 2 000 took ~1 s, so 8 000 took ~16 s), and a
        # trailer of two `\s*` either side of an optional group was quadratic
        # to reject on a padded line (~0.5-0.9 s a line at the 4 096 bound).
        # Each shape below cost tens of seconds before the fix and
        # milliseconds after; the budget is wide so a loaded machine passes.
        import time
        shapes = {
            "BEGIN markers, no END": ["-----BEGIN PRIVATE KEY-----" * 8000],
            "quote and padding": ['"A' + " " * 4000 + "!"] * 20,
            "fragment and padding": ["ABCDEFGHIJKLMNOP" + " " * 4000 + "!"] * 20,
            # past `EXEMPT_LINE_MAX`, which keeps an arbitrary length away from
            # the whitespace-tolerant patterns (160/1040 XK8, M7)
            "fragment and long padding": ["ABCDEFGHIJKLMNOP" + " " * 400_000 + "!"] * 3,
            "run and long padding": ["K = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdef" + " " * 400_000 + "!"] * 3,
        }
        for name, lines in shapes.items():
            with self.subTest(name):
                t0 = time.monotonic()
                found = list(ss.exempt_key_hits(enumerate(lines, 1)))
                self.assertEqual([], found)
                self.assertLess(time.monotonic() - t0, 3.0)

    def test_the_findings_cap_applies(self):
        key = b64(synthetic_private_der("EC_SEC1"))
        self.put("fixtures/t.py", [f'K{i} = "{key}"' for i in range(5)])
        old = ss.MAX_MATERIALIZED_FINDINGS
        ss.MAX_MATERIALIZED_FINDINGS = 2
        try:
            code, out = self.run_scan()
        finally:
            ss.MAX_MATERIALIZED_FINDINGS = old
        self.assertEqual(0, code)
        self.assertEqual(5, out["counts"]["advisory"], "capped hits are still counted")

    def test_the_exempt_test_files_of_this_repo_hold_no_real_key(self):
        # The expected result of the rule on the tree it was built for: zero.
        here = pathlib.Path(__file__).resolve().parent
        for name in ("test_secretscan.py", "test_leakscan.py", "test_signscan.py"):
            with self.subTest(name):
                found = ss._scan_exempt_file(here / name, name, frozenset(), None)
                self.assertEqual([], [(f.path, f.line) for f in found])


class ExemptStaged(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        self._git("init", "-q")
        (self.tmp / ".secretscanignore").write_text(
            "# fixtures exempted on a stated ground\nfixtures/*.py\n")
        (self.tmp / "fixtures").mkdir()
        old = os.getcwd()
        os.chdir(self.tmp)
        self.addCleanup(os.chdir, old)

    def _git(self, *args):
        return subprocess.run(["git", "-C", str(self.tmp), "-c", "commit.gpgsign=false", *args], check=True,
                              capture_output=True, text=True)

    def _staged(self, rel, lines):
        (self.tmp / rel).write_text("\n".join(lines) + "\n")
        self._git("add", "--", rel)
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = ss.main(["--staged", "--root", str(self.tmp), "--json"])
        return code, json.loads(buf.getvalue())

    def test_a_staged_key_in_an_exempt_file_is_an_advisory_hit(self):
        for lines in (["x = 1", *pem_lines("PRIVATE KEY", synthetic_private_der("EC_PKCS8"))],
                      ["x = 1", *py_fragments(synthetic_private_der("RSA_PKCS8"))]):
            with self.subTest(first=lines[1][:12]):
                code, out = self._staged("fixtures/t.py", lines)
                self.assertEqual(0, code)
                self.assertEqual({EXEMPT_RULE}, {f["rule"] for f in out["findings"]})
                self.assertEqual(2 if lines[1].startswith("-----") else 3,
                                 out["findings"][0]["line"])
                self._git("reset", "-q")

    def test_a_staged_exempt_file_without_a_key_is_clean_and_reads_no_blob(self):
        calls = []
        real = ss.report.staged_blob
        ss.report.staged_blob = lambda p: calls.append(p) or real(p)
        try:
            code, out = self._staged("fixtures/t.py", [
                "-----BEGIN PRIVATE KEY-----", "x = 1", "AKIAIOSFODNN7EXAMPLE"])  # secretscan:allow: fixture
        finally:
            ss.report.staged_blob = real
        self.assertEqual((0, [], []), (code, out["findings"], calls))


class TestPrunedDirectoryCount(unittest.TestCase):
    """320/900: outside a git work tree the walk prunes skip-named
    directories; the files it steps over are counted on the tally, in
    `--json`, and as a coverage warning, never as a change of exit code."""

    KEY = ("-----BEGIN " + "OPENSSH PRIVATE KEY-----\n"
           "b3BlbnNzaC1rZXktdjEAAAAABG5vbmUAAAAEbm9uZQAAAAAAAAABAAAAMwAAAAtzc2gtZW\n"
           "-----END " + "OPENSSH PRIVATE KEY-----\n")

    def _tree(self, *subdirs):
        d = Path(tempfile.mkdtemp()).resolve()
        self.addCleanup(shutil.rmtree, d, True)
        for sub in subdirs:
            (d / sub).mkdir()
            (d / sub / "notes.txt").write_text(self.KEY)
        return d

    def _main(self, *argv):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(io.StringIO()):
            rc = ss.main(list(argv))
        return rc, buf.getvalue()

    def test_a_pruned_file_is_counted_and_warned(self):
        d = self._tree(".vscode", "ctl")
        rc, out = self._main("--root", str(d), str(d))
        self.assertEqual(rc, 1, out)
        self.assertIn(" · 1 file(s) under a pruned directory", out)
        self.assertIn("1 file(s) under a pruned directory were not read", out)
        rc, out = self._main("--root", str(d), "--json", str(d))
        self.assertEqual(json.loads(out)["suppressed"]["files_under_pruned_directory"], 1)

    def test_the_warning_never_changes_the_exit_code(self):
        d = self._tree(".vscode")
        rc, out = self._main("--root", str(d), str(d))
        self.assertEqual(rc, 0, out)
        self.assertIn("1 file(s) under a pruned directory were not read", out)

    def test_a_tree_with_nothing_pruned_prints_the_zero(self):
        d = self._tree("ctl")
        rc, out = self._main("--root", str(d), str(d))
        self.assertIn(" · 0 file(s) under a pruned directory", out)
        self.assertNotIn("were not read", out)

    def _git_tree(self, *subdirs):
        """`_tree`, as an initialised git repo with nothing added: every file
        is untracked and not ignored (115/560)."""
        d = self._tree(*subdirs)
        subprocess.run(["git", "init", "-q"], cwd=d, check=True, capture_output=True)
        return d

    def test_git_mode_counts_an_untracked_file_under_a_skip_name(self):
        """115/560: git mode used to print "not counted (git walk)" and drop
        the file unread; it now counts it, warns, and still does not read it."""
        d = self._git_tree(".vscode", "ctl")
        rc, out = self._main("--root", str(d), str(d))
        self.assertEqual(rc, 1, out)
        self.assertIn(" · 1 file(s) under a pruned directory", out)
        self.assertIn("1 file(s) under a pruned directory were not read", out)
        self.assertNotIn("not counted", out)
        self.assertNotIn(".vscode/notes.txt:", out)   # still not read
        self.assertIn("ctl/notes.txt:", out)
        rc, out = self._main("--root", str(d), "--json", str(d))
        self.assertEqual(json.loads(out)["suppressed"]["files_under_pruned_directory"], 1)

    def test_git_mode_a_tracked_file_under_a_skip_name_is_read_not_counted(self):
        d = self._git_tree(".vscode")
        subprocess.run(["git", "add", ".vscode/notes.txt"], cwd=d, check=True,
                       capture_output=True)
        rc, out = self._main("--root", str(d), str(d))
        self.assertEqual(rc, 1, out)
        self.assertIn(".vscode/notes.txt:", out)
        self.assertIn(" · 0 file(s) under a pruned directory", out)
        self.assertNotIn("were not read", out)

    def test_git_mode_the_warning_never_changes_the_exit_code(self):
        d = self._git_tree(".vscode")
        rc, out = self._main("--root", str(d), str(d))
        self.assertEqual(rc, 0, out)
        self.assertIn("1 file(s) under a pruned directory were not read", out)


# ===========================================================================
# 320/140 - the suppression unit that names a VALUE (`.secretscanvalues`).
# Every token is built at run time from a digest of a fixed word, so this file
# holds none of them.
# ===========================================================================
def _hexes(word, n):
    return hashlib.sha256(word.encode()).hexdigest()[:n]


def _sha(value):
    return hashlib.sha256(value.encode()).hexdigest()


# The shape the second incident reported: a resource's own name, not a secret.
DISK = "VM07_OsDisk_1_" + _hexes("synthetic disk", 32)
DISK2 = "VM08_OsDisk_1_" + _hexes("another disk", 32)
DIGESTISH = _hexes("a checksum", 40)          # single-case: the advisory rule


class VouchedValueBase(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp()).resolve()
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def write(self, rel, text):
        p = self.tmp / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")

    def echo(self, value=DISK, rel="data/summary.json", key="name"):
        self.write(rel, json.dumps({"n": 1, key: value}, indent=2) + "\n")

    def allow(self, *lines):
        self.write(".secretscanvalues", "\n".join(lines) + "\n")

    def run_main(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = ss.main(["--root", str(self.tmp), *argv])
        return rc, out.getvalue(), err.getvalue()

    def run_json(self, *argv):
        rc, out, _err = self.run_main("--json", *argv)
        return rc, json.loads(out)

    def live(self, doc, path="data/summary.json"):
        """The rules still firing in `path` (the allow file's own digests draw
        an advisory each, which is not what these tests ask about)."""
        return [f["rule"] for f in doc["findings"] if f["path"] == path]


class VouchedValue(VouchedValueBase):
    """A value is excused only in the path its entry names, and is counted."""

    def test_the_incident_blocks_without_the_file(self):
        self.echo()
        rc, doc = self.run_json()
        self.assertEqual((1, ["high-entropy"]), (rc, self.live(doc)))
        self.assertEqual(0, doc["suppressed"]["by_vouched_value"])
        self.assertEqual({"entries": [], "refused": [], "unmatched_lines": []},
                         doc["vouched_values"])

    def test_an_entry_excuses_its_value_and_every_surface_counts_it(self):
        self.echo()
        self.allow(f"{_sha(DISK)}  data/*.json  # a disk's own name, not a credential")
        rc, doc = self.run_json()
        self.assertEqual((0, []), (rc, self.live(doc)))
        self.assertEqual(("accepted", 1), (doc["verdict"], doc["accepted"]))
        self.assertEqual(1, doc["suppressed"]["by_vouched_value"])
        self.assertEqual([{"line": 1, "path": "data/*.json", "matched": 1,
                           "first_at": {"path": "data/summary.json", "line": 3}}],
                         doc["vouched_values"]["entries"])
        rc, out, _ = self.run_main()
        self.assertEqual(0, rc)
        self.assertIn("all accepted", out.splitlines()[0])
        self.assertIn("1 by vouched value", out.splitlines()[0])
        self.assertIn(" · 1 by vouched value", out)
        self.assertIn(".secretscanvalues:1 excused 1, first at data/summary.json:3", out)
        self.assertNotIn(DISK, out)

    def test_zero_is_printed_and_a_repo_without_the_file_gets_no_block(self):
        self.write("a.md", "plain words\n")
        rc, out, _ = self.run_main()
        self.assertEqual(0, rc)
        self.assertIn("✓ secretscan clean", out)
        self.assertIn(" · 0 by vouched value", out)
        self.assertNotIn("vouched values:", out)

    def test_one_other_value_in_the_same_file_still_blocks(self):
        self.write("data/summary.json", json.dumps([DISK, DISK2], indent=1))
        self.allow(f"{_sha(DISK)}  data/summary.json  # a disk's own name")
        rc, doc = self.run_json()
        self.assertEqual((1, ["high-entropy"]), (rc, self.live(doc)))
        self.assertEqual(("blocked", 1), (doc["verdict"], doc["accepted"]))

    def test_the_same_value_in_another_path_still_blocks(self):
        self.echo()
        self.echo(rel="src/config.json")
        self.allow(f"{_sha(DISK)}  data/  # a disk's own name")
        rc, doc = self.run_json()
        self.assertEqual((1, [], ["high-entropy"]),
                         (rc, self.live(doc), self.live(doc, "src/config.json")))

    def test_a_longer_token_holding_the_value_is_a_different_value(self):
        self.echo(DISK + "x")
        self.allow(f"{_sha(DISK)}  data/  # a disk's own name")
        rc, _doc = self.run_json()
        self.assertEqual(1, rc)

    def test_a_line_marker_takes_the_finding_first(self):
        self.write("reg.yaml", f"name: {DISK}  # secretscan:allow: a disk's name\n")
        self.allow(f"{_sha(DISK)}  reg.yaml  # a disk's own name")
        rc, doc = self.run_json()
        self.assertEqual(0, rc)
        self.assertEqual((1, 0), (doc["suppressed"]["by_allow_marker"],
                                  doc["suppressed"]["by_vouched_value"]))

    def test_a_commit_message_is_never_vouched_for(self):
        # `namescan` reads a message body through `scan_lines` with no values.
        self.assertEqual(1, len(ss.scan_lines("body", [(1, DISK)])))


class VouchedValueRules(VouchedValueBase):
    """Only the two context-free entropy rules may be excused by value. Every
    other rule, named here one by one, still fires on a vouched value."""

    SAMPLES = {
        "private-key-header": "-----BEGIN OPENSSH " + "PRIVATE KEY-----",
        "pgp-private-key": "-----BEGIN PGP " + "PRIVATE KEY BLOCK-----",
        "aws-access-key-id": "AKIA" + "J7Q2XR4TP9WNB5KD",
        "github-token": "ghp_" + _hexes("gh", 40),
        "slack-token": "xoxb-" + _hexes("slack", 40),
        "slack-webhook": "https://hooks.slack.com/services/" + _hexes("hook", 40),
        "google-api-key": "AIza" + _hexes("goog", 35),
        "gcp-oauth-secret": "GOCSPX-" + _hexes("gcp", 30),
        "stripe-key": "sk_live_" + _hexes("stripe", 30),
        "anthropic-key": "sk-ant-" + _hexes("anth", 40),
        "openai-key": "sk-proj-" + _hexes("oai", 40),
        "npm-token": "npm_" + _hexes("npm", 36),
        "twilio-key": "SK" + _hexes("twilio", 32),
        "sendgrid-key": "SG." + _hexes("sg1", 22) + "." + _hexes("sg2", 43),
        "jwt": "eyJ" + _hexes("j1", 36) + ".eyJ" + _hexes("j2", 36) + "." + _hexes("j3", 43),
        "basic-auth-url": "https://user:" + _hexes("basic", 40) + "@example.org/",
    }

    def test_the_excusable_set_is_exactly_the_two_entropy_rules(self):
        # A rule added to the scanner is outside this set until someone puts it
        # in on purpose, and this is the line that then has to change.
        self.assertEqual({"high-entropy", "low-variety-entropy"}, set(ss.VALUE_RULES))
        self.assertLessEqual(ss.VALUE_RULES, ss.ALL_RULES)
        self.assertFalse(ss.VALUE_RULES & {p.name for p in ss.NAMED})

    def test_no_named_format_is_excused_by_value(self):
        # Vouch for the whole sample AND for every token in it, everywhere.
        self.assertEqual({p.name for p in ss.NAMED}, set(self.SAMPLES))
        for rule, text in self.SAMPLES.items():
            with self.subTest(rule):
                tokens = {text, *(m.group(0) for m in re.finditer(r"[A-Za-z0-9+_=-]+", text))}
                self.echo(text)
                self.allow("# fixtures", *(f"{_sha(t)}  data/*" for t in sorted(tokens)))
                rc, doc = self.run_json()
                self.assertEqual(1, rc)
                self.assertIn(rule, self.live(doc))
                self.assertEqual(0, doc["suppressed"]["by_vouched_value"])

    def test_turning_a_named_rule_off_does_not_make_its_key_excusable(self):
        # With the named rule off only the entropy finding is left. The token is
        # still that provider's key.
        for rule in ("github-token", "anthropic-key", "openai-key", "npm-token"):
            with self.subTest(rule):
                # Capitals, so the token is in the mixed-class (blocking) net.
                text = self.SAMPLES[rule][:-8] + "QWRTYUPZ"
                self.echo(text)
                off = "anthropic-key,openai-key" if text.startswith("sk-") else rule
                self.allow(f"{_sha(text)}  data/*  # a fixture")
                rc, doc = self.run_json("--disable", off)
                self.assertEqual((1, ["high-entropy"]), (rc, self.live(doc)))

    def test_an_assigned_secret_is_not_excused_by_value(self):
        self.echo(DISK, key="x")
        self.write("data/c.yaml", f"password: {DISK}\n")
        self.allow(f"{_sha(DISK)}  data/*  # a fixture")
        rc, doc = self.run_json()
        self.assertEqual((1, ["assigned-secret"]), (rc, self.live(doc, "data/c.yaml")))

    def test_a_private_key_still_blocks_with_every_body_token_vouched(self):
        lines = pem_lines("PRIVATE KEY", synthetic_private_der("RSA_PKCS8"))
        self.write("data/k.pem", "\n".join(lines) + "\n")
        tokens = {m.group(0) for ln in lines for m in ss.HIGH_ENTROPY_RX.finditer(ln)}
        self.assertTrue(tokens)
        self.allow("# fixtures", *(f"{_sha(t)}  data/*" for t in sorted(tokens)))
        rc, doc = self.run_json()
        self.assertEqual(1, rc)
        self.assertIn("private-key-header", self.live(doc, "data/k.pem"))

    def test_an_exempt_files_private_key_advisory_is_not_excused(self):
        lines = pem_lines("PRIVATE KEY", synthetic_private_der("RSA_PKCS8"))
        self.write("data/k.pem", "\n".join(lines) + "\n")
        self.write(".secretscanignore", "data/k.pem  # a fixture\n")
        self.allow("# fixtures", *(f"{_sha(ln)}  data/*" for ln in lines))
        rc, doc = self.run_json()
        self.assertEqual((0, [ss.EXEMPT_PRIVATE_KEY_RULE]),
                         (rc, self.live(doc, "data/k.pem")))

    def test_the_advisory_entropy_rule_is_excusable_too(self):
        self.echo(DIGESTISH)
        rc, doc = self.run_json()
        self.assertEqual((0, ["low-variety-entropy"]), (rc, self.live(doc)))
        self.allow(f"{_sha(DIGESTISH)}  data/*  # the source file's checksum")
        rc, doc = self.run_json()
        self.assertEqual((0, [], 1), (rc, self.live(doc),
                                      doc["suppressed"]["by_vouched_value"]))


class VouchedValueRefusals(VouchedValueBase):
    """A line that is not a whole entry excuses nothing, is named, and is never
    echoed: the likeliest bad line is the value itself."""

    BAD = {
        "short digest": (_sha(DISK)[:63] + "  data/*  # why", "63 characters"),
        "prefix of 16": (_sha(DISK)[:16] + "  data/*  # why", "16 characters"),
        "too long": (_sha(DISK) + "0  data/*  # why", "does not start with a whole"),
        "labelled": ("sha256:" + _sha(DISK) + "  data/*  # why", "does not start with"),
        "the value itself": (DISK + "  data/*  # why", "does not start with"),
        "no path": (_sha(DISK) + "  # why", "names no path"),
        "wildcards for a path": (_sha(DISK) + "  **/*  # why", "wildcards alone"),
        "no reason": (_sha(DISK) + "  data/*", "states no reason"),
        "an empty reason": (_sha(DISK) + "  data/*  #", "states no reason"),
        "punctuation for a reason": (_sha(DISK) + "  data/*  # --", "states no reason"),
        "a date for a reason": (_sha(DISK) + "  data/*  # review-by: 2999-01-01",
                                "states no reason"),
    }

    def test_each_bad_line_excuses_nothing_and_is_named(self):
        self.echo()
        for name, (line, why) in self.BAD.items():
            with self.subTest(name):
                self.allow("", line)
                rc, doc = self.run_json()
                self.assertEqual((1, ["high-entropy"]), (rc, self.live(doc)))
                self.assertEqual([2], [r["line"] for r in doc["vouched_values"]["refused"]])
                rc, out, err = self.run_main()
                self.assertEqual(1, rc)
                self.assertIn("🟡 .secretscanvalues:2 REFUSED, it excuses nothing:", out)
                self.assertIn(why, out)
                self.assertNotIn(DISK, out + err)

    def test_a_refused_line_shows_on_a_run_that_is_otherwise_clean(self):
        self.write("a.md", "plain\n")
        self.allow("", _sha(DISK) + "  data/*")
        rc, out, _ = self.run_main()
        self.assertEqual(0, rc)
        self.assertIn("REFUSED", out)

    def test_the_value_pasted_into_the_file_is_itself_caught(self):
        self.allow(DISK + "  data/*  # why")
        rc, doc = self.run_json()
        self.assertEqual((1, ["high-entropy"]), (rc, self.live(doc, ".secretscanvalues")))

    def test_a_comment_stanza_is_a_reason_for_the_lines_under_it(self):
        self.write("data/summary.json", json.dumps([DISK, DISK2], indent=1))
        self.allow("# disk names, from the resource export. review-by: 2999-01-31",
                   f"{_sha(DISK)}  data/*", f"{_sha(DISK2).upper()}  data/*")
        rc, doc = self.run_json()
        self.assertEqual((0, 2), (rc, doc["accepted"]))

    def test_a_dated_entry_beneath_a_stanza_keeps_the_stanzas_reason(self):
        self.echo()
        self.allow("# disk names", f"{_sha(DISK)}  data/*  # review-by: 2999-01-31")
        self.assertEqual(0, self.run_json()[0])

    def test_many_bad_lines_are_capped_and_the_rest_counted(self):
        self.allow("", *(["ab  data/*"] * (ss.VALUE_LINES_CAP + 5)))
        out = self.run_main()[1]
        self.assertEqual(ss.VALUE_LINES_CAP, out.count("REFUSED"))
        self.assertIn("…and 5 more", out)


class VouchedValueReview(VouchedValueBase):
    """`review-by` as in an ignore file (warn-only), and an entry that has
    stopped matching anything."""

    def test_a_lapsed_date_warns_and_still_excuses(self):
        self.echo()
        self.allow(f"{_sha(DISK)}  data/*  # a disk's name, review-by: 2020-01-01")
        rc, out, _ = self.run_main()
        self.assertEqual(0, rc)
        self.assertIn("1 deferment(s) with review-by · 1 lapsed · 0 malformed", out)
        self.assertIn("🟡 .secretscanvalues:1 'data/*' review-by 2020-01-01 LAPSED", out)
        doc = self.run_json()[1]
        self.assertEqual([(".secretscanvalues", "data/*", True)],
                         [(d["file"], d["glob"], d["lapsed"]) for d in doc["deferments"]])

    def test_a_lapsed_date_on_a_refused_line_never_prints_the_line(self):
        self.allow("", f"{DISK}  data/*  # why, review-by: 2020-01-01")
        out = self.run_main()[1]
        self.assertIn(".secretscanvalues:2 '(refused entry)' review-by 2020-01-01", out)
        self.assertNotIn(DISK, out)

    def test_an_entry_that_excused_nothing_is_reported_and_not_red(self):
        self.write("a.md", "plain\n")
        self.allow(f"{_sha(DISK)}  data/*  # a disk's name")
        for argv in ((), (".",), (str(self.tmp),)):
            with self.subTest(argv):
                rc, out, _ = self.run_main(*argv)
                self.assertEqual(0, rc)
                self.assertIn("🟡 .secretscanvalues:1 'data/*' excused nothing in the "
                              "whole tree", out)
                self.assertEqual([1], self.run_json(*argv)[1]["vouched_values"]
                                 ["unmatched_lines"])

    def test_a_partial_run_does_not_judge(self):
        self.write("a.md", "plain\n")
        self.allow(f"{_sha(DISK)}  data/*  # a disk's name")
        for argv in (("a.md",), ("--disable", "high-entropy")):
            with self.subTest(argv):
                rc, out, _ = self.run_main(*argv)
                self.assertEqual(0, rc)
                self.assertNotIn("in the whole tree", out)
                self.assertIn("excused nothing: not judged on a partial run", out)
                self.assertIsNone(self.run_json(*argv)[1]["vouched_values"]
                                  ["unmatched_lines"])


class VouchedValueEntries(VouchedValueBase):
    """`--value-entries`: the digest, with no value typed or printed."""

    def test_a_blocked_run_says_how_and_the_command_prints_the_line(self):
        self.echo()
        rc, out, _ = self.run_main()
        self.assertEqual(1, rc)
        self.assertIn("--value-entries", out)
        rc, out, err = self.run_main("--value-entries", "data/summary.json")
        self.assertEqual((0, f"{_sha(DISK)}  data/summary.json\n"), (rc, out))
        self.assertIn("data/summary.json:3", err)
        self.assertNotIn(DISK, out + err)

    def test_the_line_as_printed_is_refused_until_a_reason_is_written(self):
        self.echo()
        line = self.run_main("--value-entries")[1].strip()
        self.allow("", line)
        rc, doc = self.run_json()
        self.assertEqual((1, 1), (rc, len(doc["vouched_values"]["refused"])))
        self.allow("", line + "  # a disk's own name")
        self.assertEqual(0, self.run_json()[0])

    def test_glob_characters_in_a_path_are_escaped(self):
        self.echo(rel="data/a[1].json")
        line = self.run_main("--value-entries")[1].strip()
        self.allow(line + "  # a disk's own name")
        self.assertEqual(0, self.run_json()[0])

    def test_a_credential_is_never_offered(self):
        self.echo(VouchedValueRules.SAMPLES["github-token"])
        self.write("data/c.yaml", f"password: {DISK}\n")
        rc, out, _ = self.run_main("--value-entries")
        self.assertEqual(0, rc)
        self.assertIn("no live finding", out)

    def test_it_has_no_json_form_and_a_blocked_named_run_does_not_suggest_it(self):
        self.assertEqual(2, self.run_main("--value-entries", "--json")[0])
        self.echo(VouchedValueRules.SAMPLES["github-token"])
        rc, out, _ = self.run_main()
        self.assertEqual(1, rc)
        self.assertNotIn("--value-entries", out)


class VouchedValueStaged(VouchedValueBase):
    """The staged plane reads the same file the same way. Like
    `.secretscanignore`, it is read from the working tree, not the index."""

    def setUp(self):
        super().setUp()
        self._git("init", "-q")
        old = os.getcwd()
        self.addCleanup(os.chdir, old)
        os.chdir(self.tmp)

    def _git(self, *args):
        subprocess.run(["git", "-C", str(self.tmp), *args], check=True,
                       capture_output=True)

    def test_staged_blocks_then_is_excused_and_agrees_with_the_tree(self):
        self.echo()
        self._git("add", "--", "data/summary.json")
        rc, doc = self.run_json("--staged")
        self.assertEqual((1, ["high-entropy"]), (rc, self.live(doc)))
        self.allow(f"{_sha(DISK)}  data/*  # a disk's own name")
        self._git("add", "--", ".secretscanvalues")
        staged, tree = self.run_json("--staged"), self.run_json()
        for rc, doc in (staged, tree):
            self.assertEqual((0, "accepted", 1),
                             (rc, doc["verdict"], doc["suppressed"]["by_vouched_value"]))
        self.assertIsNone(staged[1]["vouched_values"]["unmatched_lines"])

    def test_both_files_are_read_from_the_working_tree(self):
        # Pinned as a pair: whichever plane one moves to, the other goes too.
        self.echo()
        self.echo(rel="other/summary.json")
        self._git("add", "--", "data", "other")
        self.allow(f"{_sha(DISK)}  data/*  # a disk's own name")
        self.write(".secretscanignore", "other/  # a fixture\n")
        rc, doc = self.run_json("--staged")
        self.assertEqual(0, rc)
        self.assertEqual((1, 1), (doc["suppressed"]["by_vouched_value"],
                                  doc["suppressed"]["files_by_ignore_glob"]))

    def test_value_entries_reads_the_staged_lines_too(self):
        self.echo()
        self._git("add", "--", "data/summary.json")
        rc, out, _ = self.run_main("--staged", "--value-entries")
        self.assertEqual((0, f"{_sha(DISK)}  data/summary.json\n"), (rc, out))


class SeamAndCapThroughMain(unittest.TestCase):
    """160/350 SP4: the overlong-line seam (SP1) and the findings cap (SP3),
    pinned through `main --json` with the window and cap shrunk so a fixture
    stays small. The constants are read at call time, so patching works."""

    TOKEN = "Gk8xQvie2mNfR7pLzW3dTaHbQ9rT4uWx"

    def setUp(self):
        self._td = tempfile.TemporaryDirectory()
        self.tmp = Path(self._td.name)

    def tearDown(self):
        self._td.cleanup()

    def scan(self, text, **consts):
        from unittest import mock
        (self.tmp / "f.txt").write_text(text)
        with contextlib.ExitStack() as stack:
            for name, value in consts.items():
                stack.enter_context(mock.patch.object(ss, name, value))
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                code = ss.main(["--root", str(self.tmp), "--json",
                                str(self.tmp / "f.txt")])
        return code, json.loads(buf.getvalue())

    def seam(self, line):
        return self.scan(line + "\n", READ_CHUNK_BYTES=64,
                         LINE_WINDOW_BYTES=300, LINE_WINDOW_OVERLAP=80)

    def test_a_token_in_the_first_overlap_is_listed_once(self):
        code, out = self.seam("a " * 125 + self.TOKEN + " " + "b " * 300)
        self.assertEqual(1, code)
        self.assertEqual(1, len(out["findings"]))
        self.assertEqual(1, out["counts"]["blocking"])

    def test_two_tokens_with_one_excerpt_in_a_late_window_are_both_listed(self):
        # The reversed token has the same length and entropy, so the same
        # redacted excerpt: the old (rule, excerpt) key collapsed them.
        code, out = self.seam("a " * 400 + self.TOKEN + " " + "c " * 20
                              + self.TOKEN[::-1] + " " + "b " * 300)
        self.assertEqual(2, len(out["findings"]))

    def test_a_token_longer_than_the_overlap_is_listed_once(self):
        rng = __import__("random").Random(1)
        alphabet = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
        token = "".join(rng.choice(alphabet) for _ in range(200))
        code, out = self.seam("a " * 120 + token + " " + "b " * 300)
        self.assertEqual(1, len(out["findings"]))

    def test_advisory_volume_cannot_hide_a_blocking_finding(self):
        lines = ["commit 9f3a1c2b4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f90"] * 5
        lines.append("blob " + self.TOKEN)
        code, out = self.scan("\n".join(lines) + "\n",
                              MAX_MATERIALIZED_FINDINGS=3)
        self.assertEqual(1, code)
        self.assertEqual({"blocking": 1, "advisory": 5}, out["counts"])
        self.assertEqual(["high-entropy"], [f["rule"] for f in out["findings"]
                                            if f["response"] == "block"])

    def test_allow_marked_hits_never_reach_the_cap(self):
        lines = ["blob " + self.TOKEN + "  # secretscan:allow: fixture"] * 5
        code, out = self.scan("\n".join(lines) + "\n",
                              MAX_MATERIALIZED_FINDINGS=3)
        self.assertEqual(0, code)
        self.assertEqual({"blocking": 0, "advisory": 0}, out["counts"])
        self.assertEqual(5, out["suppressed"]["by_allow_marker"])

    def test_hits_dedupe_drops_never_reach_the_cap(self):
        # Each line is an assigned secret and an entropy hit on one token;
        # dedupe keeps the assigned one, so four lines are four findings.
        lines = ['password = "%s"' % self.TOKEN] * 4
        code, out = self.scan("\n".join(lines) + "\n",
                              MAX_MATERIALIZED_FINDINGS=3)
        self.assertEqual(4, out["counts"]["blocking"])
        self.assertEqual(3, len(out["findings"]))


class PastTheFindingsCap(unittest.TestCase):
    """320/1210: a blocking finding past the cap still blocks AND is named; an
    excused line past it does neither; and neither memory nor time follows the
    number of findings."""

    TOKEN = SeamAndCapThroughMain.TOKEN
    setUp = SeamAndCapThroughMain.setUp
    tearDown = SeamAndCapThroughMain.tearDown
    scan = SeamAndCapThroughMain.scan
    GITHUB = "ghp_" + "Zk3" * 12

    def places(self, out):
        return [(r["path"], r["rule"], r["first_line"], r["last_line"], r["count"])
                for r in out["suppressed"]["beyond_finding_cap"]["blocking_at"]]

    def human(self, cap):
        from unittest import mock
        buf = io.StringIO()
        with mock.patch.object(ss, "MAX_MATERIALIZED_FINDINGS", cap), \
                contextlib.redirect_stdout(buf):
            code = ss.main(["--root", str(self.tmp), str(self.tmp / "f.txt")])
        return code, buf.getvalue()

    def test_a_real_secret_past_the_cap_blocks_and_is_named(self):
        lines = ["blob " + self.TOKEN] * 5 + ["plain", "key " + self.GITHUB]
        code, out = self.scan("\n".join(lines) + "\n", MAX_MATERIALIZED_FINDINGS=3)
        self.assertEqual(1, code)
        self.assertEqual(6, out["counts"]["blocking"])
        self.assertEqual([("f.txt", "high-entropy", 4, 5, 2),
                          ("f.txt", "github-token", 7, 7, 1)], self.places(out))
        code, text = self.human(3)
        self.assertEqual(1, code)
        self.assertIn("  f.txt:4-5  high-entropy ×2", text)
        self.assertIn("  f.txt:7  github-token", text)
        self.assertNotIn(self.GITHUB, text)
        self.assertNotIn(self.TOKEN, text)

    def test_an_excused_line_past_the_cap_neither_blocks_nor_is_named(self):
        # The cap is full of advisories AND of blocking findings.
        advisory = ["commit 9f3a1c2b4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f90"] * 5
        marked = ["blob " + self.TOKEN + "  # secretscan:allow: fixture"] * 4
        code, out = self.scan("\n".join(advisory + marked) + "\n",
                              MAX_MATERIALIZED_FINDINGS=3)
        self.assertEqual((0, []), (code, self.places(out)))
        live = ["blob " + self.TOKEN] * 3
        code, out = self.scan("\n".join(advisory + live + marked) + "\n",
                              MAX_MATERIALIZED_FINDINGS=3)
        self.assertEqual((1, 3, []),
                         (code, out["counts"]["blocking"], self.places(out)))
        self.assertEqual(4, out["suppressed"]["by_allow_marker"])

    def test_a_vouched_value_past_the_cap_is_excused(self):
        (self.tmp / ss.VALUES_FILE).write_text(
            _sha(self.TOKEN) + "  f.txt  # invented\n")
        other = self.TOKEN[::-1]
        lines = ["blob " + other] * 3 + ["blob " + self.TOKEN] * 3
        code, out = self.scan("\n".join(lines) + "\n", MAX_MATERIALIZED_FINDINGS=3)
        self.assertEqual((1, 3, []),
                         (code, out["counts"]["blocking"], self.places(out)))
        self.assertEqual(3, out["suppressed"]["by_vouched_value"])

    def test_a_token_in_two_windows_is_counted_once_past_the_cap(self):
        code, out = self.scan("a " * 125 + self.TOKEN + " " + "b " * 300 + "\n",
                              READ_CHUNK_BYTES=64, LINE_WINDOW_BYTES=300,
                              LINE_WINDOW_OVERLAP=80, MAX_MATERIALIZED_FINDINGS=0)
        self.assertEqual((1, 1), (code, out["counts"]["blocking"]))

    def test_no_file_goes_unnamed_when_the_rows_run_out_too(self):
        tally = ss.Tally()
        from unittest import mock
        with mock.patch.object(ss, "MAX_MATERIALIZED_FINDINGS", 2):
            for path in ("a", "b", "c"):
                for line in (1, 3, 5):
                    ss._record([], tally, ss.Finding(path, line, "high-entropy",
                                                     "entropy", "medium", "<x>"))
        self.assertEqual([["a", "high-entropy", 5, 5, 1], ["b", "high-entropy", 1, 1, 1],
                          ["b", None, 3, 5, 2], ["c", None, 1, 5, 3]],
                         tally.blocking_over_at)
        self.assertEqual(tally.blocking_over_cap,
                         sum(r[4] for r in tally.blocking_over_at))
        self.assertIn("c:1-5  3 finding(s): scan this file alone",
                      ss.render_human([], tally))

    def test_memory_and_time_are_bounded_past_the_cap(self):
        import random
        import string
        rng = random.Random(1210)
        chars = string.ascii_letters + string.digits
        tokens = ["".join(rng.choices(chars, k=77)) + "aZ9" for _ in range(60_000)]
        # 60,000 findings on one line longer than a window, read first so they
        # are held; then 10,000 on alternate lines, so no two share a row.
        (self.tmp / "a.txt").write_text("\n\n".join(tokens[:10_000]) + "\n")
        (self.tmp / "b.txt").write_text(" ".join(tokens) + "\n")
        (self.tmp / "z.txt").write_text("key " + self.GITHUB + "\n")
        # A limit on CPU seconds, not on the clock, so a loaded machine cannot
        # fail it. Comparing each finding of the long line with every other took
        # over 100; this takes under 10.
        result = memprobe.run_and_measure(
            ["/bin/sh", "-c", 'ulimit -t 40; exec "$0" "$@"', sys.executable,
             BoundedMemory.SECRETSCAN, "--json", "--root", str(self.tmp),
             *(str(self.tmp / n) for n in ("b.txt", "a.txt", "z.txt"))],
            timeout=600, rss_limit_bytes=900 * 1024 * 1024)
        self.assertEqual(1, result.returncode, "killed, or it did not block")
        out = json.loads(result.stdout)
        self.assertGreater(out["counts"]["blocking"], 69_000)
        # assertTrue: a failing assertIn would print ten thousand rows.
        self.assertTrue(("z.txt", "github-token", 1, 1, 1) in self.places(out),
                        "the real secret past the cap is not named")
        # Twice the documented 100 MiB for two full budgets of findings.
        self.assertLess(result.peak_rss_bytes, 200 * 1024 * 1024)


class StagedPathControls(unittest.TestCase):
    """160/760 QP9: a staged file name can carry terminal control bytes, and
    the human report printed it raw."""

    def test_the_path_is_printed_without_controls(self):
        f = ss.Finding("a\x1b[2Jb\x07.txt", 3, "high-entropy", "entropy",
                       "medium", "<32 chars>")
        out = ss.render_human([f], ss.Tally())
        self.assertNotIn("\x1b", out)
        self.assertNotIn("\x07", out)
        self.assertIn("a[2Jb.txt:3", out)


if __name__ == "__main__":
    unittest.main()
