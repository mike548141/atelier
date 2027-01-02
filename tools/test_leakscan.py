"""Stdlib-only tests for leakscan (no pytest needed): `python3 -m unittest`."""

import contextlib
import datetime
import io
import json
import os
import re
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unicodedata
import unittest
import unittest.mock
import warnings
from pathlib import Path

# 160/320 RC10: runnable by module name from the repo root
# (`python3 -m unittest tools.test_leakscan`), like the other tests.
sys.path.insert(0, str(Path(__file__).resolve().parent))

import leakscan as ls
import memprobe
import test_support_regex as rxsupport

REPO_ROOT = Path(__file__).resolve().parent.parent

TOOLS_DIR = Path(__file__).resolve().parent


def scan(text, terms=None):
    return ls.scan_text("t", text, terms or [])


def rules(text, terms=None):
    return {f.rule for f in scan(text, terms)}


# ===========================================================================
# THE PII CANARY SUITE — personal-data KEY SHAPES that must ALWAYS flag.
#
# CONTRACT: a canary going quiet is a DETECTION REGRESSION, never a fixture to
# update casually. If a change to the key vocabulary or to placeholder
# suppression makes one of these pass clean, the change is wrong until a
# principal rules otherwise — do not edit the canary to match the new
# behaviour, and do not delete one to make a suite green.
#
# Why it exists (G1, ruled 2026-08-04, modelled on secretscan's SF3 suite): the
# key-context layer is the ONLY cover for a whole class of personal data — date
# of birth, bank account, passport, licence, NHI, plate, next of kin — because
# the sweep's don't-add list rules out detecting any of them by shape. There is
# no second net underneath. And this rule ships WITH a suppression (placeholder
# values), which is exactly the arrangement that let secretscan's SF1 slip: a
# new exemption silently un-flagged a whole credential family and no corpus
# re-scan could see it. These are the shapes a corpus of one estate cannot
# prove.
#
# Every value here is SYNTHETIC and deliberately constructed to survive
# placeholder suppression — a canary that the tool's own suppression eats is a
# canary that proves nothing. Adding a family is welcome. Removing or weakening
# one is a decision, not a refactor.
# ===========================================================================
PII_CANARIES = (
    # --- date of birth: three spellings of the key, since a key vocabulary
    # that only knows the underscored form knows almost nothing.
    ("dob, spelled out", "date_of_birth: 1984-02-29"),
    ("dob, abbreviated", "DOB = 29/02/1984"),
    ("dob, camelCase key", "birthDate: 1984-02-29"),

    # --- financial: the hyphenated NZ shape has its own structural rule; the
    # COMPACT digit form is key-context-only by ruling, so this is its only net.
    ("bank account, hyphenated", "bank_account: 12-3456-7890123-00"),
    ("bank account, compact digits", "account_number = 1234567890123456"),
    ("card number under a key", "card_number: 4111111111111111"),
    ("card verification value", "cvv = 987"),
    ("iban under a key", "iban: GB82WEST12345698765432"),

    # --- government identifiers: letters-plus-digits is the shape of a SKU, so
    # the key name is the whole of the evidence here.
    ("passport", "passport_number: ZZ000000"),
    ("driver licence", "drivers_licence: ZZ999999"),
    ("nhi", "nhi_number: ZZZ0008"),
    ("ird number", "ird_number: 123456789"),
    ("tax file number", "tax_file_number: 987654321"),
    ("social security number", "ssn: 123-45-6789"),

    # --- health: the class with no shape at all.
    ("medication", "medication: amoxicillin"),
    ("prescription", "prescription: amoxicillin-500"),
    ("allergy", "allergies: shellfish"),
    ("blood type", "blood_type: O-negative"),
    ("patient name", "patient_name: Jane"),

    # --- people and places attached to a person.
    ("next of kin", "next_of_kin: Jane"),
    ("emergency contact", "emergency_contact: 021 555 1234"),
    ("maiden name", "maiden_name: Jane"),
    ("home address", "home_address: 12 Nowhere"),
    ("home address, camelCase key", "homeAddress: 12"),

    # --- vehicle.
    ("number plate", "number_plate: ZZZ999"),
    ("rego", "rego = ZZZ999"),

    # --- quoted value, the config-file spelling.
    ("quoted value", 'passport = "ZZ000000"'),
)


class PIICanarySuite(unittest.TestCase):
    """Standing detection canaries — see the CONTRACT comment above.

    Asserts the KEY-CONTEXT rule specifically, not merely "something flagged":
    several canaries also trip a structural rule by coincidence, and a canary
    that passes because a different rule happened to catch it would hide the
    exact regression this suite exists to catch."""

    def test_every_canary_flags_by_key_context(self):
        for name, line in PII_CANARIES:
            with self.subTest(canary=name):
                self.assertIn(
                    "pii-key-context", rules(line),
                    f"CANARY WENT QUIET: {name!r} no longer flags on key "
                    f"context. This is a detection regression in the rule or "
                    f"its placeholder suppression, not a stale fixture — fix "
                    f"the rule, do not edit this canary.")

    def test_canary_set_is_not_silently_shrunk(self):
        """Deleting a canary is the easy way to make this suite green again.

        The count is pinned so doing it has to be deliberate: raise the number
        when you ADD a family, and treat any need to lower it as a decision for
        a principal, with the reason written down."""
        self.assertGreaterEqual(len(PII_CANARIES), 27)
        self.assertEqual(len(set(PII_CANARIES)), len(PII_CANARIES),
                         "duplicate canary")


# The other direction: a documented, templated or fill-me value under the SAME
# keys must stay quiet, or the rule fires on every example config in the repo
# and gets disabled within a week.
PII_PLACEHOLDERS = (
    ("angle-bracket template", "dob: <date-of-birth>"),
    ("format spec", "dob: yyyy-mm-dd"),
    ("to-be-decided", "passport_number: TBD"),
    ("unknown", "dob: unknown"),
    ("env indirection", "bank_account: ${BANK_ACCOUNT}"),
    ("shell indirection", "emergency_contact: $CONTACT"),
    ("secret-store indirection", "card_number: !secret card"),
    ("example marker", "passport_number: EXAMPLE123"),
    ("explicit placeholder", "medication: placeholder-drug"),
    ("not applicable", "nhi_number: n/a"),
    ("redaction", "ird_number: [redacted]"),
    ("repeated fill character", "number_plate: XXXX"),
    ("fictional marker", "patient_name: fictional-person"),
)


class PIIPlaceholderSuppression(unittest.TestCase):
    """G1's other half — the suppression that keeps the key-context rule from
    firing on documentation. Paired with the canaries deliberately: the two
    suites are each other's guard rails, so widening one has to face the
    other."""

    def test_placeholders_do_not_flag(self):
        for name, line in PII_PLACEHOLDERS:
            with self.subTest(placeholder=name):
                self.assertNotIn("pii-key-context", rules(line))

    def test_placeholder_set_is_not_silently_shrunk(self):
        self.assertGreaterEqual(len(PII_PLACEHOLDERS), 13)


class Structural(unittest.TestCase):
    def test_email(self):
        self.assertIn("email", rules("reach me at a.b@example.co.nz please"))

    def test_mac(self):
        self.assertIn("mac-address", rules("bssid 00:11:22:33:44:55"))

    def test_private_key_header(self):
        self.assertIn("private-key-header",
                      rules("-----BEGIN OPENSSH PRIVATE KEY-----"))

    def test_aws_key(self):
        self.assertIn("aws-access-key-id", rules("AKIAIOSFODNN7EXAMPLE"))

    def test_jwt(self):
        tok = "eyJhbGciOi.eyJzdWIiOi.SflKxwRJSM"
        self.assertIn("jwt", rules(f"token {tok}"))

    def test_ipv4_flagged(self):
        self.assertIn("ipv4", rules("gateway 10.1.3.5"))

    def test_ipv4_testnet_safe(self):
        # RFC 5737 doc range must not trip — docs legitimately use it.
        self.assertNotIn("ipv4", rules("example 192.0.2.44 in the manual"))

    def test_ipv4_unspecified_safe(self):
        self.assertNotIn("ipv4", rules("syslog target 0.0.0.0 disables it"))

    def test_semver_not_ipv4(self):
        self.assertNotIn("ipv4", rules("bumped to version 1.2.3 today"))

    def test_coordinates(self):
        self.assertIn("coordinates", rules("home at 12.3456, 98.7654"))

    def test_nz_address(self):
        self.assertIn("nz-address", rules("742 Evergreen Terrace is the place"))


class LocalTerms(unittest.TestCase):
    def terms(self, *words):
        return [(w, re.compile(r"\b" + re.escape(w) + r"\b", re.IGNORECASE))
                for w in words]

    def test_literal_word_boundary(self):
        self.assertIn("local-term", rules("call Bart about it", self.terms("Bart")))

    def test_case_insensitive(self):
        self.assertIn("local-term", rules("BART said so", self.terms("Bart")))

    def test_no_partial_word_match(self):
        # 'Bart' must not match inside 'Bartender'.
        self.assertNotIn("local-term", rules("a Bartender shift", self.terms("Bart")))

    def test_no_terms_means_structural_only(self):
        self.assertNotIn("local-term", rules("Bart here", []))


def blocking(fs):
    return {f.rule for f in fs if f.blocks}


def reporting(fs):
    return {f.rule for f in fs if not f.blocks}


class Disable(unittest.TestCase):
    """115/090: a disabled rule REPORTS instead of being skipped. Before it,
    `--disable` dropped the rule's hits unseen."""

    def test_disabled_rule_reports_without_blocking(self):
        self.assertIn("ipv4", blocking(scan("gateway 10.0.0.5 here")))  # baseline
        fs = ls.scan_text("t", "gateway 10.0.0.5 here", [], frozenset({"ipv4"}))
        self.assertEqual((set(), {"ipv4"}), (blocking(fs), reporting(fs)))

    def test_disable_keeps_other_rules_blocking(self):
        fs = ls.scan_text("t", "10.0.0.1 and a.b@c.com", [], frozenset({"ipv4"}))
        self.assertEqual({"email"}, blocking(fs))
        self.assertEqual({"ipv4"}, reporting(fs))

    def test_local_terms_survive_disable(self):
        terms = [("Acme", re.compile(r"\bAcme\b", re.IGNORECASE))]
        fs = ls.scan_text("t", "Acme at 10.0.0.1", terms,
                          frozenset({"ipv4", "email", "mac-address"}))
        self.assertEqual({"local-term"}, blocking(fs))
        self.assertEqual({"ipv4"}, reporting(fs))


class Allow(unittest.TestCase):
    def test_inline_allow_marker_exempts_line(self):
        self.assertEqual([], scan("secret a.b@example.com  # leakscan:allow: doc"))

    # Rule (c) — reasoned. A marker with no reason is a mention, not an
    # exemption. This is the 2026-08-05 tightening: it used to exempt.
    def test_bare_marker_without_reason_does_not_exempt(self):
        self.assertIn("email", rules("a.b@example.com  # leakscan:allow"))

    def test_marker_with_empty_reason_does_not_exempt(self):
        self.assertIn("email", rules("a.b@example.com  # leakscan:allow:"))

    def test_prose_mention_of_the_marker_does_not_exempt(self):
        self.assertIn("email",
                      rules("we discussed the leakscan:allow marker; a.b@example.com"))

    # Rule (a) — narrow. A marker written for one rule must not silently
    # exempt a different leak sitting on the same line.
    def test_scoped_marker_exempts_only_its_own_rule(self):
        found = rules("host 172.16.31.7 mac aa:bb:cc:dd:ee:ff  "
                      "# leakscan:allow:ipv4: rendered example")
        self.assertNotIn("ipv4", found)
        self.assertIn("mac-address", found)

    def test_unscoped_marker_still_exempts_every_structural_rule(self):
        self.assertEqual([], scan("host 172.16.31.7 mac aa:bb:cc:dd:ee:ff  "
                                  "# leakscan:allow: whole line is a fixture"))

    def test_scoped_marker_naming_no_real_rule_exempts_nothing(self):
        # A typo fails CLOSED: the finding still reports rather than the
        # marker silently covering everything or nothing being checked.
        self.assertIn("ipv4",
                      rules("host 172.16.31.7  # leakscan:allow:ipv44: typo"))

    def test_reason_containing_a_colon_still_parses_as_unscoped(self):
        self.assertEqual([], scan("a.b@example.com  # leakscan:allow: see ADR 0005: public"))

    # A reason that OPENS by quoting the flagged token is the clearest way to
    # write one, and for a while it silently exempted nothing: the first
    # character had to be `\w`, so a leading quote made the whole marker
    # unparseable and the finding still blocked. Found 2026-08-09 when a public
    # child's floor went red on a line whose marker had read correctly to every
    # human who reviewed it. Silent, because a voided marker and an absent one
    # produce identical output.
    def test_reason_may_open_with_a_quote(self):
        self.assertEqual([], scan('host 172.16.31.7  '
                                  '# leakscan:allow: "172.16.31.7" is a doc fixture'))
        self.assertEqual([], scan("host 172.16.31.7  "
                                  "# leakscan:allow: '172.16.31.7' is a doc fixture"))

    def test_reason_may_open_with_a_typographic_quote(self):
        self.assertEqual([], scan("host 172.16.31.7  "
                                  "# leakscan:allow: “172.16.31.7” is a fixture"))

    # The guard the quote fix must not weaken: an EMPTY marker still exempts
    # nothing, including the commonest Markdown spelling where the comment
    # closer follows the colon.
    def test_marker_closed_by_a_html_comment_still_does_not_exempt(self):
        self.assertIn("email",
                      rules("a.b@example.com  <!-- leakscan:allow: -->"))

    # D1 (Mike ruled 2026-08-04) — an allow-marker exempts STRUCTURAL rules
    # only; the machine-local term list is the highest-confidence layer and
    # always runs.
    def test_allow_marker_does_not_silence_the_local_term_list(self):
        terms = [("Wairarapa", re.compile(r"\bWairarapa\b", re.IGNORECASE))]
        found = scan("Wairarapa a.b@example.com  # leakscan:allow: doc", terms)
        self.assertEqual(["local-term"], [f.rule for f in found])

    # The one deliberate hatch (Mike ruled 2026-08-09): a scope NAMING
    # `local-term` — the human judging exactly that layer, on the record —
    # exempts term hits on the line. D1's accidental route stays closed.
    def test_a_scope_naming_local_term_exempts_the_term_hit(self):
        terms = [("Wairarapa", re.compile(r"\bWairarapa\b", re.IGNORECASE))]
        found = scan("Wairarapa  # leakscan:allow:local-term: published here",
                     terms)
        self.assertEqual([], found)

    def test_the_local_term_scope_is_counted_never_silent(self):
        terms = [("Wairarapa", re.compile(r"\bWairarapa\b", re.IGNORECASE))]
        tally = ls.Tally()
        ls.scan_text("t", "Wairarapa  # leakscan:allow:local-term: published",
                     terms, frozenset(), tally)
        self.assertEqual({"local-term": 1}, tally.by_marker)

    def test_comma_scopes_compose_across_layers(self):
        # The forcing case's real shape: a published identity line needs the
        # structural email rule AND the term layer exempted, one marker, each
        # covered rule named.
        terms = [("Wairarapa", re.compile(r"\bWairarapa\b", re.IGNORECASE))]
        line = ("Wairarapa a.b@example.com  "
                "# leakscan:allow:email,local-term: published worked example")
        self.assertEqual([], scan(line, terms))

    def test_a_local_term_scope_does_not_drag_structural_rules_with_it(self):
        terms = [("Wairarapa", re.compile(r"\bWairarapa\b", re.IGNORECASE))]
        found = scan("Wairarapa a.b@example.com  "
                     "# leakscan:allow:local-term: name is public, email is not",
                     terms)
        self.assertEqual(["email"], [f.rule for f in found])

    def test_a_local_term_scope_without_a_reason_exempts_nothing(self):
        terms = [("Wairarapa", re.compile(r"\bWairarapa\b", re.IGNORECASE))]
        found = scan("Wairarapa  # leakscan:allow:local-term:", terms)
        self.assertEqual(["local-term"], [f.rule for f in found])


class Suppression(unittest.TestCase):
    """Rule (b) — a suppressed finding is counted, never silently dropped."""

    def test_marker_suppressions_are_counted_per_rule(self):
        tally = ls.Tally()
        ls.scan_text("t", "host 172.16.31.7  # leakscan:allow: fixture\n"
                          "mail a.b@example.com  # leakscan:allow: fixture\n",
                     [], frozenset(), tally)
        self.assertEqual({"ipv4": 1, "email": 1}, tally.by_marker)
        self.assertEqual(2, tally.marker_total)

    def test_clean_scan_with_no_suppressions_reports_zeros(self):
        # Known zeros are printed, so two runs can be read side by side.
        summary = ls.Tally().summary()
        self.assertIn("0 by allow-marker", summary)
        self.assertIn("0 file(s) by .leakscanignore", summary)
        self.assertIn("0 rule(s) disabled", summary)

    def test_summary_names_the_disabled_rules(self):
        self.assertIn("ipv4", ls.Tally(disabled_rules=("ipv4",)).summary())

    def test_render_reports_suppression_on_an_all_accepted_run(self):
        # 020/040: a run that excused something is not headlined "clean".
        tally = ls.Tally()
        tally.note_marker("email")
        out = ls.render_human([], None, True, tally)
        self.assertNotIn("leakscan clean", out)
        self.assertEqual(
            "✓ leakscan all accepted — nothing live; excused, not absent: "
            "1 by allow-marker (structural + local).", out.splitlines()[0])
        self.assertIn("1 by allow-marker", out)

    def test_the_headline_names_every_mechanism_that_excused_something(self):
        tally = ls.Tally(files_by_glob=7, binaries_by_manifest=2)
        tally.note_marker("email")
        head = ls.render_human([], None, False, tally).splitlines()[0]
        self.assertIn("1 by allow-marker, 7 file(s) by .leakscanignore, "
                      "2 binary file(s) by .leakscanbinaries "
                      "(structural only)", head)

    def test_nothing_excused_keeps_the_clean_headline(self):
        out = ls.render_human([], None, True, ls.Tally())
        self.assertEqual("✓ leakscan clean (structural + local).",
                         out.splitlines()[0])

    def test_disabled_rules_and_coverage_gaps_do_not_make_a_run_accepted(self):
        tally = ls.Tally(disabled_rules=("ipv4",), binaries_untracked=3)
        tally.pruned.files = 4
        self.assertEqual(0, tally.accepted_total)
        self.assertIn("leakscan clean", ls.render_human([], None, True, tally))

    def test_a_live_finding_outranks_accepted(self):
        tally = ls.Tally()
        tally.note_marker("email")
        f = ls.Finding("f.txt", 1, "email", "structural", "high", "x@y")
        out = ls.render_human([f], None, True, tally)
        self.assertIn("✗ leakscan: 1 finding(s)", out.splitlines()[0])
        self.assertNotIn("all accepted", out)


class LoadTerms(unittest.TestCase):
    def test_missing_list_warns(self):
        terms, warning = ls.load_local_terms(None)
        self.assertEqual([], terms)
        self.assertIsNotNone(warning)

    def test_regex_prefix(self):
        import tempfile, os
        fd, path = tempfile.mkstemp()
        try:
            with os.fdopen(fd, "w") as fh:
                fh.write("# a comment\nregex:ACME-\\d{4}\nPlainName\n")
            terms, warning = ls.load_local_terms(ls.Path(path))
            self.assertIsNone(warning)
            self.assertEqual(2, len(terms))
            hits = rules("ticket ACME-1234 for PlainName", terms)
            self.assertIn("local-term", hits)
        finally:
            os.remove(path)


class PluralInflection(unittest.TestCase):
    """Ruled 2026-09-18 (roadmap 320/240): a listed term must ALSO catch its
    plural and plural-possessive, always on, fails closed — a possessive was
    the live shape that evaded a correctly-listed term while the scanner
    reported the file clean. Synthetic terms only, per the queue-run brief."""

    def _terms(self, body):
        import tempfile, os
        fd, path = tempfile.mkstemp()
        try:
            with os.fdopen(fd, "w") as fh:
                fh.write(body)
            terms, warning = ls.load_local_terms(ls.Path(path))
            self.assertIsNone(warning)
            return terms
        finally:
            os.remove(path)

    def test_bare_term_still_matches(self):
        terms = self._terms("Xxxx\n")
        self.assertIn("local-term", rules("call Xxxx today", terms))

    def test_singular_possessive_matches(self):
        # \bXxxx\b already matched Xxxx's before this change (boundary sits
        # before the apostrophe regardless of what follows) — this pins that
        # so a future refactor can't silently lose it.
        terms = self._terms("Xxxx\n")
        self.assertIn("local-term", rules("read Xxxx's report", terms))

    def test_bare_plural_matches(self):
        terms = self._terms("Xxxx\n")
        self.assertIn("local-term", rules("the Xxxxs arrived", terms))

    def test_plural_possessive_matches(self):
        terms = self._terms("Xxxx\n")
        self.assertIn("local-term", rules("the Xxxxs' report", terms))

    def test_substring_inside_a_longer_word_still_does_not_match(self):
        # The inflection must not reopen the word-boundary gap it closed:
        # a term must still not match inside an unrelated longer word.
        terms = self._terms("ann\n")
        self.assertNotIn("local-term", rules("the annual review", terms))
        self.assertIn("local-term", rules("call ann today", terms))

    def test_forms_prefix_also_gets_the_plural_suffix(self):
        terms = self._terms("forms:Jane Q Public\n")
        self.assertIn("local-term", rules("see jane-q-publics today", terms))
        self.assertIn("local-term", rules("see jane-q-publics' report", terms))

    def test_regex_prefix_term_is_not_pluralised(self):
        # regex: is operator-authored verbatim and must be untouched by this.
        terms = self._terms("regex:Widget-\\d{3}\n")
        body, pattern = terms[0]
        self.assertEqual(pattern.pattern, "Widget-\\d{3}")


class Ignore(unittest.TestCase):
    def test_exact_glob(self):
        self.assertTrue(ls._ignored("tools/test_leakscan.py", ["tools/test_leakscan.py"]))

    def test_subtree_glob(self):
        # a bare dir/prefix glob matches everything beneath it
        self.assertTrue(ls._ignored("tiki/tests/fixtures/x.yaml", ["tiki/tests/"]))
        self.assertTrue(ls._ignored("tiki/tests/fixtures/x.yaml", ["tiki/tests"]))

    def test_non_match(self):
        self.assertFalse(ls._ignored("src/real.py", ["tools/test_leakscan.py"]))


class Redact(unittest.TestCase):
    def test_short_masked(self):
        self.assertEqual("a****", ls.redact("abcde"))

    def test_long_summarised(self):
        out = ls.redact("supersecretvalue")
        self.assertNotIn("secret", out)
        self.assertIn("chars", out)


class CommitMessages(unittest.TestCase):
    """`--messages` (320/550): the same rule sets over a commit message, read
    only. A synthetic term in a temp list, so no real name enters the repo."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.terms = self.root / "terms.txt"
        self.terms.write_text("zephyrquill\n", encoding="utf-8")
        for args in (["init", "-q", "-b", "main"], ["config", "user.name", "t"],
                     ["config", "user.email", "t@example.invalid"],  # leakscan:allow: RFC-2606 fixture identity
                     ["config", "commit.gpgsign", "false"]):
            subprocess.run(["git", "-C", str(self.root), *args], check=True,
                           capture_output=True)

    def tearDown(self):
        self.tmp.cleanup()

    def _commit(self, name, message):
        (self.root / name).write_text("x\n", encoding="utf-8")
        subprocess.run(["git", "-C", str(self.root), "add", name], check=True,
                       capture_output=True)
        subprocess.run(["git", "-C", str(self.root), "commit", "-q", "-m", message],
                       check=True, capture_output=True)

    def _run(self, *argv):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            rc = ls.main(["--root", str(self.root), "--terms", str(self.terms), *argv])
        return rc, out.getvalue()

    def test_a_body_hit_is_found_and_never_blocks(self):
        self._commit("a", "clean title\n\nthe body names zephyrquill here")
        rc, out = self._run("--messages")
        self.assertEqual(rc, 0, out)
        self.assertIn("1 finding(s) in 1 of 1", out)
        self.assertNotIn("zephyrquill", out, "a finding never prints the term")

    def test_an_authorship_trailer_is_not_a_finding(self):
        self._commit("a", "title\n\nbody\n\n"
                          "Co-Authored-By: Someone <noreply@example.invalid>")  # leakscan:allow: RFC-2606 fixture identity
        rc, out = self._run("--messages")
        self.assertEqual(rc, 0, out)
        self.assertIn("0 finding(s) in 0 of 1", out)

    def test_a_clean_log_reports_zero(self):
        self._commit("a", "clean title")
        rc, out = self._run("--messages")
        self.assertEqual(rc, 0, out)
        self.assertIn("0 finding(s) in 0 of 1", out)

    def test_a_range_reads_only_that_range(self):
        self._commit("a", "names zephyrquill")
        self._commit("b", "clean title")
        rc, out = self._run("--messages", "HEAD^..HEAD")
        self.assertEqual(rc, 0, out)
        self.assertIn("0 finding(s) in 0 of 1", out)

    def test_a_marker_in_a_message_exempts_nothing(self):
        self._commit("a", "x zephyrquill <!-- leakscan:allow:local-term: a reason -->")
        rc, out = self._run("--messages")
        self.assertEqual(rc, 0, out)
        self.assertIn("1 finding(s)", out)

    def test_an_unreadable_range_is_broken_not_clean(self):
        self._commit("a", "x")
        rc, _ = self._run("--messages", "nosuch..HEAD")
        self.assertEqual(rc, 2)

    def test_it_refuses_paths_and_staged(self):
        self.assertEqual(self._run("--messages", "--staged")[0], 2)
        self.assertEqual(self._run("--messages", "HEAD", "somepath")[0], 2)

    def test_the_default_reads_every_ref(self):
        """160/1420 QT10: the `--all` default, pinned."""
        self._commit("a", "clean title")
        subprocess.run(["git", "-C", str(self.root), "checkout", "-q", "-b", "side"],
                       check=True, capture_output=True)
        self._commit("b", "names zephyrquill")
        subprocess.run(["git", "-C", str(self.root), "checkout", "-q", "main"],
                       check=True, capture_output=True)
        rc, out = self._run("--messages")
        self.assertEqual(rc, 0, out)
        self.assertIn("1 finding(s) in 1 of 2", out)

    def test_messages_with_findings_counts_messages_not_findings(self):
        """160/1420 QT10: two hits in one message is one message."""
        self._commit("a", "zephyrquill title\n\nand zephyrquill again")
        self._commit("b", "clean title")
        rc, out = self._run("--messages", "--json")
        self.assertEqual(rc, 0, out)
        d = json.loads(out)
        self.assertEqual((d["messages"], d["messages_with_findings"]), (2, 1))
        self.assertEqual(len(d["findings"]), 2)
        self.assertNotIn("zephyrquill", out, "the JSON never carries the term")

    def test_an_option_or_a_path_as_revs_is_refused(self):
        """160/1420 QT4 and QT14: never handed to `git log` as an option."""
        self._commit("a", "x")
        written = self.root / "written.txt"
        self.assertEqual(self._run(f"--messages=--output={written}")[0], 2)
        self.assertFalse(written.exists())
        self.assertEqual(self._run("--messages", ".")[0], 2)


class RequireTerms(unittest.TestCase):
    """Review B5: to automation, a degraded structural-only exit-0 pass is
    indistinguishable from full cover; --require-terms makes it fail closed."""

    def _run(self, argv):
        import os, tempfile
        from unittest import mock
        with tempfile.TemporaryDirectory() as td:
            absent = str(ls.Path(td) / "absent-terms.txt")
            env = {k: v for k, v in os.environ.items()
                   if k != "ATELIER_LEAKSCAN_TERMS"}
            with mock.patch.dict(os.environ, env, clear=True), \
                 mock.patch.object(ls, "DEFAULT_LOCAL_TERMS", absent):
                return ls.main(argv + ["--root", td, td])

    def test_require_terms_fails_closed_without_list(self):
        self.assertEqual(2, self._run(["--require-terms"]))

    def test_default_still_degrades_to_pass(self):
        # the peer-adopter case: no list, no flag → structural-only, exit 0
        self.assertEqual(0, self._run([]))

    def test_an_explicit_terms_path_that_does_not_exist_is_an_error(self):
        """AP4 (ruled 2026-08-23): a mistyped dedicated-list path silently
        fell back to the default list — quieter cover on exactly the plane
        EP3 hardened against silent degradation. Explicit-but-missing is now
        exit 2, on both the flag and the env var."""
        self.assertEqual(2, self._run(["--terms", "/nonexistent/terms.txt"]))
        import os
        from unittest import mock
        with mock.patch.dict(os.environ,
                             {"ATELIER_LEAKSCAN_TERMS": "/nonexistent/t.txt"}):
            with self.assertRaises(ls.TermsPathError):
                ls.resolve_terms_path(None)

    def _run_capture(self, argv, env_terms=None):
        """(exit, stdout, stderr) with the machine's own list kept out of it."""
        import contextlib, io, os, tempfile
        from unittest import mock
        with tempfile.TemporaryDirectory() as td:
            absent = str(ls.Path(td) / "absent-terms.txt")
            env = {k: v for k, v in os.environ.items()
                   if k != "ATELIER_LEAKSCAN_TERMS"}
            if env_terms is not None:
                env["ATELIER_LEAKSCAN_TERMS"] = env_terms
            out, err = io.StringIO(), io.StringIO()
            with mock.patch.dict(os.environ, env, clear=True), \
                 mock.patch.object(ls, "DEFAULT_LOCAL_TERMS", absent), \
                 contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                rc = ls.main(argv + ["--root", td, td])
            return rc, out.getvalue(), err.getvalue()

    def test_an_empty_term_list_is_refused_under_require_terms(self):
        """AR3: a zero-byte list (a failed sync, a truncated write) satisfied
        --require-terms, loaded nothing, and the pass line claimed local cover.
        Comments-only loads nothing either."""
        import tempfile
        with tempfile.TemporaryDirectory() as td:
            for body in ("", "# just a comment\n\n"):
                f = ls.Path(td) / "t.txt"
                f.write_text(body)
                rc, out, err = self._run_capture(
                    ["--require-terms", "--terms", str(f)])
                self.assertEqual(2, rc, repr(body))
                self.assertIn("holds no terms", err)
                # A new adopter's list was never lost (160/1220 TL10).
                self.assertIn("Add your terms to it", err)
                self.assertNotIn("clean", out)

    def test_an_empty_term_list_without_require_terms_is_structural_only(self):
        """The CI / fixture case must stay green, but must not claim cover: it
        degrades exactly as an absent list does, with a warning naming it."""
        import tempfile
        with tempfile.TemporaryDirectory() as td:
            f = ls.Path(td) / "t.txt"
            f.write_text("")
            rc, out, err = self._run_capture(["--terms", str(f)])
        self.assertEqual(0, rc)
        self.assertIn("structural only", out)
        self.assertNotIn("structural + local", out)
        self.assertIn("holds no terms", out)

    def test_the_absent_list_warning_says_a_ci_runner_expects_it(self):
        """260/060 (rpi F9): the warning every child's CI run prints must not
        read as a defect there. It still says STRUCTURAL only and still tells
        a machine how to get the full cover; it adds that a runner holds no
        list by design and that the hook plane carries the full cover."""
        terms, warning = ls.load_local_terms(None)
        self.assertEqual([], terms)
        self.assertIn("STRUCTURAL patterns only", warning)
        self.assertIn("CI runner", warning)
        self.assertIn("by design", warning)
        self.assertIn("--require-terms", warning)
        self.assertIn("ATELIER_LEAKSCAN_TERMS", warning)

    def test_a_populated_term_list_still_claims_local_cover(self):
        import tempfile
        with tempfile.TemporaryDirectory() as td:
            f = ls.Path(td) / "t.txt"
            f.write_text("zzz-no-fixture-has-this\n")
            rc, out, err = self._run_capture(
                ["--require-terms", "--terms", str(f)])
        self.assertEqual(0, rc)
        self.assertIn("structural + local", out)

    def test_an_unreadable_term_list_is_exit_2_with_a_remedy(self):
        """AR3: a directory, or a mode-000 file, was a raw traceback and exit 1
        with no remedy -- the 'reaches for --no-verify' hazard."""
        import os, tempfile
        with tempfile.TemporaryDirectory() as td:
            d = ls.Path(td) / "adir"
            d.mkdir()
            rc, out, err = self._run_capture(["--terms", str(d)])
            self.assertEqual(2, rc)
            self.assertIn("cannot be read", err)
            self.assertIn("--terms", err)
            self.assertNotIn("Traceback", err)
            f = ls.Path(td) / "locked.txt"
            f.write_text("zzz\n")
            f.chmod(0)
            try:
                if not os.access(f, os.R_OK):    # root can read anything
                    rc, out, err = self._run_capture(["--terms", str(f)])
                    self.assertEqual(2, rc)
                    self.assertIn("cannot be read", err)
            finally:
                f.chmod(0o600)

    def test_an_empty_explicit_value_is_refused_under_require_terms_only(self):
        """AR3: `--terms ""` / `ATELIER_LEAKSCAN_TERMS=` under --require-terms
        fell through to the default list silently. Refused there; without the
        flag it still means 'not set' (CI routes an unset secret into the env
        var as an empty string, and CI holds no list)."""
        rc, out, err = self._run_capture(["--require-terms", "--terms", ""])
        self.assertEqual(2, rc)
        self.assertIn("set but empty", err)
        rc, out, err = self._run_capture(["--require-terms"], env_terms="")
        self.assertEqual(2, rc)
        self.assertIn("$ATELIER_LEAKSCAN_TERMS is set but empty", err)
        # without --require-terms: today's behaviour, structural-only exit 0
        self.assertEqual(0, self._run_capture(["--terms", ""])[0])
        self.assertEqual(0, self._run_capture([], env_terms="")[0])


class WholeTree(unittest.TestCase):
    """Whole-tree walk guards from the 2026-07-11 child-CI-floor review
    (findings N1–N3) — same class as the secretscan pins: no masked content
    dirs, no phantom-success on a bad path, ignore hatch CWD-independent."""

    def setUp(self):
        import shutil, tempfile
        self.tmp = ls.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        # A present-but-empty terms file keeps main() off any real
        # machine-local term list — structural rules are the point here.
        self.terms = self.tmp / "terms.txt"
        self.terms.write_text("")

    def _write(self, rel, text):
        p = self.tmp / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)

    def _main(self, argv):
        import contextlib, io
        with contextlib.redirect_stdout(io.StringIO()), \
                contextlib.redirect_stderr(io.StringIO()):
            return ls.main(argv + ["--terms", str(self.terms)])

    def test_content_dir_named_build_is_walked(self):
        # Regression (N1): `build`/`dist` are NOT hardcode-skipped — a content
        # dir sharing the name (atelier's own docs/build/) must be scanned.
        self._write("docs/build/note.md", "gateway is 10.20.30.40 today\n")
        fs = ls.scan_paths([self.tmp], self.tmp, [])
        self.assertEqual(["ipv4"], [f.rule for f in fs])

    def test_nonexistent_path_is_an_error_not_a_pass(self):
        # Regression (N2), the linkscan L1 class.
        self.assertEqual(2, self._main(["--root", str(self.tmp),
                                        str(self.tmp / "gone")]))

    def test_ignore_hatch_lives_when_cwd_is_not_root(self):
        # Regression (N3): CWD = workspace, root = repo (the floor.yml shape);
        # the repo's root-relative .leakscanignore globs must still match.
        #
        # The target is spelled `.` rather than `repo` since 2026-08-23: a
        # relative target resolves against --root, so `repo` now means
        # `repo/repo` and exits 2 (loudly, which is the point — roadmap
        # 010/110). `.` is the root itself under either reading.
        import os
        self._write("repo/docs/fixture.md", "gateway is 10.20.30.40 today\n")
        old = os.getcwd()
        os.chdir(self.tmp)
        try:
            self.assertEqual(1, self._main(["--root", "repo", "."]))
            self._write("repo/.leakscanignore", "# a reasoned fixture exemption\ndocs/fixture.md\n")
            self.assertEqual(0, self._main(["--root", "repo", "."]))
            # And the mixed-root spelling is refused rather than silently
            # scanning the workspace: repo/repo does not exist.
            self.assertEqual(2, self._main(["--root", "repo", "repo"]))
        finally:
            os.chdir(old)


class SelfTest(unittest.TestCase):
    def test_selftest_passes(self):
        self.assertEqual(0, ls._selftest())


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

    @classmethod
    def setUpClass(cls):
        # LK4: when the tree is not a git work tree (a source export), leakscan's
        # `git diff` fails first (exit 129, "git diff failed"), so these two
        # tests would fail on their message text and not on what they assert.
        r = subprocess.run(["git", "-C", str(REPO_ROOT), "rev-parse", "--git-dir"],
                           capture_output=True, text=True)
        if r.returncode != 0:
            raise unittest.SkipTest("not inside a git work tree")

    def _run(self, *args):
        import subprocess, sys
        return subprocess.run(
            [sys.executable, str(pathlib.Path(__file__).resolve().parent / "leakscan.py"), *args],
            capture_output=True, text=True, cwd=REPO_ROOT)

    def test_absolute_staged_path_is_refused(self):
        r = self._run("--staged", "--root", str(REPO_ROOT), "/tmp/anything")
        self.assertEqual(r.returncode, 2, "must be an environment error, not a pass")
        self.assertIn("absolute", r.stderr.lower())

    def test_error_names_the_working_form(self):
        """A refusal that doesn't say what to do instead just gets --no-verify'd."""
        r = self._run("--staged", "--root", str(REPO_ROOT), "/tmp/anything")
        self.assertIn("tiki/", r.stderr)


class StagedQuotedPaths(unittest.TestCase):
    """115/260 — a staged file whose path git quotes was never scanned: its
    `+++ "b/…"` header did not start `+++ b/`, so its added lines belonged to
    no file and a leak in them reached the commit. Real git, each spelling git
    quotes: a non-ASCII directory, a double quote, a tab, a backslash. The
    term list is an EMPTY file, so only the structural shapes are in play."""

    NAMES = ["café/note.md", 'say "hi".md', "tab\tname.md",
             "back\\slash.md"]
    # Assembled so this file does not itself carry the shape it plants.
    LEAK = "-----BEGIN " + "RSA PRIVATE KEY-----\n"

    def setUp(self):
        self.repo = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.repo, ignore_errors=True)
        self._git("init", "-q")
        empty = self.repo / "no-terms.txt"      # untracked; never staged
        empty.write_text("")
        env = unittest.mock.patch.dict(
            os.environ, {"ATELIER_LEAKSCAN_TERMS": str(empty)})
        env.start()
        self.addCleanup(env.stop)
        old = os.getcwd()
        os.chdir(self.repo)
        self.addCleanup(os.chdir, old)

    def _git(self, *args):
        return subprocess.run(["git", "-C", str(self.repo), "-c", "commit.gpgsign=false", *args],
                              capture_output=True, text=True, check=True)

    def _stage(self, name, text):
        p = self.repo / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
        self._git("add", "--", name)

    def _main(self, *argv):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf), \
                contextlib.redirect_stderr(io.StringIO()):
            return ls.main(["--staged", "--root", str(self.repo), *argv]), \
                buf.getvalue()

    def test_a_disabled_class_reports_on_the_staged_plane(self):
        # 994 LO3: the staged plane passes `disabled` through; pinned so a
        # call site that drops it cannot pass the suite (here for want of a
        # staged fixture class of its own).
        self._stage("plain.txt", "gateway 172.16.31.7\n")
        rc, out = self._main("--json", "--disable", "ipv4")
        self.assertEqual(0, rc)
        self.assertEqual(["ipv4"], [f["rule"] for f in
                                    json.loads(out)["advisory"]["findings"]])
        self.assertEqual(1, self._main()[0])

    def test_added_lines_are_keyed_by_the_real_path(self):
        for name in self.NAMES:
            with self.subTest(name=name):
                self._stage(name, "x\n")
                self.assertIn(name, ls.staged_added_lines())

    def test_a_planted_leak_is_found_and_the_path_reported_unquoted(self):
        for name in self.NAMES:
            with self.subTest(name=name):
                self._stage(name, "ok\n" + self.LEAK)
                code, out = self._main("--json")
                self.assertEqual(1, code)
                hits = {(f["path"], f["rule"])
                        for f in json.loads(out)["findings"]}
                self.assertIn((name, "private-key-header"), hits)
                self._git("rm", "-q", "-f", "--", name)

    def test_a_clean_quoted_path_still_passes(self):
        self._stage("café/ok.md", "# fine\n")
        code, _ = self._main()
        self.assertEqual(0, code)


class StagedPosedHeader(unittest.TestCase):
    """115/280 — an added line whose text begins `++ b/…` prints as `+++ b/…`,
    which `report.diff_header_path` accepts as a header. The old reader moved
    attribution to the posed (here ignored) path, hiding the leak after it, and
    dropped the posed line itself as "not an added line". The term list is an
    EMPTY file, so only the structural shapes are in play."""

    # Assembled so this file does not itself carry the shape it plants.
    LEAK = "-----BEGIN " + "RSA PRIVATE KEY-----"

    def setUp(self):
        self.repo = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.repo, ignore_errors=True)
        self._git("init", "-q")
        empty = self.repo / "no-terms.txt"      # untracked; never staged
        empty.write_text("")
        (self.repo / ".leakscanignore").write_text(
            "docs/ignored.md  # fixture: the path the posed header names\n")
        env = unittest.mock.patch.dict(
            os.environ, {"ATELIER_LEAKSCAN_TERMS": str(empty)})
        env.start()
        self.addCleanup(env.stop)
        old = os.getcwd()
        os.chdir(self.repo)
        self.addCleanup(os.chdir, old)

    def _git(self, *args):
        return subprocess.run(["git", "-C", str(self.repo), "-c", "commit.gpgsign=false", *args],
                              capture_output=True, text=True, check=True)

    def _stage(self, name, text):
        p = self.repo / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
        self._git("add", "--", name)

    def _paths(self):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf), \
                contextlib.redirect_stderr(io.StringIO()):
            code = ls.main(["--staged", "--root", str(self.repo), "--json"])
        return code, sorted(f["path"] for f in json.loads(buf.getvalue())["findings"])

    def test_a_posed_ignored_header_does_not_hide_the_leak_after_it(self):
        self._stage("posed.md", f"ok\n++ b/docs/ignored.md\n{self.LEAK}\n")
        self.assertEqual(
            {"posed.md": [(1, "ok"), (2, "++ b/docs/ignored.md"),
                          (3, self.LEAK)]},
            ls.staged_added_lines())
        self.assertEqual((1, ["posed.md"]), self._paths())

    def test_a_posed_quoted_header_does_not_hide_it_either(self):
        self._stage("posed.md", f'++ "b/docs/ignored.md"\n{self.LEAK}\n')
        self.assertEqual((1, ["posed.md"]), self._paths())

    def test_a_posed_line_is_itself_scanned(self):
        self._stage("posed.md", f"++ {self.LEAK}\n")
        self.assertEqual((1, ["posed.md"]), self._paths())

    def test_a_real_ignored_file_is_still_ignored(self):
        self._stage("docs/ignored.md", self.LEAK + "\n")
        self.assertEqual((0, []), self._paths())


class StagedRealLineNumbers(unittest.TestCase):
    """115/300 — a finding on the staged plane is reported at its line in the
    file, not at its position among the file's added lines. The old code
    joined the added lines and numbered the blob from 1, so a leak staged on
    line 5 of a file whose lines 1-4 were already committed was reported at
    line 1. The term list is an EMPTY file, so only the structural shapes are
    in play."""

    # Assembled so this file does not itself carry the shape it plants.
    LEAK = "-----BEGIN " + "RSA PRIVATE KEY-----"

    def setUp(self):
        self.repo = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.repo, ignore_errors=True)
        self._git("init", "-q")
        empty = self.repo / "no-terms.txt"      # untracked; never staged
        empty.write_text("")
        env = unittest.mock.patch.dict(
            os.environ, {"ATELIER_LEAKSCAN_TERMS": str(empty)})
        env.start()
        self.addCleanup(env.stop)
        old = os.getcwd()
        os.chdir(self.repo)
        self.addCleanup(os.chdir, old)

    def _git(self, *args):
        return subprocess.run(
            ["git", "-C", str(self.repo), "-c", "commit.gpgsign=false", *args],
            capture_output=True, text=True, check=True,
            env={**os.environ,
                 "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.invalid",  # leakscan:allow: RFC-2606 fixture identity for a throwaway test repo
                 "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.invalid"})  # leakscan:allow: RFC-2606 fixture identity for a throwaway test repo

    def _commit(self, name, lines):
        (self.repo / name).write_text("\n".join(lines) + "\n")
        self._git("add", "--", name)
        self._git("-c", "commit.gpgsign=false", "commit", "-q", "-m", "base")

    def _stage(self, name, lines):
        (self.repo / name).write_text("\n".join(lines) + "\n")
        self._git("add", "--", name)

    def _found(self):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf), \
                contextlib.redirect_stderr(io.StringIO()):
            code = ls.main(["--staged", "--root", str(self.repo), "--json"])
        return code, [(f["path"], f["line"], f["rule"])
                      for f in json.loads(buf.getvalue())["findings"]]

    def test_a_leak_below_unchanged_lines_reports_its_file_line(self):
        base = ["a", "b", "c", "d"]
        self._commit("c.md", base)
        self._stage("c.md", base + [self.LEAK])
        self.assertEqual({"c.md": [(5, self.LEAK)]}, ls.staged_added_lines())
        self.assertEqual((1, [("c.md", 5, "private-key-header")]),
                         self._found())

    def test_findings_in_a_second_hunk_report_their_file_lines(self):
        base = [f"l{i}" for i in range(1, 31)]
        self._commit("two.md", base)
        # One leak on new line 5; 20 unchanged lines later (more than a
        # hunk's context, so git cuts a second hunk) another on line 26.
        new = base[:4] + [self.LEAK] + base[4:24] + [self.LEAK] + base[24:]
        self._stage("two.md", new)
        self.assertEqual((1, [("two.md", 5, "private-key-header"),
                              ("two.md", 26, "private-key-header")]),
                         self._found())

    def test_a_new_file_still_reports_from_line_one(self):
        self._stage("fresh.md", ["# title", self.LEAK])
        self.assertEqual((1, [("fresh.md", 2, "private-key-header")]),
                         self._found())


class LinkedWorktreeSkipped(unittest.TestCase):
    """020/160 (E9): `_walk_files` must prune a directory whose `.git` entry
    is a regular FILE (`gitdir: <path>`, the linked-worktree/submodule
    marker) — not just one literally named `.git` that is a directory.
    Before this fix a session's own gitignored `.claude/worktrees/<name>/`
    grew into a full second checkout of the tree that the walk descended
    into anyway, double-counting every finding. Measured in `faves`
    2026-08-15: `leakscan .` reported 101 findings and blocked a commit,
    every one already covered by `.leakscanignore` one layer up — the
    ignore file's root-relative globs cannot match inside the nested
    copy."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def _write(self, rel, text):
        p = self.tmp / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)

    def _found(self):
        return {str(p.relative_to(self.tmp))
                for p in ls._walk_files(self.tmp)}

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


class IgnoreFileReasons(unittest.TestCase):
    """GUARDS.md rule (c) — an ignore glob is the widest allowance a scanner
    grants, so it is the last place an unexplained exemption should be
    possible. Enforced 2026-08-05; previously any bare glob was honoured."""

    def setUp(self):
        import tempfile, shutil
        self.tmp = pathlib.Path(tempfile.mkdtemp(prefix="leakscan-ign-"))
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def _write(self, body):
        (self.tmp / ".leakscanignore").write_text(body, encoding="utf-8")
        return ls.load_ignore_globs(self.tmp)

    def test_stanza_comment_is_a_reason(self):
        self.assertEqual(["docs/x.md"], self._write("# frozen history\ndocs/x.md\n"))

    def test_trailing_comment_is_a_reason(self):
        self.assertEqual(["docs/x.md"], self._write("docs/x.md  # frozen history\n"))

    def test_several_globs_share_one_stanza_comment(self):
        # The live files do this: one reason covering a group of globs.
        self.assertEqual(["a.md", "b.md"], self._write("# both are fixtures\na.md\nb.md\n"))

    def test_bare_glob_with_no_reason_is_refused(self):
        with self.assertRaises(ls.IgnoreFileError):
            self._write("docs/x.md\n")

    def test_blank_line_ends_the_stanza(self):
        # A comment cannot reason a glob it has been separated from.
        with self.assertRaises(ls.IgnoreFileError):
            self._write("# covers the one below\na.md\n\nb.md\n")

    def test_error_names_every_unreasoned_line(self):
        with self.assertRaises(ls.IgnoreFileError) as cm:
            self._write("a.md\nb.md\n")
        self.assertEqual(2, len(cm.exception.entries))

    def test_main_exits_2_on_an_unreasoned_ignore_file(self):
        # A broken scan is not a pass.
        (self.tmp / ".leakscanignore").write_text("docs/x.md\n", encoding="utf-8")
        (self.tmp / "doc.md").write_text("clean\n", encoding="utf-8")
        self.assertEqual(2, ls.main(["--root", str(self.tmp), str(self.tmp)]))


class IPv6Shape(unittest.TestCase):
    """D2 (ruled 2026-08-04, and E4 with it) — the rule took any THREE
    colon-separated hex-ish groups, which is also `HH:MM:SS`, a port map, a
    ratio and a hex colour triplet. Now it requires `::` or four-plus groups.
    Both directions pinned, because a tightening is the one kind of change
    that can quietly become a hole."""

    # --- must PASS (the false-positive class the sweep measured)
    def test_two_clock_times_do_not_flag(self):
        self.assertNotIn("ipv6", rules("ran 03:04:05 to 03:04:09"))

    def test_single_clock_time_does_not_flag(self):
        self.assertNotIn("ipv6", rules("elapsed 12:34:56 total"))

    def test_port_map_does_not_flag(self):
        self.assertNotIn("ipv6", rules("ports 8080:80:443 in compose"))

    def test_ratio_does_not_flag(self):
        self.assertNotIn("ipv6", rules("mix ratio 16:9:4 by volume"))

    def test_hex_colour_triplet_does_not_flag(self):
        self.assertNotIn("ipv6", rules("colour aa:bb:cc on the swatch"))

    def test_python_slice_does_not_flag(self):
        # The compressed form needs TWO hex groups, so `a[::2]` is not an
        # address. `::1` and the bare unspecified address are out for the same
        # reason — they carry no topology.
        self.assertNotIn("ipv6", rules("take every second item a[::2] here"))

    def test_scope_resolution_does_not_flag(self):
        self.assertNotIn("ipv6", rules("std::vector<int> holds them"))

    # --- must FLAG (real addresses, including the ULA shape the estate uses)
    def test_full_eight_group_address_flags(self):
        self.assertIn("ipv6",
                      rules("host 2001:0db8:85a3:0000:0000:8a2e:0370:7334"))

    def test_four_group_address_flags(self):
        self.assertIn("ipv6", rules("prefix fd00:1234:5678:9abc"))

    def test_compressed_address_flags(self):
        self.assertIn("ipv6", rules("gw fe80::1c2d:3e4f:5a6b:7c8d"))

    def test_ula_with_trailing_compression_flags(self):
        self.assertIn("ipv6", rules("ula fd12:3456:789a::1"))

    def test_leading_compression_flags(self):
        self.assertIn("ipv6", rules("addr ::abcd:1234 on the link"))


class IPv4SafeSet(unittest.TestCase):
    """D3 + D6 (ruled 2026-08-04): widen the safe set to the addresses that
    carry no topology, and match fixed values EXACTLY."""

    def test_netmasks_are_safe(self):
        for mask in ("255.255.255.0", "255.255.0.0", "255.0.0.0",
                     "255.255.254.0", "255.255.255.252"):
            with self.subTest(mask=mask):
                self.assertNotIn("ipv4", rules(f"netmask {mask} applies"))

    def test_broadcast_and_unspecified_are_safe(self):
        self.assertNotIn("ipv4", rules("broadcast 255.255.255.255"))
        self.assertNotIn("ipv4", rules("bind 0.0.0.0 for all interfaces"))

    def test_loopback_net_is_safe(self):
        self.assertNotIn("ipv4", rules("listening on 127.0.0.1 only"))

    def test_public_resolvers_are_safe(self):
        for r in ("8.8.8.8", "8.8.4.4", "1.1.1.1", "9.9.9.9",
                  "208.67.222.222"):
            with self.subTest(resolver=r):
                self.assertNotIn("ipv4", rules(f"upstream {r} configured"))

    # --- the safe set must not become a hole
    def test_private_space_still_flags(self):
        for addr in ("10.1.2.3", "192.168.1.1", "172.16.31.7", "100.64.1.1",
                     "169.254.1.1"):
            with self.subTest(addr=addr):
                self.assertIn("ipv4", rules(f"gateway {addr} here"))

    def test_d6_exact_match_not_prefix(self):
        # The old startswith test exempted anything BEGINNING with the
        # unspecified address, so a longer final octet rode in free.
        self.assertIn("ipv4", rules("odd literal 0.0.0.05 in a config"))

    def test_doc_ranges_still_match_by_prefix(self):
        # These are network prefixes, so prefix matching is the correct
        # semantics for them and stays.
        self.assertNotIn("ipv4", rules("example 198.51.100.7 in the manual"))


class IPv4UserAgentVersion(unittest.TestCase):
    """115/460: a browser user-agent's four-part VERSION (`Chrome/120.0.0.0`)
    has the shape of an address. 160/1640 UA1 narrowed the skip to what a browser
    really sends: a named browser token, and a three-digit major version followed
    by three zeros. Everything else after a slash reports."""

    def test_the_user_agent_shape_is_skipped(self):
        for line in (
                "Chrome/120.0.0.0",
                "HeadlessChrome/120.0.0.0;",
                'Creator "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 '
                '(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"',
                "(Edg/120.0.0.0)",
                "[EdgA/120.0.0.0]",
                "Chromium/120.0.0.0\tx",
                "the `Chrome/120.0.0.0` token in a doc",
                "'Chrome/120.0.0.0'",
                "OPR/105.0.0.0, Chrome/120.0.0.0"):
            with self.subTest(line=line):
                self.assertNotIn("ipv4", rules(line))
                # ...and the skip is what silenced it (UA6: one line here once
                # never matched the rule, so it proved nothing).
                with unittest.mock.patch.object(ls, "_ipv4_is_ua_version",
                                                return_value=False):
                    self.assertIn("ipv4", rules(line))

    def test_every_form_the_first_skip_hid_reports_again(self):
        # UA1's table, and its reviewer's probe list: each of these reported
        # before 2026-11-20, was silent until this was narrowed, and carries an
        # address where a version would go.
        for line, n in (
                ("Call From MASTER01/10.1.2.3 to worker:8020 failed", 1),
                ("java.net.ConnectException: Connection refused: Dbhost/10.1.2.3", 1),
                ("setspn -S HTTP/10.1.2.3 svc_web", 1),
                ("TERMSRV/10.1.2.3", 1),
                ("- DIRECT/10.1.2.3 text/html", 1),
                ("Dial(SIP/10.1.2.3)", 1),
                ("| NAS/10.1.2.3 | storage |", 1),
                ("Router/10.1.2.3", 1),
                ("Printer/10.1.2.3, Scanner/10.1.2.4", 2),
                ("target=Server/10.1.2.3", 1),
                ("host: Gateway/10.1.2.3", 1),
                ('addr = "Node/10.1.2.3"', 1),
                ("C:\\Backups/10.1.2.3", 1),
                ("user@Server/10.1.2.3", 1),
                ("(Host/10.1.2.3)", 1),
                ("IP/10.1.2.3", 1), ("X/10.1.2.3", 1), ("A1/10.1.2.3", 1),
                ("Chrome/10.1.2.3", 1),
                ("Chrome/172.16.31.7", 1),
                ("Peer/10.1.2.3 Peer/10.1.2.4 Peer/10.1.2.5", 3),
                ("backups/Home Server/10.1.2.3 config.txt", 1),
                ("see docs/Old Hosts/10.1.2.3 for the dump", 1),
                ("a/b/My Chrome/10.1.2.3", 1),
                ("Server/10.1.2.3 down", 1)):
            with self.subTest(line=line):
                self.assertEqual(
                    n, [f.rule for f in scan(line)].count("ipv4"))

    def test_every_path_name_the_first_skip_hid_reports_again(self):
        for rel in ("Hosts/10.1.2.3", "Hosts/10.1.2.3 notes", "Hosts/10.1.2.3,old",
                    "docs/Old Hosts/10.1.2.3", "docs/Old Hosts/10.1.2.3 notes.txt",
                    "Network/10.1.2.3 router config.txt",
                    "inventory/Home Lab/10.1.2.3 switch.md",
                    "Logs/10.1.2.3 backup.txt", "Logs/10.1.2.3.txt"):
            with self.subTest(rel=rel):
                self.assertEqual(["ipv4"],
                                 [f.rule for f in ls.scan_path_name(rel, [])])

    def test_a_real_address_still_reports_beside_a_version(self):
        self.assertIn("ipv4", rules("Chrome/120.0.0.0 reached gateway 10.1.2.3"))
        self.assertIn("ipv4", rules("from 10.1.2.3 with Chrome/120.0.0.0"))

    def test_a_url_a_key_value_and_a_bare_address_still_report(self):
        for line in ("see http://10.1.2.3/admin", "https://10.1.2.3/",
                     "ip=10.1.2.3", "gateway 10.1.2.3", "10.1.2.3", "/10.1.2.3",
                     "src/10.1.2.3", "logs/10.1.2.3 was noisy"):
            with self.subTest(line=line):
                self.assertIn("ipv4", rules(line))

    def test_only_the_reduced_version_form_is_skipped(self):
        # Each part pinned: the major version's three digits, and each zero.
        for quad in ("10.0.0.0", "99.0.0.0", "120.1.0.0", "120.0.1.0",
                     "120.0.0.1", "012.0.0.0"):
            with self.subTest(quad=quad):
                self.assertIn("ipv4", rules(f"Chrome/{quad}"))

    def test_only_a_named_browser_is_skipped(self):
        for token in ("Server", "chrome", "CHROME", "MyChrome", "Chromed", "Version",
                      "3Chrome"):
            with self.subTest(token=token):
                self.assertIn("ipv4", rules(f"{token}/120.0.0.0"))

    def test_the_token_must_start_the_word(self):
        for before in ("a/", "host.", "my_", "x-", "scheme:", "a", "9"):
            with self.subTest(before=before):
                self.assertIn("ipv4", rules(f"{before}Chrome/120.0.0.0"))

    def test_the_quad_must_end_the_token(self):
        for after in (".txt", "/path", ":8080", "-x", "|", ">", "}", "=",
                      ".5", "/8"):
            with self.subTest(after=after):
                self.assertIn("ipv4", rules(f"Chrome/120.0.0.0{after}"))

    def test_a_skip_is_counted_and_said(self):
        # UA2: a run that read matches as versions must not print like a run
        # that met none. The zero is printed too.
        tally = ls.Tally()
        ls.scan_text("t", "Chrome/120.0.0.0 then Edg/120.0.0.0\nplain", [],
                     frozenset(), tally)
        self.assertEqual(2, tally.ipv4_browser_versions)
        self.assertIn("2 ipv4 match(es) read as a browser version", tally.summary())
        self.assertIn("0 ipv4 match(es) read as a browser version",
                      ls.Tally().summary())


class AddressSuffixGuard(unittest.TestCase):
    """D4 (ruled 2026-08-04) — abbreviated and bare-word suffixes need at least
    one capitalised word in front of them."""

    def test_bare_abbreviation_does_not_flag(self):
        for line in ("see 3 St for the count", "figure 1 Dr in the paper",
                     "row 2 Ave of the table", "item 4 Pl below"):
            with self.subTest(line=line):
                self.assertNotIn("nz-address", rules(line))

    def test_bare_ordinary_word_suffix_does_not_flag(self):
        for line in ("the 2 Green fields", "5 Way options", "3 Close calls",
                     "12 Hill sections", "7 Place holders"):
            with self.subTest(line=line):
                self.assertNotIn("nz-address", rules(line))

    def test_named_street_still_flags_with_an_abbreviation(self):
        self.assertIn("nz-address", rules("12 Fictional St, Wellington"))

    def test_two_word_street_name_still_flags(self):
        self.assertIn("nz-address", rules("28 Some Other Hill is the place"))

    def test_distinctive_full_word_suffix_keeps_the_permissive_form(self):
        # Not narrowed: these suffixes are distinctive enough on their own.
        self.assertIn("nz-address", rules("742 Terrace was the answer"))
        self.assertIn("nz-address", rules("742 Evergreen Terrace"))


class MacIPv6Dedupe(unittest.TestCase):
    """D5 (ruled 2026-08-04) — one span, one finding. A duplicated finding
    teaches a reader to skim, which is how a real second finding gets missed."""

    def test_mac_reports_once(self):
        self.assertEqual(["mac-address"],
                         [f.rule for f in scan("bssid aa:bb:cc:dd:ee:ff")])

    def test_a_real_ipv6_on_the_same_line_still_reports(self):
        got = [f.rule for f in scan("aa:bb:cc:dd:ee:ff and fd00:1:2:3:4:5")]
        self.assertIn("mac-address", got)
        self.assertIn("ipv6", got)

    def test_disabling_the_shadowing_rule_leaves_no_blind_spot(self):
        # If mac-address is off, the ipv6 rule must step back in rather than
        # the span vanishing from both. Since 115/090 the MAC also reports
        # (the residual the design note names): the span still BLOCKS as ipv6,
        # exactly as before.
        fs = ls.scan_text("t", "bssid aa:bb:cc:dd:ee:ff", [],
                          frozenset({"mac-address"}))
        self.assertEqual({"ipv6"}, blocking(fs))
        self.assertEqual({"mac-address"}, reporting(fs))

    def test_a_reporting_ipv6_is_shadowed_by_any_mac(self):
        # One span, one finding, among report-only rules too.
        for off in (frozenset({"ipv6"}), frozenset({"ipv6", "mac-address"})):
            fs = ls.scan_text("t", "bssid aa:bb:cc:dd:ee:ff", [], off)
            self.assertEqual(["mac-address"], [f.rule for f in fs], off)

    def test_an_exempted_mac_is_not_re_reported_as_ipv6(self):
        # The marker was written for the MAC; the ipv6 rule must not undo it.
        self.assertEqual([], scan("bssid aa:bb:cc:dd:ee:ff  "
                                  "# leakscan:allow: fixture"))


class FinancialIdentifiers(unittest.TestCase):
    """G4 (ruled 2026-08-04) — Luhn-checked cards, mod-97 IBANs, and the NZ
    hyphenated bank-account shape. Bare-digit forms stay key-context-only."""

    # 4111111111111111 is the industry-standard test card; no real number is
    # used anywhere in this suite.
    def test_bare_card_number_flags(self):
        self.assertIn("payment-card", rules("card 4111111111111111 on file"))

    def test_space_grouped_card_flags(self):
        self.assertIn("payment-card", rules("card 4111 1111 1111 1111"))

    def test_hyphen_grouped_card_flags(self):
        self.assertIn("payment-card", rules("card 4111-1111-1111-1111"))

    def test_fifteen_digit_card_flags(self):
        self.assertIn("payment-card", rules("card 378282246310005"))

    def test_failed_luhn_does_not_flag(self):
        self.assertNotIn("payment-card", rules("ref 4111111111111112 here"))

    def test_non_card_digit_run_does_not_flag(self):
        # Passes no check digit, and would be the don't-add list's bare-digit
        # rule if it did.
        self.assertNotIn("payment-card", rules("id 1234567890123456"))

    def test_long_id_with_a_bad_issuer_prefix_does_not_flag(self):
        # Luhn-valid but starts outside the payment-card industry range.
        self.assertNotIn("payment-card", rules("seq 7992739871000019"))

    def test_iban_flags(self):
        self.assertIn("iban", rules("pay to GB82WEST12345698765432 please"))

    def test_iban_with_a_bad_checksum_does_not_flag(self):
        self.assertNotIn("iban", rules("code AB12CDEFGHIJKLMNOPQR here"))

    def test_uppercase_identifier_does_not_flag_as_iban(self):
        self.assertNotIn("iban", rules("const XX99ABCDEFGHIJKLMN = 1"))

    def test_nz_bank_account_flags(self):
        self.assertIn("nz-bank-account", rules("acct 12-3456-7890123-00"))

    def test_nz_bank_account_three_digit_suffix_flags(self):
        self.assertIn("nz-bank-account", rules("acct 12-3456-7890123-000"))

    def test_compact_bank_digits_stay_key_context_only(self):
        # The ruling: the compact form must NOT be a standalone rule.
        found = rules("the number 1234567890123456 appeared")
        self.assertNotIn("nz-bank-account", found)
        self.assertNotIn("pii-key-context", found)
        self.assertIn("pii-key-context", rules("bank_account: 1234567890123456"))

    def test_bare_ird_digits_stay_key_context_only(self):
        self.assertEqual(set(), rules("the number 123456789 appeared"))
        self.assertIn("pii-key-context", rules("ird_number: 123456789"))


class BracketedPhone(unittest.TestCase):
    """G7 (ruled 2026-08-04) — the bracketed area-code form, the one common NZ
    spelling the rule missed."""

    def test_bracketed_landline_flags(self):
        self.assertIn("nz-phone", rules("call (04) 555 1234 today"))

    def test_bracketed_mobile_prefix_flags(self):
        self.assertIn("nz-phone", rules("call (021) 555 1234 today"))

    def test_bracketed_without_a_space_flags(self):
        self.assertIn("nz-phone", rules("call (09)555 1234"))

    def test_unbracketed_forms_still_flag(self):
        for line in ("+64 21 555 1234", "021 555 1234", "09 555 1234"):
            with self.subTest(line=line):
                self.assertIn("nz-phone", rules(f"ring {line} now"))


class PhoneInsideHexDigest(unittest.TestCase):
    """Roadmap 320/470 — a digit run inside a 16+ character hex run is part of
    a digest, not a phone; a phone in prose keeps flagging."""

    SHA = ("e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855")
    # A digest whose interior holds a phone-shaped digit run between hex
    # letters, which the old lookarounds accepted.
    DIGEST = "9f86d081884c7d65" + "a031234567b" + "9a2ce5d1c6e4f0b3"

    def test_digit_run_inside_a_digest_is_not_a_phone(self):
        self.assertNotIn("nz-phone", rules(f'"sha256": "{self.DIGEST}"'))
        self.assertNotIn("nz-phone", rules(f"sha256 {self.DIGEST} done"))

    def test_the_old_behaviour_is_the_regression(self):
        # Without the guard the same line matched; pin that the shape does.
        m = [x for x in ls.STRUCTURAL if x.name == "nz-phone"][0]
        self.assertIsNotNone(m.regex.search(self.DIGEST))

    def test_real_digest_stays_clean(self):
        self.assertNotIn("nz-phone", rules(f"sha256 {self.SHA}"))

    def test_phone_in_prose_still_flags(self):
        self.assertIn("nz-phone", rules("ring 031234567 today"))
        self.assertIn("nz-phone", rules("ring 03 123 4567 today"))
        self.assertIn("nz-phone", rules("ring +64 21 555 1234 today"))

    def test_phone_beside_a_short_hex_word_still_flags(self):
        # `dead` / `beef` are hex words but nowhere near 16 characters.
        self.assertIn("nz-phone", rules("dead 031234567 beef"))
        self.assertIn("nz-phone", rules("id a031234567b is the line"))

    def test_spaced_phone_next_to_a_long_hex_run_still_flags(self):
        self.assertIn("nz-phone", rules(f"{self.SHA} 021 555 1234"))


class PhoneInsideBracketedByteField(unittest.TestCase):
    """Roadmap 320/850 — a device dump prints raw property bytes between angle
    brackets; an even-length run of hex digits and nothing else, wholly inside
    them, is a byte field and not a phone. A bracketed real-shaped number keeps
    flagging."""

    def _phone_matches(self, line):
        rx = [x for x in ls.STRUCTURAL if x.name == "nz-phone"][0].regex
        return rx.search(line) is not None

    def test_the_shape_matched_the_regex_before_the_guard(self):
        # Pin the regression: the bare regex hit these, so the guard is what
        # clears them.
        for line in ("<05000000>", "<031234567a>", "<091234567a>"):
            with self.subTest(line=line):
                self.assertTrue(self._phone_matches(line))

    def test_byte_fields_pass(self):
        for field in ("05000000", "0300000000000000", "091234567a",
                      "031234567a", "0400000000000000ffee"):
            with self.subTest(field=field):
                self.assertNotIn("nz-phone", rules(f"    \"IOCacheLine\" = <{field}>"))
                self.assertNotIn("nz-phone", rules(f"x = <{field}> y"))

    def test_byte_field_with_uppercase_hex_passes(self):
        self.assertNotIn("nz-phone", rules("v = <05000000AB00>"))

    def test_bracketed_real_shaped_numbers_still_flag(self):
        for text in ("<021 555 1234>", "<+64 21 555 1234>", "<09-555-1234>",
                     "<021-555-1234>", "<(04) 555 1234>"):
            with self.subTest(text=text):
                self.assertIn("nz-phone", rules(f"contact {text} today"))

    def test_bracketed_ten_digit_unseparated_mobile_still_flags(self):
        # Ten decimal digits is both a whole number of bytes and the one
        # unseparated NZ mobile length; it is kept as a phone.
        self.assertIn("nz-phone", rules("contact <0215551234> today"))

    def test_a_ten_digit_run_with_hex_beside_it_in_the_brackets_passes(self):
        # 160/1370 YB4, the other direction: only the ten digits as the whole
        # bracket are kept as a phone. With hex letters beside them inside the
        # brackets the run is a longer byte field and passes. Not text anyone
        # writes; pinned so the changelog's sentence has a test each way.
        for field in ("ab0215551234cd", "a0215551234b"):
            with self.subTest(field=field):
                self.assertTrue(self._phone_matches(f"v = <{field}>"))
                self.assertNotIn("nz-phone", rules(f"v = <{field}>"))

    def test_bracketed_odd_length_run_still_flags(self):
        # Nine digits is not whole bytes (a ten-digit run is the other case,
        # pinned above).
        self.assertIn("nz-phone", rules("contact <031234567> today"))

    def test_bracket_must_close_around_the_run(self):
        for line in ("ring <05000000 now", "ring 05000000> now",
                     "ring (05000000) now", "ring [05000000] now",
                     "ring <x05000000> now"):
            with self.subTest(line=line):
                self.assertIn("nz-phone", rules(line))

    def test_extra_text_inside_the_brackets_is_not_a_byte_field(self):
        self.assertIn("nz-phone", rules("ring <tel 05000000> now"))
        self.assertIn("nz-phone", rules("ring <05000000 05000000> now"))
        self.assertIn("nz-phone", rules("ring <05000000,> now"))

    def test_unbracketed_phones_unchanged(self):
        for line in ("ring 031234567 today", "ring 05000000 today",
                     "ring 0215551234 today"):
            with self.subTest(line=line):
                self.assertEqual(self._phone_matches(line),
                                 "nz-phone" in rules(line))


class PathScanning(unittest.TestCase):
    """G2 (ruled 2026-08-04) — the repo-relative PATH runs through the same
    rule set, reported at line 0. Measured cost when proposed: zero findings
    over this repo's 390 tracked paths."""

    def test_a_leak_in_the_file_name_is_found(self):
        fs = ls.scan_path_name("logs/10.1.2.3.txt", [])
        self.assertEqual(["ipv4"], [f.rule for f in fs])

    def test_path_findings_report_at_line_zero(self):
        fs = ls.scan_path_name("notes/a.b@example.com.md", [])
        self.assertEqual([0], [f.line for f in fs])

    def test_ordinary_repo_paths_are_clean(self):
        for rel in ("docs/method/00-APEX.md", "tools/leakscan.py",
                    "docs/sessions/2026-08-03-2050-leakscan-pii-sweep.md",
                    "docs/decisions/0005-make-atelier-public.md",
                    ".github/workflows/floor.yml"):
            with self.subTest(rel=rel):
                self.assertEqual([], ls.scan_path_name(rel, []))

    def test_local_terms_run_over_the_path_too(self):
        terms = [("Acme", re.compile(r"\bAcme\b", re.IGNORECASE))]
        fs = ls.scan_path_name("docs/Acme.md", terms)
        self.assertEqual(["local-term"], [f.rule for f in fs])

    def test_render_names_the_path_rather_than_a_line_number(self):
        out = ls.render_human(ls.scan_path_name("logs/10.1.2.3.txt", []),
                              None, True)
        self.assertIn("in the path name", out)

    def test_whole_tree_scan_reads_the_name_of_a_binary_it_cannot_read(self):
        import shutil, tempfile
        tmp = ls.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        (tmp / "10.1.2.3.bin").write_bytes(b"\x00\x01\x02binary")
        fs = ls.scan_paths([tmp], tmp, [])
        # Since G3 the unread body blocks too (binary-unlisted); the name hit
        # is still reported on its own, at line 0.
        self.assertEqual(["ipv4"], [f.rule for f in fs if f.kind != "binary"])
        self.assertEqual(["binary-unlisted"], [f.rule for f in fs if f.kind == "binary"])


class MalformedScopedMarkers(unittest.TestCase):
    """160/480 AM2 and 160/110 LK1 (the same finding): a scoped marker with a
    broken scope used to back off to the unscoped form and exempt EVERY
    structural rule on its line, including a second leak the author never
    named. Mike, 2026-11-09: "Strict, with a warning period". It exempts
    nothing now (the warning period ended 2026-12-09 and its code is gone). The
    term list was never reachable by an unscoped marker (D1) and still is not."""

    # A line carrying two structural leaks, so a marker that exempts too much
    # is visible: an IPv4 address and an email.
    LEAK = "host 172.16.31.7 mail a.b@example.com  "
    SHAPES = {
        "scope with no reason": "# leakscan:allow:ipv4:",
        "scope with a blank reason": "# leakscan:allow:ipv4: ",
        "space inside a composed scope": "# leakscan:allow:email, ipv4: why",
        "trailing comma": "# leakscan:allow:ipv4,: why",
    }

    def run_quiet(self, text, terms=None):
        with contextlib.redirect_stderr(io.StringIO()) as err:
            return rules(text, terms), err.getvalue()

    def test_both_leaks_still_report(self):
        for name, marker in self.SHAPES.items():
            with self.subTest(shape=name):
                found, _ = self.run_quiet(self.LEAK + marker)
                self.assertEqual({"ipv4", "email"}, found)

    def test_a_well_formed_scoped_marker_is_untouched(self):
        text = self.LEAK + "# leakscan:allow:ipv4: documentation address"
        found, err = self.run_quiet(text)
        self.assertEqual({"email"}, found)
        self.assertEqual("", err)

    def test_a_broken_marker_never_reached_the_term_list(self):
        terms = [("Acme", re.compile(r"\bAcme\b", re.IGNORECASE))]
        found, _ = self.run_quiet("Acme 172.16.31.7  # leakscan:allow:ipv4:")
        self.assertNotIn("local-term", found)      # the helper passes no terms
        found, _ = self.run_quiet("Acme 172.16.31.7  # leakscan:allow:ipv4:", terms)
        self.assertIn("local-term", found)


class TermNormalisation(unittest.TestCase):
    """160/110 LK2: a macron is one code point or a letter plus a combining
    mark. The two print the same, and a term typed one way must catch text
    typed the other. Constructed from code points so this file carries no
    decomposed text of its own."""

    NFC = "M\u0101ori"
    NFD = "Ma\u0304ori"

    def terms(self, spelling, prefix=""):
        with tempfile.TemporaryDirectory() as td:
            f = Path(td) / "terms.txt"
            f.write_text(prefix + spelling + "\n", encoding="utf-8")
            terms, warning = ls.load_local_terms(f)
        self.assertIsNone(warning)
        return terms

    def test_a_composed_term_catches_decomposed_text_and_back(self):
        for term_spelling, text_spelling in ((self.NFC, self.NFD), (self.NFD, self.NFC),
                                             (self.NFC, self.NFC), (self.NFD, self.NFD)):
            with self.subTest(term=ascii(term_spelling), text=ascii(text_spelling)):
                self.assertIn("local-term",
                              rules(f"see {text_spelling} here", self.terms(term_spelling)))

    def test_forms_terms_are_normalised_too(self):
        for text in (self.NFC, self.NFD):
            self.assertIn("local-term", rules(f"a {text.lower()} b",
                                              self.terms(self.NFD, prefix="forms:")))

    def test_a_regex_term_still_matches_what_it_matched_before(self):
        # Verbatim, as ever; plus the line is also tried in NFC, so a pattern
        # typed in the composed form now catches decomposed text.
        composed = [("x", re.compile(self.NFC, re.IGNORECASE))]
        self.assertIn("local-term", rules(f"see {self.NFC} here", composed))
        self.assertIn("local-term", rules(f"see {self.NFD} here", composed))
        decomposed = [("x", re.compile(self.NFD, re.IGNORECASE))]
        self.assertIn("local-term", rules(f"see {self.NFD} here", decomposed))

    def test_ascii_lines_are_returned_untouched(self):
        s = "plain ascii"
        self.assertIs(s, ls._nfc(s))
        self.assertNotIn("local-term", rules("nothing here", self.terms(self.NFC)))


class DerivedFormSeparators(unittest.TestCase):
    """160/110 LK3: a name spread across path components or tagged into an
    email local part evaded even a `forms:` term. The path plane reads
    slash-delimited paths, where `/` between name parts is the usual shape."""

    def forms(self, term):
        return [(term, ls.derived_form_regex(term))]

    def test_slash_and_plus_join_the_words(self):
        for text in ("jane/q/public.md", "docs/jane+q+public", "jane/q.public",
                     "jane-q-public", "jane_q_public"):
            with self.subTest(text=text):
                self.assertIn("local-term", rules(f"see {text} today", self.forms("Jane Q Public")))

    def test_the_path_plane_catches_a_name_split_across_directories(self):
        fs = ls.scan_path_name("people/jane/q/public/notes.md", self.forms("Jane Q Public"))
        self.assertEqual(["local-term"], [f.rule for f in fs])

    def test_boundaries_and_missing_words_still_hold(self):
        self.assertNotIn("local-term", rules("jane/public here", self.forms("Jane Q Public")))
        self.assertNotIn("local-term", rules("a Bartender shift", self.forms("Bart")))


class PathPlaneHonoursNoMarkers(unittest.TestCase):
    """160/110 LK6: the code's docstring and the E7 record say a path has no
    inline marker hatch, but `scan_path_name` reused `scan_text`, so a filename
    that spelt a marker and a reason exempted its own findings."""

    def test_a_filename_that_spells_a_marker_does_not_exempt_itself(self):
        name = "notes/a.b@example.com leakscan:allow: fixture.md"
        self.assertEqual(["email"], [f.rule for f in ls.scan_path_name(name, [])])
        # ... and the same text in a file body still does exempt (the hatch).
        self.assertEqual([], scan("a.b@example.com leakscan:allow: fixture"))

    def test_a_path_matching_a_term_is_not_exempted_by_a_scoped_marker(self):
        terms = [("Acme", re.compile(r"\bAcme\b", re.IGNORECASE))]
        fs = ls.scan_path_name("Acme leakscan:allow:local-term: x.md", terms)
        self.assertEqual(["local-term"], [f.rule for f in fs])


class DerivedTermForms(unittest.TestCase):
    """G6 (ruled 2026-08-04) — OPT-IN derivation of a listed name's slug,
    camel, snake and split forms. A name leaks as a slug far more often than as
    the canonical spaced literal; the sweep probed every derived form and all
    of them passed clean."""

    def forms(self, term):
        return [(term, ls.derived_form_regex(term))]

    def test_derived_forms_match(self):
        terms = self.forms("Jane Q Public")
        for text in ("jane-q-public", "jane_q_public", "jane.q.public",
                     "janeQPublic", "JaneQPublic", "janeqpublic",
                     "Jane  Q  Public", "Jane Q Public"):
            with self.subTest(form=text):
                self.assertIn("local-term", rules(f"see {text} today", terms))

    def test_derivation_still_respects_word_boundaries(self):
        self.assertNotIn("local-term",
                         rules("a Bartender shift", self.forms("Bart")))

    def test_a_different_name_does_not_match(self):
        self.assertNotIn("local-term",
                         rules("jane-public here", self.forms("Jane Q Public")))

    def test_derivation_is_opt_in_not_the_default(self):
        # The plain literal form must be UNCHANGED — an operator who did not
        # ask for derivation does not silently get it.
        plain = [("Jane Q Public",
                  re.compile(r"\bJane Q Public\b", re.IGNORECASE))]
        self.assertNotIn("local-term", rules("jane-q-public", plain))

    def test_forms_prefix_parses_from_a_term_file(self):
        import os, tempfile
        fd, path = tempfile.mkstemp()
        try:
            with os.fdopen(fd, "w") as fh:
                fh.write("# a comment\nforms:Jane Q Public\nPlainName\n")
            terms, warning = ls.load_local_terms(ls.Path(path))
            self.assertIsNone(warning)
            self.assertEqual(2, len(terms))
            self.assertIn("local-term", rules("file jane-q-public.md", terms))
            self.assertNotIn("local-term", rules("plain-name here", terms))
        finally:
            os.remove(path)


class BoundedMemory(unittest.TestCase):
    """020/380 — the same class of defect `020/370` fixed in `secretscan`,
    applied here: peak memory must be bounded by a constant that does not
    grow with the size of the input. Mike's ruling, verbatim: "it should not
    matter how much it scans it should no have this affect."

    Runs the real CLI as a SUBPROCESS via `memprobe.run_and_measure` and
    reads its peak RSS back from the kernel — `tracemalloc` only sees the
    Python heap, not the whole OS process (see `tools/memprobe.py`'s module
    docstring).

    Content is plain filler prose with no leak-shaped substring anywhere
    (no email, no IP, no PII-keyed line), so every run produces zero
    findings — the only thing that differs between a small and a large run
    is how many bytes there are to read."""

    LEAKSCAN = str(TOOLS_DIR / "leakscan.py")
    SMALL_BYTES = 1 * 1024 * 1024
    LARGE_BYTES = 8 * 1024 * 1024
    # Grounded in the FIX's design, not fitted to a measurement
    # (`ground-numeric-limits`): the one piece of per-file state the
    # streaming reader ever buffers is a single window of one physical
    # line, capped at `LINE_WINDOW_BYTES + LINE_WINDOW_OVERLAP` (~4.06 MiB)
    # — see `leakscan._iter_numbered_lines`. Both runs produce zero
    # findings (so `Tally.take_finding_slot`'s cap machinery is inert
    # here too) — growth between them should be close to zero. Allowing 4x
    # that window leaves generous headroom for interpreter/allocator noise
    # while staying far below what a whole-file-buffered implementation
    # shows for this size delta (the pre-fix code measured well over 2x
    # this bound while building the fix — recorded for context, not what
    # set the number).
    GROWTH_BOUND_BYTES = 4 * (ls.LINE_WINDOW_BYTES + ls.LINE_WINDOW_OVERLAP)

    # A present-but-empty terms file keeps the run off any real machine-local
    # term list, so only the structural engine (the thing under test) runs.
    @classmethod
    def setUpClass(cls):
        cls._terms_dir = Path(tempfile.mkdtemp())
        cls.terms_path = cls._terms_dir / "terms.txt"
        cls.terms_path.write_text("")

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls._terms_dir, ignore_errors=True)

    @staticmethod
    def _build(target_bytes: int, path: Path) -> None:
        with open(path, "w") as f:
            written = 0
            i = 0
            while written < target_bytes:
                line = f"this is filler line number {i} — no leak-shaped content here at all\n"
                f.write(line)
                written += len(line)
                i += 1

    def _peak_rss_for(self, size_bytes: int) -> int:
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        self._build(size_bytes, tmp / "data.txt")
        # Safety: a hard kill well short of the 1 GB line 020/370's own
        # incident treats as not to cross, and a 60s ceiling so a
        # regression that reintroduces catastrophic behaviour fails the
        # test instead of hanging CI.
        result = memprobe.run_and_measure(
            [sys.executable, self.LEAKSCAN, "--root", str(tmp), str(tmp),
             "--terms", str(self.terms_path)],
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
            "— memory is scaling with input size again (020/380).")


class ReaderLinear(unittest.TestCase):
    """110/140 — `_iter_numbered_lines` walks an offset instead of re-slicing
    the remaining buffer for every line. Two checks, neither timed (FW11):
    the new reader yields exactly what the old one did across chunk and
    window boundaries, and the characters it copies stay linear in the input.
    """

    @staticmethod
    def _old_reader(path):
        """The pre-110/140 loop, kept here as the oracle: it re-slices the
        buffer per line, which is what 110/140 removed. Since BP2 (160/640)
        it ends a line where the reader does (`ls._LINE_END`, holding a CR
        at a chunk end), so it still checks the offset walk alone."""
        import codecs
        decoder = codecs.getincrementaldecoder("utf-8")(errors="replace")
        lineno = 1
        pending = ""
        with open(path, "rb") as fh:
            first_chunk = True
            while True:
                chunk = fh.read(ls.READ_CHUNK_BYTES)
                if first_chunk:
                    first_chunk = False
                    if ls._looks_binary(chunk):
                        return
                if not chunk:
                    break
                pending += decoder.decode(chunk)
                while True:
                    m = ls._LINE_END.search(pending)
                    if m is None or (m.end() == len(pending)
                                     and m.group() == "\r"):
                        break
                    yield lineno, pending[:m.start()], True
                    pending = pending[m.end():]
                    lineno += 1
                if len(pending) >= ls.LINE_WINDOW_BYTES:
                    yield lineno, pending, False
                    pending = pending[-ls.LINE_WINDOW_OVERLAP:]
            pending += decoder.decode(b"", final=True)
            while True:
                m = ls._LINE_END.search(pending)
                if m is None:
                    break
                yield lineno, pending[:m.start()], True
                pending = pending[m.end():]
                lineno += 1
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
            patcher = mock.patch.object(ls, name, value)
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
                self.assertEqual(list(ls._iter_numbered_lines(p)),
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
            "cr at chunk ends": (b"a" * 59 + b"\r") * 20 + (b"b" * 59 + b"\r\n") * 20,
            "form feed and nel": "x\x0cy\x85z\u2028w\n".encode() * 30,
        }
        pieces = [b"a", b"\n", b"\r\n", b"\r", b"\xc3\xa9", b"\x00", b"\xff", b" "]
        for i in range(25):
            cases["random %d" % i] = b"q" * 64 + b"".join(
                rng.choice(pieces) * rng.randint(1, 120)
                for _ in range(rng.randint(1, 60)))
        for name, data in cases.items():
            with self.subTest(name):
                p = self._write(data)
                self.assertEqual(list(ls._iter_numbered_lines(p)),
                                 list(self._old_reader(p)))

    def test_characters_copied_stay_linear_across_many_chunks(self):
        # 160/660 LN4: the linearity check below reads one file smaller than
        # one read chunk; this one crosses some 1,300 chunks.
        self._small_windows()
        data = b"0123456789abcdef\n" * 5000
        p = self._write(data)
        n, copied = self._copied(ls._iter_numbered_lines, p)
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
        with mock.patch.object(ls.codecs, "getincrementaldecoder",
                               lambda *a, **k: (lambda **kw: self._counting_decoder(counter, real))):
            n = sum(1 for _ in reader(path))
        return n, counter[0]

    def test_characters_copied_are_linear_in_the_input(self):
        # Many short lines per chunk is the shape that was quadratic. Count
        # the characters the reader slices instead of timing it.
        data = b"0123456789abcdef\n" * 20000          # 340 KB, 20k lines
        p = self._write(data)
        n, copied = self._copied(ls._iter_numbered_lines, p)
        self.assertEqual(n, 20000)
        self.assertLessEqual(copied, 3 * len(data),
                             f"reader sliced {copied} characters for "
                             f"{len(data)} of input: not linear (110/140)")
        # The oracle must fail the same bound, or the check proves nothing.
        _, old_copied = self._copied(self._old_reader, p)
        self.assertGreater(old_copied, 10 * len(data))


class GatesAreNecessary(unittest.TestCase):
    """110/130 (lever 4) — each per-rule pre-filter in `ls.GATES` is a cheap
    test that must be NECESSARY for its rule: if the rule's regex matches a
    line, the gate must pass that line. A gate that rejects a line its rule
    would match is a silent false negative in a boundary scanner, so this is
    proven three ways — gate-vs-regex on a corpus that exercises every gated
    rule, gated scan vs the same scan with every gate removed, and the
    structural facts the gates rest on. Every value is synthetic."""

    POSITIVES = (
        "-----BEGIN RSA PRIVATE KEY-----", "key AKIAABCDEFGHIJKLMNOP here",
        "tok eyJhbGciOiJI.eyJzdWIiOiIx.abcdefghij", "mail jane.doe@example.org now",
        "dob = 1984-02-29", "passport_number:\t'AB123456'", "birthDate:1984-02-29",
        "card 4111111111111111 on file", "4111-1111-1111-1111",
        "iban GB82WEST12345698765432 x", "mac aa:bb:cc:dd:ee:ff end",
        "AA-BB-CC-DD-EE-FF", "gateway 172.16.31.7 is the igw",
        "uplink fd00:1234:5678::abcd up", "2001:db8:0:0:0:0:0:1",
        "acct 12-3456-1234567-00 ok", "call 021 123 4567", "(04) 123 4567",
        "+6421 123 4567", "at 12 Cuba Street", "5 Oak Tce", "7a Kent Terrace",
        "loc -41.2865, 174.7762 pin", "ird 123-456-789 x",
        "medication: Foobarol", "home_address = 5-Main-Rd",
        "diagnosis: Foobaritis", "Diagnoses = 'Foo-bar'",
    )
    NOISE = (
        "d", "-", ":", "::", "=", " = ", ": ", "\"", "'", " ", "\t", ".", ",",
        "x", "key ", "1", "12", "123", "1234", "192.0.2.10", "255.255.255.0",
        "a::b", "1:2:3:4", "the", "Street", "Hill", "St", "@", "AKIA", ".eyJ",
        "PRIVATE KEY-----", "leakscan:allow: r", "leakscan:allow:ipv6: r",
        "leakscan:allow:email,mac-address: r", "leakscan:allow",
        "K", "ſ", "İ", "é",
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
        self.assertLessEqual(set(ls.GATES), {p.name for p in ls.ALL_RULES})

    def test_a_rule_that_matches_always_passes_its_gate(self):
        exercised = set()
        for line in self.lines():
            for pat in ls.ALL_RULES:
                gate = ls.GATES.get(pat.name)
                if gate is None or not pat.regex.search(line):
                    continue
                exercised.add(pat.name)
                self.assertTrue(gate(line),
                                f"gate for {pat.name} rejects a line it matches: {line!r}")
        # The corpus must reach every gated rule, or the check is vacuous.
        self.assertEqual(exercised, set(ls.GATES))

    def test_gated_scan_equals_ungated_scan(self):
        from unittest import mock
        import dataclasses
        lines = list(enumerate(self.lines(3000), start=1))
        for disabled in (frozenset(), frozenset({"ipv6"}), frozenset({"mac-address"}),
                         frozenset({"ipv6", "mac-address"}), frozenset({"ipv4", "email"})):
            t_gated = ls.Tally(disabled_rules=tuple(sorted(disabled)))
            gated = ls.scan_lines("p", lines, [], disabled, t_gated)
            # One home for the table (GT3): patching GATES and the memo is
            # enough, `_shadow_spans` and the scan loop both read it.
            with mock.patch.object(ls, "GATES", {}), \
                    mock.patch.object(ls, "_ACTIVE_CACHE", {}):
                t_plain = ls.Tally(disabled_rules=tuple(sorted(disabled)))
                plain = ls.scan_lines("p", lines, [], disabled, t_plain)
            self.assertTrue(plain, "the corpus must produce findings")
            self.assertEqual([dataclasses.asdict(f) for f in gated],
                             [dataclasses.asdict(f) for f in plain], disabled)
            self.assertEqual(t_gated.by_marker, t_plain.by_marker, disabled)

    def test_the_marker_regex_needs_the_marker_literal(self):
        # The `ALLOW_MARKER in line` guard in scan_lines rests on this: the
        # compiled marker pattern cannot match a line without the literal.
        for line in self.lines(2000):
            if ls.ALLOW_RX.search(line):
                self.assertIn(ls.ALLOW_MARKER, line)
        self.assertIsNotNone(ls.ALLOW_RX.search("x leakscan:allow: reason"))

    def test_the_key_context_gate_names_no_key(self):
        # Vocabulary-free by design: a key added to PII_KEY_RX tomorrow needs
        # no edit to the gate. Pin it with every canary shape the suite holds.
        for _label, line in PII_CANARIES:
            self.assertTrue(ls.GATES["pii-key-context"](line), line)

    def test_gates_hold_over_a_corpus_generated_from_the_regexes(self):
        """GT2 (160/720): the hand-kept corpus above covers a rule per RULE.
        This one is built from each gated rule's own regex, one line per
        alternative of every alternation, so a branch added to a rule under
        the same name is exercised the day it is added."""
        for pat in ls.ALL_RULES:
            gate = ls.GATES.get(pat.name)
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
        for pat in ls.ALL_RULES:
            gate = ls.GATES.get(pat.name)
            rx = getattr(pat.regex, "original", pat.regex)
            if gate is None:
                continue
            branches = rxsupport.top_level_branches(rx.pattern)
            if len(branches) < 2:
                continue
            for src in branches:
                brx = re.compile(src, rx.flags)
                got = [t for t in rxsupport.samples(brx) if brx.search(t)]
                with self.subTest(rule=pat.name, branch=src):
                    self.assertTrue(got)
                    self.assertTrue(all(gate(t) for t in got))

    # A rule that is case-insensitive needs a gate that is too. Only these two
    # are, and each gate is flag-aware for a stated reason.
    FLAG_AWARE_GATES = {
        "pii-key-context": "the gate tests the letter-free tail `[:=]\\s*...`",
        "diagnosis-key": "the gate's own regex carries (?i)",
    }

    def test_no_gated_rule_is_case_insensitive_unless_its_gate_is_flag_aware(self):
        """GT2 (b): the premise 'no rule carries (?i)' was a comment. A
        case-insensitive rule paired with a case-sensitive literal gate would
        reject every line differing only in case."""
        for pat in ls.ALL_RULES:
            rx = getattr(pat.regex, "original", pat.regex)
            if pat.gate is not None and rx.flags & re.IGNORECASE:
                self.assertIn(pat.name, self.FLAG_AWARE_GATES,
                              f"{pat.name} is case-insensitive with a gate not "
                              "declared flag-aware")
        for name in self.FLAG_AWARE_GATES:
            rx = getattr(ls.BY_NAME[name].regex, "original", ls.BY_NAME[name].regex)
            self.assertTrue(rx.flags & re.IGNORECASE, f"{name}: stale entry")

    def test_the_gate_is_declared_on_the_rule_and_the_table_is_derived(self):
        """GT3: one home. `GATES` is the rules' own gates, and the scan loop
        and the shadow spans both read it."""
        self.assertEqual(ls.GATES, {p.name: p.gate for p in ls.ALL_RULES
                                    if p.gate is not None})
        self.assertFalse(hasattr(ls, "_GATED"))
        from unittest import mock
        marker = lambda ln: False   # noqa: E731
        with mock.patch.object(ls, "GATES", {**ls.GATES, "mac-address": marker}), \
                mock.patch.object(ls, "_ACTIVE_CACHE", {}):
            active = {p.name: g for p, g, _b in ls._active_rules(frozenset())}
            self.assertIs(marker, active["mac-address"])
            # ipv6 is shadowed by mac-address; with the shadower's gate failing
            # it casts no span, and the same patched table decides that.
            self.assertEqual({}, ls._shadow_spans("aa:bb:cc:dd:ee:ff", frozenset()))

    def test_gates_leave_the_term_list_alone(self):
        # The gates guard STRUCTURAL rules only; a line no gate passes still
        # reaches the machine-local terms (D1).
        term = ("zzzterm", re.compile(r"\bzzzterm\b", re.IGNORECASE))
        fs = ls.scan_text("t", "plain words and zzzterm", [term])
        self.assertEqual([f.rule for f in fs], ["local-term"])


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
    BAD = "-----BEGIN " + "RSA PRIVATE KEY-----"

    def setUp(self):
        self.repo = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.repo, ignore_errors=True)
        subprocess.run(["git", "-C", str(self.repo), "init", "-q"], check=True)
        empty = self.repo / "no-terms.txt"      # untracked; never staged
        empty.write_text("")
        env = unittest.mock.patch.dict(
            os.environ, {"ATELIER_LEAKSCAN_TERMS": str(empty)})
        env.start()
        self.addCleanup(env.stop)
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
            code = ls.main(["--staged", "--root", str(self.repo), *paths])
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
# G3 — binary media (Mike ruled BLOCKING 2026-08-04, funded 2026-08-09).
# Every fixture image is built here from bytes; every digest is computed at
# run time, so no literal hash sits in the file for secretscan to weigh.
# ===========================================================================
import hashlib as _hashlib  # noqa: E402
import struct as _struct  # noqa: E402
import subprocess as _subprocess  # noqa: E402
import zlib as _zlib  # noqa: E402
import datetime as _dt  # noqa: E402

# A fixed UTC day for the tests that print or stage a who/when stub. No dated
# window is left in leakscan's gate (010/190 and 115/490 removed them), so the
# day changes no result; it only keeps the stubs' text stable.
_CUTOFF = _dt.date(2026, 11, 18)


@contextlib.contextmanager
def _chdir(path):
    """`contextlib.chdir` is 3.11+; the suite runs on the 3.9 a stock macOS
    carries too (160/950 QS9)."""
    old = os.getcwd()
    os.chdir(path)
    try:
        yield
    finally:
        os.chdir(old)


def _on(day):
    """Run as if the UTC date were `day` — the only way to move the dated windows."""
    return unittest.mock.patch.object(ls, "_utc_today", return_value=day)


def _chunk(ctype, data):
    return (_struct.pack(">I", len(data)) + ctype + data
            + _struct.pack(">I", _zlib.crc32(ctype + data)))


def _png(*chunks):
    return (b"\x89PNG\r\n\x1a\n" + _chunk(b"IHDR", bytes(13))
            + b"".join(_chunk(t, d) for t, d in chunks) + _chunk(b"IEND", b""))


def _jpeg(*segments):
    body = b"".join(b"\xff" + bytes([m]) + _struct.pack(">H", len(d) + 2) + d
                    for m, d in segments)
    return b"\xff\xd8" + body + b"\xff\xda\x00\x02" + b"\x00" * 8 + b"\xff\xd9"


def _webp(*chunks):
    body = b"WEBP" + b"".join(c + _struct.pack("<I", len(d)) + d + (b"\x00" if len(d) % 2 else b"")
                              for c, d in chunks)
    return b"RIFF" + _struct.pack("<I", len(body)) + body


_STUB_RX = re.compile(r"  # by=\S+ session=\S+ on=\d{4}-\d{2}-\d{2}$")


def _bare(text):
    """A `--binary-entries` listing without the who/when stub each line carries
    (160/980 GM5), for the tests that are about WHICH lines print."""
    return "\n".join(_STUB_RX.sub("", ln) for ln in text.splitlines())


def _sha(data, n=64):
    return _hashlib.sha256(data).hexdigest()[:n]


class _TreeCase(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        self.terms = self.tmp.parent / f"{self.tmp.name}-terms.txt"
        self.terms.write_text("")
        self.addCleanup(self.terms.unlink)

    def put(self, rel, data):
        p = self.tmp / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(data, bytes):
            p.write_bytes(data)
        else:
            p.write_text(data)
        return data

    def manifest(self, text):
        self.put(ls.BINARY_MANIFEST, text)

    def scan(self, tally=None, paths=None):
        return ls.scan_paths(paths or [self.tmp], self.tmp, [], frozenset(), tally)

    def rules(self, **kw):
        return sorted(f.rule for f in self.scan(**kw))


class BinaryGateCore(_TreeCase):
    """The ruling's core: an unread binary BLOCKS until a reasoned, hash-bound
    entry accepts these exact bytes — and only these."""

    BLOB = b"\x00\x01\x02 opaque body"

    def test_an_unlisted_binary_blocks(self):
        self.put("assets/blob.bin", self.BLOB)
        fs = self.scan()
        self.assertEqual(["binary-unlisted"], [f.rule for f in fs])
        self.assertEqual(("assets/blob.bin", 0, "binary"), (fs[0].path, fs[0].line, fs[0].where))

    def test_a_listed_binary_with_matching_hash_passes_and_is_counted(self):
        self.put("assets/blob.bin", self.BLOB)
        self.manifest(f"# fixture body, reviewed\n{_sha(self.BLOB)}  assets/blob.bin\n")
        tally = ls.Tally()
        self.assertEqual([], self.scan(tally=tally))
        self.assertEqual(1, tally.binaries_by_manifest)
        self.assertIn(f"1 binary file(s) by {ls.BINARY_MANIFEST}", tally.summary())

    def test_full_digest_and_sha256sum_binary_mode_both_parse(self):
        self.put("a.bin", self.BLOB)
        self.manifest(f"{_sha(self.BLOB, 64)} *a.bin  # reviewed fixture\n")
        self.assertEqual([], self.scan())

    def test_a_changed_binary_blocks_again(self):
        self.put("a.bin", self.BLOB)
        self.manifest(f"{_sha(self.BLOB)}  a.bin  # reviewed fixture\n")
        self.put("a.bin", self.BLOB + b" edited")
        fs = self.scan()
        self.assertEqual(["binary-changed"], [f.rule for f in fs])
        self.assertIn("line 1", fs[0].excerpt)

    def test_a_reasonless_entry_is_a_config_error(self):
        self.put("a.bin", self.BLOB)
        self.manifest(f"{_sha(self.BLOB)}  a.bin\n")
        with self.assertRaises(ls.BinaryManifestError) as cm:
            self.scan()
        self.assertIn("no stated reason", str(cm.exception))
        rc = ls.main(["--root", str(self.tmp), str(self.tmp), "--terms", str(self.terms)])
        self.assertEqual(2, rc)

    def test_malformed_entries_are_config_errors_reported_together(self):
        self.manifest("# reasons for all\n"
                      "abc123  short-digest.bin\n"
                      f"{_sha(self.BLOB)}:everything  a.bin\n"
                      f"{_sha(self.BLOB)}  b.bin\n"
                      f"{_sha(self.BLOB)}  b.bin\n")
        with self.assertRaises(ls.BinaryManifestError) as cm:
            ls.load_binary_manifest(self.tmp)
        msg = str(cm.exception)
        self.assertIn("3 problem(s)", msg)
        self.assertIn("unknown metadata set everything", msg)
        self.assertIn("already listed at line 4", msg)

    def test_a_text_file_is_unaffected(self):
        self.put("notes.md", "plain prose, nothing binary\n")
        tally = ls.Tally()
        self.assertEqual([], self.scan(tally=tally))
        self.assertEqual((0, 0), (tally.binaries_by_manifest, tally.binaries_untracked))

    def test_an_ignore_glob_does_not_skip_the_gate_for_a_binary(self):
        # 160/980 GM9, Mike's answer 2026-11-08: the gate runs BEFORE the ignore
        # file for a binary. A glob is path-wide and blind to content, so a
        # reasoned glob over an image directory would pass every present and
        # future image unread; it cannot be the hatch.
        self.put("vendor/font.woff", self.BLOB)
        self.put(".leakscanignore", "vendor/  # third-party fonts, not ours\n")
        tally = ls.Tally()
        self.assertEqual(["binary-unlisted"], [f.rule for f in self.scan(tally=tally)])
        self.assertEqual(0, tally.files_by_glob)
        # ...and the hash-bound entry is what passes it, glob or no glob.
        self.manifest(f"{_sha(self.BLOB)}  vendor/font.woff  # vendored font, looked at\n")
        tally = ls.Tally()
        self.assertEqual([], self.scan(tally=tally))
        self.assertEqual(1, tally.binaries_by_manifest)

    def test_the_listing_names_a_glob_ignored_tracked_binary(self):
        # 160/1080 WM4: the claim that `--binary-entries` lists a binary under
        # a glob had no test; a listing that went back to skipping ignored
        # files would have left the suite green.
        self.put("vendor/font.woff", self.BLOB)
        self.put(".leakscanignore", "vendor/  # third-party fonts, not ours\n")
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(0, ls.main(["--root", str(self.tmp), "--binary-entries"]))
        self.assertIn(f"{_sha(self.BLOB)}  vendor/font.woff", _bare(out.getvalue()))

    def test_an_ignore_glob_still_exempts_text_and_is_counted(self):
        self.put("vendor/readme.txt", "plain text, third party\n")
        self.put("vendor/a.bin", b"\x00ignored but gated")
        self.put(".leakscanignore", "vendor/  # third-party files, not ours\n")
        tally = ls.Tally()
        self.assertEqual(["binary-unlisted"], [f.rule for f in self.scan(tally=tally)])
        self.assertEqual(1, tally.files_by_glob)       # the text file only

    def test_an_entry_for_a_glob_ignored_file_that_is_gone_is_stale(self):
        self.put(".leakscanignore", "vendor/  # third-party files, not ours\n")
        self.manifest(f"{_sha(self.BLOB)}  vendor/gone.woff  # was vendored\n")
        self.assertEqual(["binary-stale-entry"], self.rules())

    def test_disable_cannot_switch_the_gate_off(self):
        # No quiet hatch: binary rules are not structural rules.
        rc = ls.main(["--root", str(self.tmp), str(self.tmp), "--terms", str(self.terms),
                      "--disable", "binary-unlisted"])
        self.assertEqual(2, rc)


class BinaryWholeDigest(_TreeCase):
    """350/020 item 1: an entry is the whole SHA-256. An old short one is
    still read, with a warning and an end date, and accepts nothing after it."""

    BLOB = b"\x00\x01\x02 whole digest body"
    BEFORE = ls.SHORT_DIGEST_UNTIL - datetime.timedelta(days=1)
    ON = ls.SHORT_DIGEST_UNTIL

    def _scan_on(self, day, tally=None):
        with unittest.mock.patch.object(ls, "_utc_today", return_value=day):
            return self.scan(tally=tally)

    def test_the_listing_prints_and_compares_the_whole_digest(self):
        self.put("a.bin", self.BLOB)
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(0, ls.main(["--root", str(self.tmp), "--binary-entries"]))
        full = _hashlib.sha256(self.BLOB).hexdigest()
        self.assertEqual(64, len(full))
        self.assertIn(f"{full}  a.bin", _bare(out.getvalue()))

    def test_a_finding_names_the_whole_digest(self):
        self.put("a.bin", self.BLOB)
        fs = self.scan()
        self.assertEqual(["binary-unlisted"], [f.rule for f in fs])
        self.assertIn(_hashlib.sha256(self.BLOB).hexdigest(), fs[0].excerpt)

    def test_a_whole_digest_entry_accepts_only_those_bytes(self):
        self.put("a.bin", self.BLOB)
        d = _hashlib.sha256(self.BLOB).hexdigest()
        self.manifest(f"{d}  a.bin  # reviewed fixture\n")
        tally = ls.Tally()
        self.assertEqual([], self._scan_on(self.ON, tally))
        self.assertEqual([], tally.short_digest_warnings)
        # a digest that shares only the first 16 characters is another file
        forged = d[:16] + "0" * 48
        self.assertFalse(ls.BinaryEntry("a.bin", d, "r", 1).matches(forged))
        self.assertTrue(ls.BinaryEntry("a.bin", d, "r", 1).matches(d))

    def test_a_short_entry_still_accepts_before_the_end_date_and_warns(self):
        self.put("a.bin", self.BLOB)
        d = _hashlib.sha256(self.BLOB).hexdigest()
        self.manifest(f"# fixture\n{d[:16]}  a.bin\n")
        tally = ls.Tally()
        self.assertEqual([], self._scan_on(self.BEFORE, tally))
        self.assertEqual([ls.SHORT_DIGEST_RULE],
                         [f.rule for f in tally.short_digest_warnings])
        w = tally.short_digest_warnings[0]
        self.assertEqual(2, w.line)
        self.assertIn(d, w.excerpt)           # the whole digest to paste
        self.assertIn("1 manifest line(s) with a short digest warned", tally.summary())
        text = "\n".join(ls.render_short_digests(tally.short_digest_warnings))
        self.assertIn(ls.SHORT_DIGEST_UNTIL.isoformat(), text)
        self.assertIn(f"{ls.BINARY_MANIFEST}:2", text)

    def test_a_short_entry_accepts_nothing_on_the_end_date(self):
        self.put("a.bin", self.BLOB)
        d = _hashlib.sha256(self.BLOB).hexdigest()
        self.manifest(f"# fixture\n{d[:16]}  a.bin\n")
        fs = self._scan_on(self.ON)
        self.assertEqual(["binary-changed"], [f.rule for f in fs])
        self.assertIn(d, fs[0].excerpt)
        self.assertIn(ls.SHORT_DIGEST_UNTIL.isoformat(), fs[0].excerpt)
        self.assertIn("line 2", fs[0].excerpt)

    def test_a_whole_digest_entry_still_passes_after_the_end_date(self):
        # the control: only the short form ends
        self.put("a.bin", self.BLOB)
        d = _hashlib.sha256(self.BLOB).hexdigest()
        self.manifest(f"# fixture\n{d}  a.bin\n")
        self.assertEqual([], self._scan_on(self.ON + datetime.timedelta(days=400)))

    def test_a_changed_file_under_a_short_entry_is_still_plain_changed(self):
        self.put("a.bin", self.BLOB)
        d = _hashlib.sha256(self.BLOB).hexdigest()
        self.manifest(f"# fixture\n{d[:16]}  a.bin\n")
        self.put("a.bin", self.BLOB + b" edited")
        fs = self._scan_on(self.BEFORE)
        self.assertEqual(["binary-changed"], [f.rule for f in fs])
        self.assertNotIn("stopped being accepted", fs[0].excerpt)

    def test_the_rename_hint_works_for_a_short_and_a_whole_entry(self):
        d = _hashlib.sha256(self.BLOB).hexdigest()
        for listed in (d, d[:16]):
            with self.subTest(len(listed)):
                self.manifest(f"# fixture\n{listed}  old.bin\n")
                self.put("new.bin", self.BLOB)
                (self.tmp / "old.bin").unlink(missing_ok=True)
                fs = [f for f in self._scan_on(self.BEFORE) if f.path == "new.bin"]
                self.assertEqual(["binary-unlisted"], [f.rule for f in fs])
                self.assertIn("same bytes as the entry for old.bin", fs[0].excerpt)

    def test_json_reports_the_short_digest_warning_and_its_date(self):
        self.put("a.bin", self.BLOB)
        d = _hashlib.sha256(self.BLOB).hexdigest()
        self.manifest(f"# fixture\n{d[:16]}  a.bin\n")
        out = io.StringIO()
        with contextlib.redirect_stdout(out), \
                unittest.mock.patch.object(ls, "_utc_today", return_value=self.BEFORE):
            rc = ls.main(["--root", str(self.tmp), "--json", str(self.tmp)])
        self.assertEqual(0, rc)
        data = json.loads(out.getvalue())
        self.assertEqual(ls.SHORT_DIGEST_UNTIL.isoformat(),
                         data["binary_short_digests"]["until"])
        self.assertEqual(1, len(data["binary_short_digests"]["warnings"]))


class BinaryStaleEntries(_TreeCase):
    BLOB = b"\x00stale fixture"

    def test_an_entry_for_a_missing_file_blocks(self):
        self.manifest(f"{_sha(self.BLOB)}  gone.bin  # was a fixture\n")
        fs = self.scan()
        self.assertEqual(["binary-stale-entry"], [f.rule for f in fs])
        self.assertEqual((ls.BINARY_MANIFEST, 1), (fs[0].path, fs[0].line))
        self.assertIn("no such file", fs[0].excerpt)

    def test_an_entry_for_a_text_file_is_stale(self):
        self.put("doc.md", "text\n")
        self.manifest(f"{_sha(b'text')}  doc.md  # mistaken entry\n")
        fs = self.scan()
        self.assertEqual(["binary-stale-entry"], [f.rule for f in fs])
        self.assertIn("read as text", fs[0].excerpt)

    def test_staleness_is_judged_only_inside_the_scanned_paths(self):
        self.put("sub/ok.md", "text\n")
        self.manifest(f"{_sha(self.BLOB)}  elsewhere/gone.bin  # was a fixture\n")
        self.assertEqual([], self.scan(paths=[self.tmp / "sub"]))

    def test_a_renamed_binary_names_its_old_entry(self):
        self.put("new/name.bin", self.BLOB)
        self.manifest(f"{_sha(self.BLOB)}  old/name.bin  # reviewed fixture\n")
        fs = sorted(self.scan(), key=lambda f: f.rule)
        self.assertEqual(["binary-stale-entry", "binary-unlisted"], [f.rule for f in fs])
        self.assertIn("same bytes as the entry for old/name.bin", fs[1].excerpt)


class BinaryMetadata(_TreeCase):
    """Every metadata set present blocks until its own reasoned line keeps it
    (Mike, 2026-10-18: "only keep the metadata it has a need for"); text
    sets are scanned whether or not they are kept."""

    def _listed(self, rel, data, *sets):
        self.put(rel, data)
        d = _sha(data)
        self.manifest(f"{d}  {rel}  # synthetic test image, reviewed\n"
                      + "".join(f"{d}:{s}  {rel}  # test needs the {s} set\n"
                                for s in sets))

    def test_png_exif_blocks_even_when_the_pixels_are_listed(self):
        self._listed("i.png", _png((b"eXIf", b"MM\x00\x2a\x00\x00\x00\x08")))
        fs = self.scan()
        self.assertEqual(["binary-metadata"], [f.rule for f in fs])
        self.assertIn("eXIf", fs[0].excerpt)

    def test_a_line_keeping_the_set_accepts_it(self):
        self._listed("i.png", _png((b"eXIf", b"MM\x00\x2a")), "exif:unknown")
        self.assertEqual([], self.scan())

    def test_an_unlisted_metadata_image_reports_both(self):
        self.put("i.png", _png((b"eXIf", b"MM\x00\x2a")))
        self.assertEqual(["binary-metadata", "binary-unlisted"], self.rules())

    def test_png_text_metadata_is_scanned_and_markers_inside_are_ignored(self):
        data = _png((b"tEXt", b"Author\x00a.b@example.com  # leakscan:allow: hidden"))
        self._listed("i.png", data, "png-text:Author")
        fs = self.scan()
        self.assertEqual(["email"], [f.rule for f in fs])
        self.assertEqual("metadata PNG tEXt 'Author'", fs[0].where)

    def test_harmless_text_metadata_passes_only_once_its_set_is_kept(self):
        data = _png((b"tEXt", b"Software\x00www.inkscape.org"))
        self._listed("i.png", data)
        fs = self.scan()
        self.assertEqual(["binary-metadata"], [f.rule for f in fs])
        self.assertTrue(fs[0].excerpt.startswith("png-text:"), fs[0].excerpt)
        self._listed("i.png", data, "png-text:Software")
        self.assertEqual([], self.scan())

    def test_compressed_text_chunks_are_inflated_and_scanned(self):
        z = _png((b"zTXt", b"Comment\x00\x00" + _zlib.compress(b"call a.b@example.com")))
        self._listed("z.png", z, "png-text:Comment")
        self.assertEqual(["email"], self.rules())
        itxt = (b"XML:com.adobe.xmp\x00\x01\x00\x00\x00"
                + _zlib.compress(b"<dc:creator>a.b@example.com</dc:creator>"))
        self.put("z.png", b"plain text now\n")
        self._listed("x.png", _png((b"iTXt", itxt)), "xmp:unknown")
        self.assertEqual(["email"], self.rules())

    def test_a_decompression_bomb_reads_as_opaque(self):
        bomb = _png((b"zTXt", b"Comment\x00\x00"
                     + _zlib.compress(b"A" * (ls.META_SEGMENT_CAP + 10))))
        self._listed("b.png", bomb)
        self.assertEqual(["binary-metadata"], self.rules())

    def test_imagemagick_raw_profile_is_opaque(self):
        self._listed("r.png", _png((b"zTXt", b"Raw profile type exif\x00\x00"
                                    + _zlib.compress(b"\nexif\n  20\n4d4d002a"))))
        self.assertEqual(["binary-metadata"], self.rules())

    def test_a_png_that_cannot_be_walked_fails_closed(self):
        truncated = _png()[:-12] + b"\x00\x00\x10\x00tEXt"  # no IEND; chunk overruns
        self._listed("t.png", truncated)
        self.assertEqual(["binary-metadata"], self.rules())

    def test_jpeg_exif_blocks(self):
        self._listed("e.jpg", _jpeg((0xE0, b"JFIF\x00\x01\x01"), (0xE1, b"Exif\x00\x00MM")))
        self.assertEqual(["binary-metadata"], self.rules())

    def test_jpeg_iptc_blocks(self):
        self._listed("p.jpg", _jpeg((0xED, b"Photoshop 3.0\x008BIM")))
        self.assertEqual(["binary-metadata"], self.rules())

    def test_jpeg_xmp_and_comments_are_read(self):
        self._listed("x.jpg", _jpeg((0xE1, b"http://ns.adobe.com/xap/1.0/\x00<x>a.b@example.com</x>"),
                                    (0xFE, b"plain comment")), "xmp:unknown", "jpeg-comment")
        self.assertEqual(["email"], self.rules())

    def test_jpeg_without_metadata_needs_only_its_entry(self):
        self._listed("c.jpg", _jpeg((0xE0, b"JFIF\x00\x01\x01")))
        self.assertEqual([], self.scan())

    def test_webp_exif_blocks(self):
        self._listed("e.webp", _webp((b"VP8 ", b"\x00" * 10), (b"EXIF", b"MM\x00\x2a")))
        self.assertEqual(["binary-metadata"], self.rules())

    def test_webp_xmp_is_read(self):
        self._listed("x.webp", _webp((b"VP8 ", b"\x00" * 10), (b"XMP ", b"<x>a.b@example.com</x>")),
                     "xmp:unknown")
        self.assertEqual(["email"], self.rules())

    def test_inspect_media_ignores_other_formats(self):
        import io
        self.assertEqual((None, [], []), ls.inspect_media(io.BytesIO(b"GIF89a\x00\x00")))


def _tiff(ifd0=(), exif=(), gps=(), little=False, raw_ptr=None):
    """A synthetic TIFF/Exif block (the part after `Exif\\0\\0`): one IFD0 of
    `ifd0` tag numbers, plus an Exif IFD and a GPS IFD when given. Values are
    zero: only tag numbers are read."""
    e = "<" if little else ">"

    def ifd(tags, ptrs):
        entries = [(t, 0) for t in tags] + ptrs
        return (_struct.pack(e + "H", len(entries))
                + b"".join(_struct.pack(e + "HHII", t, 2, 1, v) for t, v in entries)
                + _struct.pack(e + "I", 0))

    sizes = [2 + 12 * (len(ifd0) + bool(exif) + bool(gps)) + 4,
             2 + 12 * len(exif) + 4, 2 + 12 * len(gps) + 4]
    at_exif = 8 + sizes[0]
    at_gps = at_exif + (sizes[1] if exif else 0)
    ptrs = ([(0x8769, at_exif)] if exif else []) + ([(0x8825, at_gps)] if gps else [])
    body = ifd(ifd0, ptrs) + (ifd(exif, []) if exif else b"") + (ifd(gps, []) if gps else b"")
    return (b"II*\x00" if little else b"MM\x00*") + _struct.pack(e + "I", 8) + body


MAKE, MODEL, SOFTWARE = 0x010F, 0x0110, 0x0131
LENS_MODEL, DATE_ORIG = 0xA434, 0x9003
GPS_LAT, GPS_LON = 0x0002, 0x0004


class ExifFieldParsing(unittest.TestCase):
    """020/450 — Exif and GPS tags read by NAME, tag numbers only, bounded."""

    def test_fields_are_named_from_each_ifd(self):
        blob = _tiff(ifd0=[MAKE, MODEL], exif=[LENS_MODEL, DATE_ORIG],
                     gps=[GPS_LAT, GPS_LON])
        self.assertEqual(
            ["exif:DateTimeOriginal", "exif:LensModel", "exif:Make", "exif:Model",
             "gps:GPSLatitude", "gps:GPSLongitude"], ls.exif_fields(blob))

    def test_either_byte_order_and_the_exif_prefix_read_alike(self):
        a = _tiff(ifd0=[MODEL], gps=[GPS_LAT])
        b = _tiff(ifd0=[MODEL], gps=[GPS_LAT], little=True)
        self.assertEqual(ls.exif_fields(a), ls.exif_fields(b))
        self.assertEqual(ls.exif_fields(a), ls.exif_fields(b"Exif\x00\x00" + a))

    def test_gps_tag_numbers_do_not_borrow_the_exif_names(self):
        # Tag 0x0002 is InteroperabilityVersion in an Exif IFD, GPSLatitude
        # in the GPS one: the IFD decides the name.
        self.assertEqual(["exif:InteroperabilityVersion"],
                         ls.exif_fields(_tiff(ifd0=[0x0002])))
        self.assertEqual(["gps:GPSLatitude"], ls.exif_fields(_tiff(gps=[0x0002])))

    def test_an_unnamed_tag_is_reported_by_its_number(self):
        self.assertEqual(["exif:0x9999"], ls.exif_fields(_tiff(ifd0=[0x9999])))
        self.assertEqual(["gps:0x0040"], ls.exif_fields(_tiff(gps=[0x0040])))

    def test_an_empty_block_has_no_fields(self):
        self.assertEqual([], ls.exif_fields(_tiff()))

    def test_what_cannot_be_walked_is_unknown(self):
        good = _tiff(ifd0=[MAKE, MODEL])
        for name, blob in (("empty", b""), ("short", b"MM\x00\x2a"),
                           ("bad magic", b"MM\x00\x2b" + good[4:]),
                           ("bad order", b"XX" + good[2:]),
                           ("ifd offset past the end", good[:4] + b"\x00\x00\xff\xff"),
                           ("truncated entries", good[:20])):
            with self.subTest(name):
                self.assertIn("exif:unknown", ls.exif_fields(blob))

    def test_a_truncated_block_still_names_what_it_did_hold(self):
        good = _tiff(ifd0=[MAKE, MODEL, SOFTWARE])
        got = ls.exif_fields(good[:8 + 2 + 12 * 2])    # two whole entries
        self.assertIn("exif:Make", got)
        self.assertIn("exif:unknown", got)

    def test_a_pointer_loop_terminates_and_is_not_an_error(self):
        # IFD0's Exif pointer points back at IFD0.
        blob = (b"MM\x00*" + _struct.pack(">I", 8) + _struct.pack(">H", 2)
                + _struct.pack(">HHII", MODEL, 2, 1, 0)
                + _struct.pack(">HHII", 0x8769, 4, 1, 8) + _struct.pack(">I", 0))
        self.assertEqual(["exif:Model"], ls.exif_fields(blob))

    def test_a_chain_longer_than_the_cap_fails_closed(self):
        # IFD1, IFD2, ... each pointing at the next: past 16 IFDs it is unknown.
        n = ls._EXIF_MAX_IFDS + 4
        size = 2 + 4
        blob = b"MM\x00*" + _struct.pack(">I", 8)
        for i in range(n):
            nxt = 8 + size * (i + 1) if i + 1 < n else 0
            blob += _struct.pack(">H", 0) + _struct.pack(">I", nxt)
        self.assertIn("exif:unknown", ls.exif_fields(blob))

    def test_a_huge_declared_count_is_bounded_not_allocated(self):
        blob = b"MM\x00*" + _struct.pack(">I", 8) + _struct.pack(">H", 0xFFFF)
        self.assertEqual(["exif:unknown"], ls.exif_fields(blob))

    def test_every_table_name_is_valid_where_it_is_used(self):
        for name in ("Model", "LensModel", "unknown", "0x9999"):
            self.assertTrue(ls.field_valid("exif", name), name)
        for name in ("GPSLatitude", "0x0040"):
            self.assertTrue(ls.field_valid("gps", name), name)
        for fs, name in (("exif", "model"), ("exif", "GPSLatitude"), ("gps", "Model"),
                         ("gps", "unknown"), ("iptc", "Model"), ("exif", "0x99")):
            self.assertFalse(ls.field_valid(fs, name), (fs, name))


class BinaryFieldLevel(_TreeCase):
    """020/450 — an entry names the Exif/GPS fields it keeps, under one
    reason; any field present and not named blocks, naming it."""

    def setUp(self):
        super().setUp()
        self.blob = _tiff(ifd0=[MAKE, MODEL], exif=[LENS_MODEL],
                          gps=[GPS_LAT, GPS_LON])
        self.png = _png((b"eXIf", self.blob))

    def keep(self, data, *scopes, rel="p.png"):
        self.put(rel, data)
        d = _sha(data)
        self.manifest(f"{d}  {rel}  # synthetic photo, reviewed\n"
                      + "".join(f"{d}:{s}  {rel}  # test needs {s}\n" for s in scopes))

    def test_every_unkept_field_is_named_in_the_block(self):
        self.keep(self.png)
        fs = self.scan()
        self.assertEqual(["binary-metadata"], [f.rule for f in fs])
        for k in ("exif:Make", "exif:Model", "exif:LensModel",
                  "gps:GPSLatitude", "gps:GPSLongitude"):
            self.assertIn(k, fs[0].excerpt)

    def test_the_camera_model_kept_blocks_the_gps_beside_it(self):
        self.keep(self.png, "exif:Make,Model,LensModel")
        fs = self.scan()
        self.assertEqual(["binary-metadata"], [f.rule for f in fs])
        self.assertIn("gps:GPSLatitude", fs[0].excerpt)
        self.assertIn("gps:GPSLongitude", fs[0].excerpt)
        self.assertNotIn("exif:Model", fs[0].excerpt)

    def test_naming_every_field_accepts_the_photo(self):
        self.keep(self.png, "exif:Make,Model,LensModel,gps:GPSLatitude,GPSLongitude")
        tally = ls.Tally()
        self.assertEqual([], self.scan(tally=tally))
        self.assertEqual(1, tally.binaries_by_manifest)

    def test_fields_may_sit_on_separate_lines_with_their_own_reasons(self):
        self.keep(self.png, "exif:Make,Model,LensModel", "gps:GPSLatitude,GPSLongitude")
        self.assertEqual([], self.scan())

    def test_one_missing_field_is_the_only_one_named(self):
        self.keep(self.png, "exif:Make,Model,LensModel,gps:GPSLatitude")
        fs = self.scan()
        self.assertEqual(1, len(fs))
        self.assertIn("gps:GPSLongitude", fs[0].excerpt)
        self.assertNotIn("GPSLatitude", fs[0].excerpt)

    def test_a_field_the_file_lacks_is_a_stale_line(self):
        self.keep(self.png, "exif:Make,Model,LensModel,gps:GPSLatitude,GPSLongitude",
                  "exif:Software")
        fs = self.scan()
        self.assertEqual(["binary-stale-entry"], [f.rule for f in fs])
        self.assertIn("keeps exif:Software, which these bytes do not carry", fs[0].excerpt)

    def test_an_unnamed_tag_blocks_until_kept_by_number(self):
        data = _png((b"eXIf", _tiff(ifd0=[MODEL, 0x9999])))
        self.keep(data, "exif:Model")
        fs = self.scan()
        self.assertIn("exif:0x9999", fs[0].excerpt)
        self.keep(data, "exif:Model,0x9999")
        self.assertEqual([], self.scan())

    def test_an_undecodable_exif_blocks_as_unknown_until_named(self):
        data = _png((b"eXIf", b"MM\x00\x2a\x00\x00"))
        self.keep(data)
        self.assertIn("exif:unknown", self.scan()[0].excerpt)
        self.keep(data, "exif:unknown")
        self.assertEqual([], self.scan())

    def test_a_set_with_no_fields_needs_no_line(self):
        self.keep(_png((b"eXIf", _tiff())))
        self.assertEqual([], self.scan())

    def test_the_same_fields_in_jpeg_and_webp_and_a_raw_profile(self):
        raw = ("\nexif\n  %d\n" % len(self.blob)) + self.blob.hex()
        for rel, data in (
                ("p.jpg", _jpeg((0xE1, b"Exif\x00\x00" + self.blob))),
                ("p.webp", _webp((b"VP8 ", b"\x00" * 10), (b"EXIF", self.blob))),
                ("r.png", _png((b"zTXt", b"Raw profile type exif\x00\x00"
                                + _zlib.compress(raw.encode())))),
                ("r2.png", _png((b"tEXt", b"Raw profile type APP1\x00" + raw.encode())))):
            with self.subTest(rel):
                one = [self.tmp / rel]       # earlier subtests' files stay in the tree
                self.keep(data, rel=rel)
                fs = self.scan(paths=one)
                self.assertEqual(["binary-metadata"], [f.rule for f in fs])
                self.assertIn("gps:GPSLatitude", fs[0].excerpt)
                self.keep(data, "exif:Make,Model,LensModel,gps:GPSLatitude,GPSLongitude",
                          rel=rel)
                self.assertEqual([], self.scan(paths=one))

    def test_an_undecodable_raw_profile_is_exif_unknown(self):
        data = _png((b"tEXt", b"Raw profile type exif\x00\nexif\n  4\nzz"))
        self.keep(data)
        self.assertIn("exif:unknown", self.scan()[0].excerpt)

    def test_an_exif_past_the_cap_is_exif_unknown(self):
        big = _tiff(ifd0=[MODEL]) + b"\x00" * ls.META_SEGMENT_CAP
        self.keep(_png((b"eXIf", big)))
        self.assertIn("exif:unknown", self.scan()[0].excerpt)

    # -- type-level entries: a whole-set line no longer keeps a read set -----

    def type_level(self):
        self.keep(self.png, "exif")

    def run_main(self, *extra):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = ls.main(["--root", str(self.tmp), str(self.tmp),
                          "--terms", str(self.terms), *extra])
        return rc, out.getvalue(), err.getvalue()

    def test_the_type_level_cutoff_is_the_principals_date(self):
        self.assertIsInstance(ls.TYPE_LEVEL_UNTIL, _dt.date)
        # The principal's date (115/480); it moved from 2026-12-18.
        self.assertEqual(ls.TYPE_LEVEL_UNTIL, _dt.date(2026, 11, 20))

    def test_a_type_level_line_no_longer_keeps_the_set(self):
        self.type_level()
        rc, out, _err = self.run_main()
        self.assertEqual(1, rc, out)
        self.assertIn("binary-metadata", out)
        self.assertIn("no longer keeps it", out)
        self.assertIn("since " + ls.TYPE_LEVEL_UNTIL.isoformat(), out)
        self.assertIn("gps:GPSLatitude", out)
        self.assertNotIn("WARNING ONLY until", out)
        self.assertNotIn("type-level metadata entr", out)

    def test_type_level_stays_valid_for_sets_whose_fields_are_not_read(self):
        data = _png((b"iCCP", b"p\x00\x00" + _zlib.compress(b"profile")))
        self.keep(data, "icc")
        self.assertEqual([], self.scan())

    def test_json_has_no_warn_only_blocks_for_type_level_or_documents(self):
        self.type_level()
        rc, out, _err = self.run_main("--json")
        self.assertEqual(1, rc)
        doc = json.loads(out)
        self.assertEqual(["binary-metadata"], [f["id"].split(":")[1] for f in doc["findings"]])
        self.assertNotIn("binary_type_level", doc)
        self.assertNotIn("binary_documents", doc)
        self.assertIn("binary_provenance", doc)

    # -- the manifest grammar ----------------------------------------------

    def _refused(self, scope, needle):
        d = _sha(b"x")
        self.manifest(f"{d}  a.png  # ok\n{d}:{scope}  a.png  # need\n")
        with self.assertRaises(ls.BinaryManifestError) as cm:
            ls.load_binary_manifest(self.tmp)
        self.assertIn(needle, str(cm.exception))

    def test_scope_grammar_is_strict(self):
        self._refused("exif:Modle", "unknown exif field Modle")
        self._refused("gps:Model", "unknown gps field Model")
        self._refused("gps", "name them")
        self._refused("gps,exif:Model", "name them")
        self._refused("exif:", "unknown exif field")
        self._refused("icc:Profile", "'icc' has no fields to name")
        self._refused("exif:Model,Model", "list each metadata set once")
        self._refused("exif:Model,exif", "already keeps")
        self._refused("exif,gps:GPSLatitude", "already keeps")
        self._refused("exif:Model,icc,colour", "unknown metadata set colour")
        self._refused("exif:Model,colour", "unknown exif field colour")
        self._refused("exif:model", "unknown exif field model")

    def test_scope_grammar_accepts_the_documented_forms(self):
        for scope, want in (
                ("icc,xmp", ["icc", "xmp"]),
                ("exif", ["exif"]),
                ("exif:Model,LensModel", ["exif:Model", "exif:LensModel"]),
                ("exif:Model,gps:GPSLatitude,GPSLongitude",
                 ["exif:Model", "gps:GPSLatitude", "gps:GPSLongitude"]),
                ("exif:Model,icc", ["exif:Model", "icc"])):
            with self.subTest(scope):
                self.assertEqual((want, None), ls.parse_scope(scope))

    def test_a_bare_unknown_after_a_field_is_refused_as_ambiguous(self):
        # GF2: `unknown` is the set of everything unidentified AND a field of
        # most read sets. After `exif:Model` it used to be read as the whole
        # set, against the README's "bare names continue the same set".
        for scope in ("exif:Model,unknown", "iptc:City,unknown",
                      "xmp:dc:title,unknown", "png-text:Author,unknown",
                      "pdf-info:Author,unknown"):
            with self.subTest(scope):
                self._refused(scope, "'unknown' after ")
                self._refused(scope, "is ambiguous")
        # The remedy names only a spelling that the grammar accepts.
        self._refused("exif:Model,unknown", "write exif:unknown")
        self._refused("exif:Model,unknown", "'unknown,exif:<Field>'")

    def test_inspect_media_fields_docstring_does_not_claim_exif_and_gps_only(self):
        # GF4: the docstring said "Exif and GPS so far" after IPTC, XMP, PNG
        # text and the document sets were read. It must name what is read.
        doc = ls.inspect_media_fields.__doc__
        self.assertNotIn("so far", doc)
        for word in ("IPTC", "XMP", "PNG text"):
            self.assertIn(word, doc)

    def test_the_spellings_the_ambiguity_message_offers_are_accepted(self):
        # Control for GF2: neighbouring good shapes still parse as before.
        for scope, want in (
                ("exif:Model,exif:unknown", ["exif:Model", "exif:unknown"]),
                ("unknown,exif:Model", ["unknown", "exif:Model"]),
                ("unknown", ["unknown"]),
                ("exif:Model,xmp", ["exif:Model", "xmp"]),
                # gps has no `unknown` field, so the bare word has one reading
                ("gps:GPSLatitude,unknown", ["gps:GPSLatitude", "unknown"]),
                ("iptc:City,exif:unknown", ["iptc:City", "exif:unknown"]),
                ("xmp:dc:title,xmp:unknown", ["xmp:dc:title", "xmp:unknown"])):
            with self.subTest(scope):
                self.assertEqual((want, None), ls.parse_scope(scope))

    def test_a_field_and_its_whole_set_on_two_lines_are_refused(self):
        d = _sha(b"x")
        self.manifest(f"{d}  a.png  # ok\n{d}:exif:Model  a.png  # model\n"
                      f"{d}:exif  a.png  # all\n")
        with self.assertRaises(ls.BinaryManifestError) as cm:
            ls.load_binary_manifest(self.tmp)
        self.assertIn("already kept at line 2", str(cm.exception))

    def test_a_field_set_line_still_needs_its_own_reason(self):
        d = _sha(b"x")
        self.manifest(f"# reviewed\n{d}  a.png\n{d}:exif:Model  a.png\n")
        with self.assertRaises(ls.BinaryManifestError) as cm:
            ls.load_binary_manifest(self.tmp)
        self.assertIn("needs its own reason", str(cm.exception))

    # -- --binary-entries ---------------------------------------------------

    def listing(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = ls.main(["--root", str(self.tmp), "--binary-entries"])
        return rc, out.getvalue(), err.getvalue()

    def test_the_listing_prints_one_line_per_field(self):
        self.put("p.png", self.png)
        d = _sha(self.png)
        rc, out, err = self.listing()
        self.assertEqual(0, rc)
        self.assertEqual(
            sorted([f"{d}  p.png"] + [f"{d}:{k}  p.png" for k in (
                "exif:Make", "exif:Model", "exif:LensModel",
                "gps:GPSLatitude", "gps:GPSLongitude")]),
            sorted(_bare(out).splitlines()))
        self.assertIn("gps:GPSLatitude", err)
        self.assertIn(f"{d}:exif:Model,LensModel", err)

    def test_the_listing_lines_are_loadable_once_given_reasons_and_merged(self):
        self.put("p.png", self.png)
        d = _sha(self.png)
        self.manifest(f"{d}  p.png  # synthetic photo\n"
                      f"{d}:exif:Make,Model,LensModel  p.png  # the shop shows the camera\n"
                      f"{d}:gps:GPSLatitude,GPSLongitude  p.png  # the venue pin\n")
        self.assertEqual([], self.scan())
        self.assertEqual("", self.listing()[1])

    def test_a_type_level_line_is_migrated_by_the_listing(self):
        self.type_level()
        d = _sha(self.png)
        rc, out, err = self.listing()
        self.assertEqual(0, rc)
        lines = _bare(out).splitlines()
        self.assertIn(f"{d}:gps:GPSLatitude  p.png", lines)
        self.assertNotIn(f"{d}  p.png", lines)         # the file line still stands
        self.assertIn("type-level line for exif (line 2)", err)
        self.assertIn(ls.TYPE_LEVEL_UNTIL.isoformat(), err)


def _iim(*datasets):
    """IPTC IIM datasets `(record, dataset, value)` as bytes."""
    return b"".join(b"\x1c" + bytes([r, d]) + _struct.pack(">H", len(v)) + v
                    for r, d, v in datasets)


def _app13(iim, *other):
    """A Photoshop 3.0 APP13 payload: IPTC resource 0x0404 holding `iim`, then
    `other` `(resource id, bytes)` resources."""
    def res(rid, data):
        return (b"8BIM" + _struct.pack(">H", rid) + b"\x00\x00"
                + _struct.pack(">I", len(data)) + data + (b"\x00" if len(data) % 2 else b""))
    return b"Photoshop 3.0\x00" + res(0x0404, iim) + b"".join(res(i, d) for i, d in other)


_RDF = "http://www.w3.org/1999/02/22-rdf-syntax-ns#"


def _xmp(body="", attrs="", ns=""):
    """An XMP packet with one rdf:Description holding `attrs` (attribute-form
    properties) and `body` (element-form properties); `ns` adds declarations.
    dc and exif are always declared."""
    return (f'<?xpacket begin="" id="W5M0MpCehiHzreSzNTczkc9d"?>'
            f'<x:xmpmeta xmlns:x="adobe:ns:meta/"><rdf:RDF xmlns:rdf="{_RDF}">'
            f'<rdf:Description rdf:about="" xmlns:dc="http://purl.org/dc/elements/1.1/" '
            f'xmlns:exif="http://ns.adobe.com/exif/1.0/" {ns} {attrs}>{body}'
            f'</rdf:Description></rdf:RDF></x:xmpmeta><?xpacket end="w"?>').encode()


class IptcFieldParsing(unittest.TestCase):
    """020/450 part 2 — IPTC datasets read by name, lengths only, bounded."""

    IIM = _iim((2, 80, b"Jane Q"), (2, 90, b"Springfield"), (2, 25, b"k1"), (2, 25, b"k2"))

    def test_datasets_are_named_once_each(self):
        self.assertEqual(["iptc:By-line", "iptc:City", "iptc:Keywords"],
                         ls.iptc_fields(_app13(self.IIM)))

    def test_bare_8bim_and_bare_iim_read_alike(self):
        want = ls.iptc_fields(_app13(self.IIM))
        self.assertEqual(want, ls.iptc_fields(_app13(self.IIM)[len(b"Photoshop 3.0\x00"):]))
        self.assertEqual(want, ls.iptc_fields(self.IIM))

    def test_an_unnamed_dataset_is_written_record_colon_number(self):
        self.assertEqual(["iptc:2:250"], ls.iptc_fields(_iim((2, 250, b"x"))))
        self.assertEqual(["iptc:3:010"], ls.iptc_fields(_iim((3, 10, b"x"))))

    def test_another_photoshop_resource_is_named_by_its_id(self):
        got = ls.iptc_fields(_app13(self.IIM, (0x03ED, b"abcd"), (0x0425, b"x" * 16)))
        self.assertIn("iptc:8BIM-0x03ED", got)
        self.assertIn("iptc:8BIM-0x0425", got)
        self.assertNotIn("iptc:unknown", got)

    def test_a_photoshop_block_with_no_iptc_has_no_dataset(self):
        self.assertEqual(["iptc:8BIM-0x03ED"],
                         ls.iptc_fields(b"Photoshop 3.0\x00" + _app13(b"")[14:][:0]
                                        + b"8BIM\x03\xed\x00\x00\x00\x00\x00\x02ab"))

    def test_an_extended_length_dataset_is_walked(self):
        ext = b"\x1c\x02\x78" + _struct.pack(">H", 0x8004) + _struct.pack(">I", 3) + b"abc"
        self.assertEqual(["iptc:Caption-Abstract"], ls.iptc_fields(ext))

    def test_trailing_zero_padding_is_not_an_error(self):
        self.assertEqual(["iptc:City"], ls.iptc_fields(_iim((2, 90, b"x")) + b"\x00\x00"))

    def test_what_cannot_be_walked_is_unknown(self):
        good = _app13(self.IIM)
        for name, blob in (("empty", b""), ("junk", b"not iptc"),
                           ("truncated dataset", good[:-3]),
                           ("bad marker", b"\x1c\x02\x5a\x00\x01x\x07"),
                           ("record 0", _iim((0, 1, b"x"))),
                           ("record 10", _iim((10, 1, b"x"))),
                           ("resource overruns", good[:20]),
                           ("garbage after a resource", good + b"zzzz"),
                           ("length field too long",
                            b"\x1c\x02\x78" + _struct.pack(">H", 0x8009) + b"x" * 9)):
            with self.subTest(name):
                self.assertIn("iptc:unknown", ls.iptc_fields(blob))

    def test_a_truncated_block_still_names_what_it_did_hold(self):
        got = ls.iptc_fields(_iim((2, 80, b"a"), (2, 90, b"b"))[:-3])
        self.assertIn("iptc:By-line", got)
        self.assertIn("iptc:unknown", got)

    def test_too_many_datasets_fail_closed(self):
        many = _iim(*[(2, 25, b"")] * (ls._IPTC_MAX_DATASETS + 1))
        self.assertIn("iptc:unknown", ls.iptc_fields(many))

    def test_too_many_resources_fail_closed(self):
        res = b"8BIM\x03\xed\x00\x00\x00\x00\x00\x00"
        self.assertIn("iptc:unknown", ls.iptc_fields(
            b"Photoshop 3.0\x00" + res * (ls._IPTC_MAX_RESOURCES + 1)))

    def test_every_dataset_name_is_valid_and_unique(self):
        names = list(ls.IPTC_DATASETS.values())
        self.assertEqual(len(names), len(set(names)))
        for n in names + ["unknown", "2:999", "8BIM-0x03ED"]:
            self.assertTrue(ls.field_valid("iptc", n), n)
        for n in ("by-line", "2:99", "22:099", "Model", "8BIM-0x3ed", ""):
            self.assertFalse(ls.field_valid("iptc", n), n)


class XmpFieldParsing(unittest.TestCase):
    """020/450 part 2 — XMP properties read by name from the RDF skeleton,
    stdlib expat, no entity expansion, bounded."""

    def test_element_and_attribute_properties_are_named(self):
        got = ls.xmp_fields(_xmp(
            body="<dc:creator><rdf:Seq><rdf:li>Jane</rdf:li></rdf:Seq></dc:creator>"
                 "<dc:title>T</dc:title>",
            attrs='exif:GPSLatitude="41,24N"'))
        self.assertEqual(["xmp:dc:creator", "xmp:dc:title", "xmp:exif:GPSLatitude"], got)

    def test_a_structure_is_one_field_not_its_members(self):
        got = ls.xmp_fields(_xmp(
            body='<exif:Flash rdf:parseType="Resource"><exif:Fired>True</exif:Fired>'
                 '</exif:Flash>'))
        self.assertEqual(["xmp:exif:Flash"], got)

    def test_rdf_syntax_attributes_and_xml_lang_are_not_properties(self):
        self.assertEqual(["xmp:dc:title"], ls.xmp_fields(_xmp(
            body='<dc:title xml:lang="en">T</dc:title>', attrs='xml:lang="en"')))

    def test_well_known_namespaces_use_their_usual_prefix(self):
        pkt = _xmp(ns='xmlns:zz="http://purl.org/dc/elements/1.1/" '
                      'xmlns:co="http://example.invalid/ns/"',
                   body="<zz:creator>a</zz:creator><co:Thing>b</co:Thing>")
        self.assertEqual(["xmp:co:Thing", "xmp:dc:creator"], ls.xmp_fields(pkt))

    def test_an_empty_packet_has_no_properties(self):
        self.assertEqual([], ls.xmp_fields(_xmp()))

    def test_a_utf8_byte_order_mark_is_accepted(self):
        self.assertEqual(["xmp:dc:title"],
                         ls.xmp_fields(b"\xef\xbb\xbf" + _xmp(body="<dc:title>t</dc:title>")))

    def test_what_cannot_be_read_is_unknown(self):
        good = _xmp(body="<dc:title>t</dc:title>")
        for name, blob in (
                ("empty", b""),
                ("not xml", b"just text"),
                ("truncated", good[:90]),
                ("no rdf", b'<x:xmpmeta xmlns:x="adobe:ns:meta/"/>'),
                ("wrong root", b"<a><b/></a>"),
                ("doctype", b'<!DOCTYPE a>' + good),
                ("entity declared", b'<!DOCTYPE a [<!ENTITY e "x">]>' + good),
                ("undefined entity", good.replace(b">t<", b">&e;<")),
                ("stray element under xmpmeta",
                 good.replace(b"</x:xmpmeta>", b"<x:other/></x:xmpmeta>")),
                ("non-Description under RDF",
                 good.replace(b"</rdf:RDF>", b"<dc:x/></rdf:RDF>")),
                ("unqualified attribute", _xmp(attrs='plain="1"')),
                ("default-namespace property",
                 _xmp(ns='xmlns="http://example.invalid/d"', body="<Thing>1</Thing>")),
                ("odd name", _xmp(ns='xmlns:q="http://example.invalid/q"',
                                  body="<q:caf\u00e9>1</q:caf\u00e9>".encode("utf-8").decode()))):
            with self.subTest(name):
                self.assertEqual(["xmp:unknown"], ls.xmp_fields(blob))

    def test_an_entity_bomb_is_refused_before_any_expansion(self):
        bomb = (b'<!DOCTYPE b [<!ENTITY a "aaaaaaaaaa"><!ENTITY b "&a;&a;&a;&a;&a;&a;&a;&a;">'
                b'<!ENTITY c "&b;&b;&b;&b;&b;&b;&b;&b;">]>' + _xmp(body="<dc:title>&c;</dc:title>"))
        self.assertEqual(["xmp:unknown"], ls.xmp_fields(bomb))

    def test_too_many_properties_fail_closed(self):
        n = ls._XMP_MAX_PROPERTIES + 1
        pkt = _xmp(body="".join(f"<dc:p{i}>x</dc:p{i}>" for i in range(n)))
        self.assertEqual(["xmp:unknown"], ls.xmp_fields(pkt))

    def test_field_names(self):
        for n in ("dc:creator", "exif:GPSLatitude", "Iptc4xmpExt:LocationShown", "unknown"):
            self.assertTrue(ls.field_valid("xmp", n), n)
        for n in ("creator", "dc:", ":creator", "dc:a:b", "1dc:x", "dc:caf\u00e9"):
            self.assertFalse(ls.field_valid("xmp", n), n)


class PngTextKeys(unittest.TestCase):
    def test_keywords_become_one_manifest_token(self):
        for kw, want in ((b"Author", "png-text:Author"),
                         (b"Creation Time", "png-text:Creation%20Time"),
                         (b"a:b,c", "png-text:a%3Ab%2Cc"),
                         (b"100%", "png-text:100%25"),
                         (b"caf\xe9", "png-text:caf%E9"),
                         (b"unknown", "png-text:%75nknown"),
                         (b"", "png-text:unknown"),
                         (b"x" * 80, "png-text:unknown")):
            with self.subTest(kw):
                self.assertEqual(want, ls.png_text_field(kw))
                self.assertTrue(ls.field_valid("png-text", want.split(":", 1)[1]), want)

    def test_a_keyword_cannot_pass_as_the_parse_failure_field(self):
        self.assertNotEqual(ls.png_text_field(b"unknown"), "png-text:unknown")

    def test_names(self):
        for n in ("Author", "Creation%20Time", "unknown", "a.b-c_d"):
            self.assertTrue(ls.field_valid("png-text", n), n)
        for n in ("Creation Time", "a:b", "%2", "", "x" * 300):
            self.assertFalse(ls.field_valid("png-text", n), n)


class BinaryFieldLevelOtherSets(_TreeCase):
    """020/450 part 2 — IPTC, XMP and PNG text kept field by field, with the
    same blocking, stale, type-level and listing behaviour as Exif."""

    SECRET = "ZEBRA-QUOKKA-VALUE"           # a value: it must never be printed

    def setUp(self):
        super().setUp()
        self.iim = _iim((2, 80, self.SECRET.encode()), (2, 90, b"Springfield"))
        self.jpg = _jpeg((0xED, _app13(self.iim)))
        self.xmp = _xmp(body=f"<dc:creator>{self.SECRET}</dc:creator>",
                        attrs='exif:GPSLatitude="41,24N"')
        self.png = _png((b"tEXt", b"Author\x00" + self.SECRET.encode()),
                        (b"tEXt", b"Creation Time\x002026-01-01"))

    def keep(self, data, *scopes, rel="p.bin"):
        self.put(rel, data)
        d = _sha(data)
        self.manifest(f"{d}  {rel}  # synthetic photo, reviewed\n"
                      + "".join(f"{d}:{s}  {rel}  # test needs {s}\n" for s in scopes))

    def run_main(self, *extra):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = ls.main(["--root", str(self.tmp), str(self.tmp),
                          "--terms", str(self.terms), *extra])
        return rc, out.getvalue(), err.getvalue()

    # -- IPTC ----------------------------------------------------------------

    def test_iptc_unkept_fields_are_named_in_the_block(self):
        self.keep(self.jpg, rel="p.jpg")
        fs = self.scan()
        self.assertEqual(["binary-metadata"], [f.rule for f in fs])
        self.assertIn("iptc:By-line", fs[0].excerpt)
        self.assertIn("iptc:City", fs[0].excerpt)

    def test_iptc_one_kept_field_leaves_the_other_blocking(self):
        self.keep(self.jpg, "iptc:City", rel="p.jpg")
        fs = self.scan()
        self.assertEqual(1, len(fs))
        self.assertIn("iptc:By-line", fs[0].excerpt)
        self.assertNotIn("iptc:City", fs[0].excerpt)

    def test_iptc_naming_every_field_accepts_it(self):
        self.keep(self.jpg, "iptc:By-line,City", rel="p.jpg")
        tally = ls.Tally()
        self.assertEqual([], self.scan(tally=tally))

    def test_iptc_an_unnamed_dataset_blocks_until_kept_by_number(self):
        data = _jpeg((0xED, _app13(_iim((2, 90, b"x"), (2, 250, b"y")))))
        self.keep(data, "iptc:City", rel="p.jpg")
        self.assertIn("iptc:2:250", self.scan()[0].excerpt)
        self.keep(data, "iptc:City,2:250", rel="p.jpg")
        self.assertEqual([], self.scan())

    def test_iptc_an_unwalkable_block_is_unknown_until_named(self):
        data = _jpeg((0xED, b"Photoshop 3.0\x008BIM"))
        self.keep(data, rel="p.jpg")
        self.assertIn("iptc:unknown", self.scan()[0].excerpt)
        self.keep(data, "iptc:unknown", rel="p.jpg")
        self.assertEqual([], self.scan())

    def test_iptc_in_an_imagemagick_raw_profile(self):
        raw = ("\nIPTC\n  %d\n" % len(self.iim)) + self.iim.hex()
        data = _png((b"tEXt", b"Raw profile type iptc\x00" + raw.encode()))
        self.keep(data, rel="r.png")
        self.assertIn("iptc:By-line", self.scan()[0].excerpt)
        self.keep(data, "iptc:By-line,City", rel="r.png")
        self.assertEqual([], self.scan())

    def test_iptc_a_dataset_the_file_lacks_is_stale(self):
        self.keep(self.jpg, "iptc:By-line,City", "iptc:Headline", rel="p.jpg")
        fs = self.scan()
        self.assertEqual(["binary-stale-entry"], [f.rule for f in fs])
        self.assertIn("keeps iptc:Headline", fs[0].excerpt)

    # -- XMP -----------------------------------------------------------------

    def test_xmp_unkept_properties_are_named_in_the_block(self):
        self.keep(_png((b"iTXt", b"XML:com.adobe.xmp\x00\x00\x00\x00\x00" + self.xmp)),
                  rel="x.png")
        fs = self.scan()
        self.assertEqual(["binary-metadata"], [f.rule for f in fs])
        self.assertIn("xmp:dc:creator", fs[0].excerpt)
        self.assertIn("xmp:exif:GPSLatitude", fs[0].excerpt)

    def test_xmp_the_gps_property_is_the_only_one_left_blocking(self):
        data = _jpeg((0xE1, b"http://ns.adobe.com/xap/1.0/\x00" + self.xmp))
        self.keep(data, "xmp:dc:creator", rel="x.jpg")
        fs = self.scan()
        self.assertEqual(1, len(fs))
        self.assertIn("xmp:exif:GPSLatitude", fs[0].excerpt)
        self.assertNotIn("dc:creator", fs[0].excerpt)
        self.keep(data, "xmp:dc:creator,xmp:exif:GPSLatitude", rel="x.jpg")
        self.assertEqual([], self.scan())

    def test_xmp_an_unparseable_packet_is_unknown_until_named(self):
        data = _webp((b"VP8 ", b"\x00" * 10), (b"XMP ", b"<x>not xmp</x>"))
        self.keep(data, rel="x.webp")
        self.assertIn("xmp:unknown", self.scan()[0].excerpt)
        self.keep(data, "xmp:unknown", rel="x.webp")
        self.assertEqual([], self.scan())

    def test_xmp_webp_and_raw_profile_read_alike(self):
        raw = ("\nxmp\n  %d\n" % len(self.xmp)) + self.xmp.hex()
        for rel, data in (
                ("x.webp", _webp((b"VP8 ", b"\x00" * 10), (b"XMP ", self.xmp))),
                ("r.png", _png((b"tEXt", b"Raw profile type xmp\x00" + raw.encode())))):
            with self.subTest(rel):
                one = [self.tmp / rel]
                self.keep(data, "xmp:dc:creator", rel=rel)
                self.assertIn("xmp:exif:GPSLatitude", self.scan(paths=one)[0].excerpt)
                self.keep(data, "xmp:dc:creator,xmp:exif:GPSLatitude", rel=rel)
                self.assertEqual([], self.scan(paths=one))

    def test_xmp_extended_packets_are_joined_before_they_are_read(self):
        half = self.xmp[:len(self.xmp) // 2]
        rest = self.xmp[len(self.xmp) // 2:]
        guid = b"0123456789ABCDEF0123456789ABCDEF"

        def piece(off, body):
            return (ls._XMP_EXT_NS + guid + _struct.pack(">II", len(self.xmp), off) + body)
        data = _jpeg((0xE1, piece(len(half), rest)), (0xE1, piece(0, half)))
        self.keep(data, rel="e.jpg")
        got = self.scan()[0].excerpt
        self.assertIn("xmp:dc:creator", got)
        self.assertNotIn("xmp:unknown", got)

    def test_xmp_a_short_extended_header_is_unknown(self):
        data = _jpeg((0xE1, ls._XMP_EXT_NS + b"short"))
        self.keep(data, rel="e.jpg")
        self.assertIn("xmp:unknown", self.scan()[0].excerpt)

    def test_xmp_text_is_still_scanned_whether_or_not_it_is_kept(self):
        pkt = _xmp(body="<dc:creator>a.b@example.com</dc:creator>")
        self.keep(_webp((b"VP8 ", b"\x00" * 10), (b"XMP ", pkt)), "xmp:dc:creator",
                  rel="x.webp")
        self.assertEqual(["email"], self.rules())

    # -- PNG text ------------------------------------------------------------

    def test_png_text_unkept_keywords_are_named_in_the_block(self):
        self.keep(self.png, rel="t.png")
        fs = self.scan()
        self.assertEqual(["binary-metadata"], [f.rule for f in fs])
        self.assertIn("png-text:Author", fs[0].excerpt)
        self.assertIn("png-text:Creation%20Time", fs[0].excerpt)

    def test_png_text_keeping_one_keyword_leaves_the_other_blocking(self):
        self.keep(self.png, "png-text:Author", rel="t.png")
        fs = self.scan()
        self.assertEqual(1, len(fs))
        self.assertIn("png-text:Creation%20Time", fs[0].excerpt)
        self.keep(self.png, "png-text:Author,Creation%20Time", rel="t.png")
        self.assertEqual([], self.scan())

    def test_png_text_compressed_and_international_chunks_are_named_alike(self):
        data = _png((b"zTXt", b"Comment\x00\x00" + _zlib.compress(b"hello")),
                    (b"iTXt", b"Title\x00\x00\x00\x00\x00hello"))
        self.keep(data, "png-text:Comment,Title", rel="t.png")
        self.assertEqual([], self.scan())

    def test_png_text_an_overlong_keyword_is_unknown(self):
        data = _png((b"tEXt", b"x" * 90 + b"\x00v"))
        self.keep(data, rel="t.png")
        self.assertIn("png-text:unknown", self.scan()[0].excerpt)

    def test_png_text_a_keyword_called_unknown_is_not_the_parse_failure(self):
        data = _png((b"tEXt", b"unknown\x00v"))
        self.keep(data, "png-text:unknown", rel="t.png")
        self.assertEqual(["binary-metadata", "binary-stale-entry"], self.rules())
        self.keep(data, "png-text:%75nknown", rel="t.png")
        self.assertEqual([], self.scan())

    def test_png_text_past_the_field_cap_adds_unknown(self):
        chunks = [(b"tEXt", b"k%d\x00v" % i) for i in range(ls._FIELDS_PER_SET_CAP + 5)]
        self.keep(_png(*chunks), rel="t.png")
        self.assertIn("png-text:unknown", self.scan()[0].excerpt)

    # -- type-level lines: a whole-set line no longer keeps a read set --------

    def test_each_type_level_line_no_longer_keeps_its_set(self):
        for rel, data, whole in (("p.jpg", self.jpg, "iptc"),
                                 ("x.webp", _webp((b"VP8 ", b"\x00" * 10),
                                                  (b"XMP ", self.xmp)), "xmp"),
                                 ("t.png", self.png, "png-text")):
            with self.subTest(whole):
                for old in self.tmp.glob("*.*"):
                    old.unlink()
                self.keep(data, whole, rel=rel)
                rc, out, _err = self.run_main()
                self.assertEqual(1, rc, out)
                self.assertIn("no longer keeps it", out)
                self.assertIn(f"{whole}:", out)

    def test_icc_and_jpeg_comments_keep_their_type_level_lines_for_good(self):
        data = _png((b"iCCP", b"p\x00\x00" + _zlib.compress(b"profile")))
        self.keep(data, "icc", rel="i.png")
        self.assertEqual([], self.scan())

    # -- the manifest grammar --------------------------------------------------

    def _refused(self, scope, needle):
        d = _sha(b"x")
        self.manifest(f"{d}  a.png  # ok\n{d}:{scope}  a.png  # need\n")
        with self.assertRaises(ls.BinaryManifestError) as cm:
            ls.load_binary_manifest(self.tmp)
        self.assertIn(needle, str(cm.exception))

    def test_scope_grammar_for_the_new_sets_is_strict(self):
        self._refused("iptc:Byline", "unknown iptc field Byline")
        self._refused("iptc:By-line,By-line", "list each metadata set once")
        self._refused("iptc:City,iptc", "already keeps")
        self._refused("xmp:creator", "unknown xmp field creator")
        self._refused("xmp:dc:creator,dc:title", "write each xmp field in full")
        self._refused("xmp:dc:creator,title", "write each xmp field in full")
        self._refused("png-text:Creation%2", "unknown png-text field")
        self._refused("png-text:a:b", "unknown png-text field")
        self._refused("xmp,xmp:dc:creator", "already keeps")

    def test_scope_grammar_accepts_the_documented_forms(self):
        for scope, want in (
                ("iptc:By-line,City,2:250", ["iptc:By-line", "iptc:City", "iptc:2:250"]),
                ("iptc:2:080,2:090", ["iptc:2:080", "iptc:2:090"]),
                ("iptc:8BIM-0x03ED,iptc:unknown", ["iptc:8BIM-0x03ED", "iptc:unknown"]),
                ("xmp:dc:creator,xmp:exif:GPSLatitude",
                 ["xmp:dc:creator", "xmp:exif:GPSLatitude"]),
                ("xmp:dc:creator,exif:Make", ["xmp:dc:creator", "exif:Make"]),
                ("png-text:Author,Creation%20Time",
                 ["png-text:Author", "png-text:Creation%20Time"]),
                ("png-text:Author,icc", ["png-text:Author", "icc"]),
                ("exif:Model,iptc:City,xmp:dc:title,png-text:Title",
                 ["exif:Model", "iptc:City", "xmp:dc:title", "png-text:Title"])):
            with self.subTest(scope):
                self.assertEqual((want, None), ls.parse_scope(scope))

    def test_a_manifest_line_with_dots_and_percents_loads(self):
        data = _png((b"tEXt", b"Creation Time\x00v"), (b"tEXt", b"a.b\x00v"))
        self.keep(data, "png-text:Creation%20Time,a.b", rel="t.png")
        self.assertEqual([], self.scan())

    # -- --binary-entries and names-only output --------------------------------

    def listing(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = ls.main(["--root", str(self.tmp), "--binary-entries"])
        return rc, out.getvalue(), err.getvalue()

    def test_the_listing_prints_one_line_per_field_for_each_set(self):
        self.put("p.jpg", self.jpg)
        self.put("t.png", self.png)
        self.put("x.webp", _webp((b"VP8 ", b"\x00" * 10), (b"XMP ", self.xmp)))
        rc, out, _err = self.listing()
        self.assertEqual(0, rc)
        for k in ("iptc:By-line", "iptc:City", "png-text:Author",
                  "png-text:Creation%20Time", "xmp:dc:creator", "xmp:exif:GPSLatitude"):
            self.assertTrue(any(f":{k}  " in line for line in out.splitlines()), k)

    def test_the_listing_migrates_a_type_level_line(self):
        self.keep(self.jpg, "iptc", rel="p.jpg")
        d = _sha(self.jpg)
        rc, out, err = self.listing()
        self.assertEqual(0, rc)
        self.assertIn(f"{d}:iptc:By-line  p.jpg", _bare(out).splitlines())
        self.assertIn("type-level line for iptc", err)

    def test_listing_lines_load_once_given_reasons(self):
        self.put("t.png", self.png)
        d = _sha(self.png)
        self.manifest(f"{d}  t.png  # synthetic\n"
                      f"{d}:png-text:Author,Creation%20Time  t.png  # the credit line\n")
        self.assertEqual([], self.scan())
        self.assertEqual("", self.listing()[1])

    def test_no_value_reaches_any_output(self):
        self.keep(self.jpg, rel="p.jpg")
        self.put("x.png", _png((b"iTXt", b"XML:com.adobe.xmp\x00\x00\x00\x00\x00" + self.xmp)))
        self.put("t.png", self.png)
        for extra in ((), ("--json",)):
            rc, out, err = self.run_main(*extra)
            self.assertNotIn(self.SECRET, out + err)
            self.assertNotIn("41,24N", out + err)
        rc, out, err = self.listing()
        self.assertNotIn(self.SECRET, out + err)


class BinaryGitTracking(_TreeCase):
    """In a git work tree the gate covers what git tracks (the ruling's word);
    an untracked binary is counted, never silently skipped."""

    def git(self, *args):
        _subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid",
                         "-c", "core.hooksPath=/dev/null", "-c", "commit.gpgsign=false",
                         *args], cwd=self.tmp, check=True, capture_output=True)

    def setUp(self):
        super().setUp()
        self.git("init", "-q")

    def test_untracked_binary_is_counted_not_gated(self):
        self.put(".DS_Store", b"\x00\x00\x00\x01Bud1")
        tally = ls.Tally()
        self.assertEqual([], self.scan(tally=tally))
        self.assertEqual(1, tally.binaries_untracked)

    def test_tracked_binary_is_gated(self):
        self.put("img.bin", b"\x00tracked")
        self.git("add", "img.bin")
        self.assertEqual(["binary-unlisted"], self.rules())

    def test_entry_for_an_untracked_file_is_stale(self):
        data = self.put("img.bin", b"\x00untracked")
        self.manifest(f"{_sha(data)}  img.bin  # reviewed fixture\n")
        fs = self.scan()
        self.assertEqual(["binary-stale-entry"], [f.rule for f in fs])
        self.assertIn("not tracked", fs[0].excerpt)

    # --- the staged plane (the pre-commit hook) -----------------------------

    def staged(self, day=_CUTOFF):
        # In-process, so the date can be patched; `--staged` reads git from
        # the working directory, hence the chdir.
        out, err = io.StringIO(), io.StringIO()
        with _chdir(self.tmp), _on(day), \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = ls.main(["--staged", "--root", ".", "--terms", str(self.terms)])
        return rc, out.getvalue() + err.getvalue()

    def test_staged_binary_blocks_and_its_name_is_now_read(self):
        # Before G3 the staged plane never saw a binary at all — not even the
        # leak in its name (git's diff prints no `+++` line for it).
        self.put("10.1.2.3.bin", b"\x00\x01")
        self.git("add", ".")
        rc, out = self.staged()
        self.assertEqual(1, rc, out)
        self.assertIn("binary-unlisted", out)
        self.assertIn("ipv4", out)

    def test_staged_listed_binary_passes(self):
        data = self.put("ok.bin", b"\x00\x01ok")
        self.manifest(f"{_sha(data)}  ok.bin  # reviewed fixture\n")
        self.git("add", ".")
        rc, out = self.staged()
        self.assertEqual(0, rc, out)
        self.assertIn(f"1 binary file(s) by {ls.BINARY_MANIFEST}", out)

    def test_staged_check_reads_the_index_copy_not_the_working_tree(self):
        data = self.put("ok.bin", b"\x00\x01ok")
        self.manifest(f"{_sha(data)}  ok.bin  # reviewed fixture\n")
        self.put("ok.bin", b"\x00\x01changed after listing")
        self.git("add", "ok.bin", ls.BINARY_MANIFEST)
        self.put("ok.bin", data)  # working tree restored; the INDEX holds the change
        rc, out = self.staged()
        self.assertEqual(1, rc, out)
        self.assertIn("binary-changed", out)

    def test_staged_removal_of_a_listed_binary_flags_the_stale_entry(self):
        data = self.put("old.bin", b"\x00\x01old")
        self.manifest(f"{_sha(data)}  old.bin  # reviewed fixture\n")
        self.git("add", ".")
        self.git("commit", "-q", "-m", "seed")
        self.git("rm", "-q", "old.bin")
        rc, out = self.staged()
        self.assertEqual(1, rc, out)
        self.assertIn("binary-stale-entry", out)

    def test_staged_pure_rename_has_its_new_name_read(self):
        self.put("a.md", "text\n")
        self.git("add", ".")
        self.git("commit", "-q", "-m", "seed")
        self.git("mv", "a.md", "10.1.2.3.md")
        rc, out = self.staged()
        self.assertEqual(1, rc, out)
        self.assertIn("ipv4", out)

    def test_staged_unlisted_binary_blocks(self):
        self.put("img.bin", b"\x00\x01staged")
        self.git("add", ".")
        rc, out = self.staged(_CUTOFF)
        self.assertEqual(1, rc, out)
        self.assertIn("binary-unlisted", out)

    def test_staged_text_hidden_by_a_binary_attribute_is_read(self):
        self.put(".gitattributes", "*.cfg binary\n")
        self.put("app.cfg", "owner a.b@example.com\n")
        self.git("add", ".")
        rc, out = self.staged()
        self.assertEqual(1, rc, out)
        self.assertIn("email", out)

    def test_staged_empty_new_file_has_its_name_read(self):
        # 160/800 SX5: no added line, so the diff names no path for it.
        self.put("10.1.2.3.md", "")
        self.git("add", ".")
        rc, out = self.staged()
        self.assertEqual(1, rc, out)
        self.assertIn("ipv4", out)

    def test_staged_typechange_has_its_name_and_body_read(self):
        # 160/800 SX3 and SX5: a regular file that replaces a symlink is a
        # typechange to git, which `ACMR` filters showed to no plane.
        os.symlink("elsewhere", self.tmp / "10.1.2.3.md")
        self.git("add", ".")
        self.git("commit", "-q", "-m", "seed")
        (self.tmp / "10.1.2.3.md").unlink()
        self.put("10.1.2.3.md", "owner a.b@example.com\n")
        self.git("add", ".")
        rc, out = self.staged()
        self.assertEqual(1, rc, out)
        self.assertIn("ipv4", out)
        self.assertIn("email", out)

    def test_staged_text_hidden_by_a_diff_attribute_is_read_once(self):
        # The reader now re-reads such a file with `--text`; the gate already
        # scans the whole staged copy, so the same line is not reported twice.
        self.put(".gitattributes", "*.cfg -diff\n")
        self.put("app.cfg", "owner a.b@example.com\n")
        self.git("add", ".")
        rc, out = self.staged()
        self.assertEqual(1, rc, out)
        self.assertEqual(1, out.count("app.cfg:1"), out)

    def test_a_line_separator_before_a_hit_keeps_the_finding_at_its_line(self):
        # 160/830 RN1: unlike conflictscan, leakscan's structural rules are
        # not anchored to column 0, so a separator inside a line moves nothing
        # but the number, and the number is the file's.
        for sep in ("\x0c", "\x0b", "\x85", "\u2028", "\r"):
            with self.subTest(sep=repr(sep)):
                name = "s%d.md" % ord(sep)
                (self.tmp / name).write_bytes(
                    f"one\ntwo{sep}10.1.2.3\n".encode())
                self.git("add", name)
                rc, out = self.staged()
                self.assertEqual(1, rc, out)
                self.assertIn(f"{name}:2", out)
                self.git("rm", "-q", "--cached", name)

    def test_staged_manifest_an_unstaged_manifest_edit_does_not_excuse_a_staged_binary(self):
        data = self.put("ok.bin", b"\x00\x01ok")
        self.git("add", "ok.bin")
        self.manifest(f"{_sha(data)}  ok.bin  # reviewed fixture\n")     # never staged
        rc, out = self.staged()
        self.assertEqual(1, rc, out)
        self.assertIn("binary-unlisted", out)
        self.assertIn("not staged", out)


    def test_staged_manifest_a_staged_manifest_excuses_it_whatever_the_working_copy_says(self):
        data = self.put("ok.bin", b"\x00\x01ok")
        self.manifest(f"{_sha(data)}  ok.bin  # reviewed fixture\n")
        self.git("add", ".")
        self.manifest("")                                  # working copy emptied after staging
        rc, out = self.staged()
        self.assertEqual(0, rc, out)
        self.assertIn("differs from its staged copy", out)


    def test_staged_manifest_is_read_from_a_subdirectory_too(self):
        # 160/1080 WM2: a bare pathspec is cwd-relative, so from `img/` the
        # staged manifest was not found and the run said, wrongly, "not staged".
        data = self.put("img/f.bin", b"\x00\x01img")
        self.manifest(f"{_sha(data)}  img/f.bin  # reviewed fixture\n")
        self.git("add", ".")
        out, err = io.StringIO(), io.StringIO()
        with _chdir(self.tmp / "img"), _on(_CUTOFF), \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = ls.main(["--staged", "--root", str(self.tmp), "--terms", str(self.terms)])
        text = out.getvalue() + err.getvalue()
        self.assertEqual(0, rc, text)
        self.assertNotIn("not staged", text)

    def test_staged_manifest_a_staged_removal_of_the_manifest_leaves_no_entries(self):
        data = self.put("ok.bin", b"\x00\x01ok")
        self.manifest(f"{_sha(data)}  ok.bin  # reviewed fixture\n")
        self.git("add", ".")
        self.git("commit", "-q", "-m", "seed")
        self.git("rm", "-q", "--cached", ls.BINARY_MANIFEST)
        self.put("ok.bin", b"\x00\x01ok changed")
        self.git("add", "ok.bin")
        rc, out = self.staged()
        self.assertEqual(1, rc, out)
        self.assertIn("binary-unlisted", out)


    def test_staged_glob_a_staged_binary_under_a_glob_is_gated(self):
        self.put(".leakscanignore", "vendor/  # third-party files, not ours\n")
        self.put("vendor/f.woff", b"\x00\x01staged font")
        self.git("add", ".")
        rc, out = self.staged()
        self.assertEqual(1, rc, out)
        self.assertIn("binary-unlisted", out)


    def test_staged_glob_text_under_the_glob_is_still_skipped(self):
        self.put(".leakscanignore", "vendor/  # third-party files, not ours\n")
        self.put("vendor/notes.txt", "contact a.b@example.com\n")   # leakscan:allow: fixture
        self.git("add", ".")
        rc, out = self.staged()
        self.assertEqual(0, rc, out)


    def test_staged_glob_a_listed_binary_under_a_glob_passes(self):
        data = self.put("vendor/f.woff", b"\x00\x01staged font")
        self.put(".leakscanignore", "vendor/  # third-party files, not ours\n")
        self.manifest(f"{_sha(data)}  vendor/f.woff  # vendored font, looked at\n")
        self.git("add", ".")
        rc, out = self.staged()
        self.assertEqual(0, rc, out)


class BinaryEntriesListing(_TreeCase):
    """`--binary-entries` — the one-act re-baseline: it prints the lines, a
    person writes the reason, and the scan refuses the file until they do."""

    def listing(self):
        import contextlib, io
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = ls.main(["--root", str(self.tmp), "--binary-entries"])
        return rc, out.getvalue(), err.getvalue()

    # The listing's who/when depends on the session id; outside a session it
    # prints by=CHOOSE, which refuses before the reason rule this test pins.
    @unittest.mock.patch.dict(os.environ, {"CLAUDE_CODE_SESSION_ID": "abcd1234"})
    def test_lines_print_without_a_reason_and_need_one_to_load(self):
        a = self.put("a.bin", b"\x00a")
        b = self.put("b.png", _png((b"eXIf", b"MM")))
        rc, out, err = self.listing()
        self.assertEqual(0, rc)
        self.assertEqual(sorted(_bare(out).splitlines()),
                         sorted([f"{_sha(a)}  a.bin", f"{_sha(b)}  b.png",
                                 f"{_sha(b)}:exif:unknown  b.png"]))
        self.assertNotIn("#", _bare(out))
        self.assertIn("exif:unknown", err)
        self.manifest(out)
        with self.assertRaises(ls.BinaryManifestError):
            self.scan()
        # One comment over every line is one blanket reason: refused, because
        # the exif line's need must be its own (Mike, 2026-10-18).
        self.manifest("# synthetic fixtures, reviewed\n" + out)
        with self.assertRaises(ls.BinaryManifestError) as cm:
            self.scan()
        self.assertIn("needs its own reason", str(cm.exception))
        self.manifest("".join(
            line + ("  # test fixture needs its exif block\n" if ":" in line
                    else "  # synthetic fixture, reviewed\n")
            for line in _bare(out).splitlines()))
        self.assertEqual([], self.rules())

    def test_only_unaccepted_files_are_listed_and_a_change_is_named(self):
        a = self.put("a.bin", b"\x00a")
        self.manifest(f"{_sha(a)}  a.bin  # reviewed\n")
        self.assertEqual("", self.listing()[1])
        self.put("a.bin", b"\x00a2")
        _rc, out, err = self.listing()
        self.assertIn("a.bin", out)
        self.assertIn("replaces line 1", err)

    def test_refuses_json(self):
        self.assertEqual(2, ls.main(["--root", str(self.tmp), "--binary-entries", "--json"]))


class BinaryGate(_TreeCase):
    """The four G3 gate rules block, with no warn-only window (the adoption
    grace ended 2026-11-18 and 010/190 removed it). Every other rule is
    untouched by the gate."""

    BLOB = b"\x00\x01 gate fixture"

    def run_main(self, day, *extra):
        out, err = io.StringIO(), io.StringIO()
        with _on(day), contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = ls.main(["--root", str(self.tmp), str(self.tmp),
                          "--terms", str(self.terms), *extra])
        return rc, out.getvalue(), err.getvalue()

    def test_an_unlisted_binary_blocks(self):
        self.put("img.bin", self.BLOB)
        rc, out, _err = self.run_main(_CUTOFF)
        self.assertEqual(1, rc, out)
        self.assertIn("binary-unlisted", out)

    def test_nothing_warns_only_and_the_summary_has_no_grace_field(self):
        self.put("img.bin", self.BLOB)
        _rc, out, _err = self.run_main(_CUTOFF)
        self.assertNotIn("WARNING ONLY until 2026-11-18", out)
        self.assertNotIn("G3 finding(s) warned", out)
        self.assertFalse(hasattr(ls, "BINARY_GRACE_UNTIL"))
        self.assertFalse(hasattr(ls, "in_binary_grace"))

    def test_every_gate_rule_blocks(self):
        self.put("changed.bin", self.BLOB + b"!")
        self.put("meta.png", _png((b"eXIf", b"MM\x00\x2a")))
        self.manifest(f"{_sha(self.BLOB)}  changed.bin  # reviewed fixture\n"
                      f"{_sha(self.BLOB)}  gone.bin  # was a fixture\n")
        rc, out, _err = self.run_main(_CUTOFF)
        self.assertEqual(1, rc, out)
        blocking = out.split("commit blocked.")[1]
        for rule in ("binary-changed", "binary-metadata",
                     "binary-unlisted", "binary-stale-entry"):
            self.assertIn(rule, blocking, rule)

    def test_a_text_metadata_hit_blocks_as_an_ordinary_rule(self):
        data = _png((b"tEXt", b"Author\x00a.b@example.com"))
        self.put("i.png", data)
        rc, out, _err = self.run_main(_CUTOFF)
        self.assertEqual(1, rc, out)
        blocking = out.split("commit blocked.")[1]
        self.assertIn("email", blocking)

    def test_json_lists_a_gate_finding_as_blocking_with_no_grace_block(self):
        self.put("img.bin", self.BLOB)
        rc, out, _err = self.run_main(_CUTOFF, "--json")
        self.assertEqual(1, rc)
        doc = json.loads(out)
        self.assertFalse(doc["clean"])
        self.assertEqual(["binary-unlisted"], [f["rule"] for f in doc["findings"]])
        self.assertNotIn("binary_grace", doc)

    def test_no_command_line_route_softens_the_gate(self):
        # Nothing to pass, so nothing a child's floor overrides could pass.
        for argv in (["--grace-until", "2099-01-01"], ["--grace"], ["--today", "2026-01-01"]):
            with self.subTest(argv=argv), contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as cm:
                    ls.main(["--root", str(self.tmp), *argv])
                self.assertEqual(2, cm.exception.code)


class BinaryNamedSets(_TreeCase):
    """Per-set acceptance: an entry names every metadata set it keeps, one or
    several to a line under the need for exactly those sets (020/440); a set
    present and not named blocks,
    naming the set. All images are synthetic, built from bytes here."""

    ICC = _zlib.compress(b"synthetic colour profile bytes")

    def png_icc(self, *extra):
        return _png((b"iCCP", b"test profile\x00\x00" + self.ICC), *extra)

    def keep(self, rel, data, *sets, file_reason="synthetic image, reviewed"):
        self.put(rel, data)
        d = _sha(data)
        self.manifest(f"{d}  {rel}  # {file_reason}\n"
                      + "".join(f"{d}:{s}  {rel}  # needs {s} for this test\n"
                                for s in sets))

    def test_inspect_media_names_each_set(self):
        import io as _io
        cases = {
            "icc": [self.png_icc(),
                    _jpeg((0xE2, b"ICC_PROFILE\x00\x01\x01" + self.ICC)),
                    _webp((b"VP8X", bytes(10)), (b"ICCP", self.ICC))],
            "exif": [_png((b"eXIf", b"MM\x00\x2a"))],
            "iptc": [_jpeg((0xED, b"Photoshop 3.0\x008BIM")),
                     _png((b"tEXt", b"Raw profile type iptc\x00\n  4\n1c02"))],
            "xmp": [_png((b"iTXt", b"XML:com.adobe.xmp\x00\x00\x00\x00\x00<x/>"))],
            "png-text": [_png((b"tEXt", b"Title\x00a diagram"))],
            "jpeg-comment": [_jpeg((0xFE, b"a comment"))],
            "unknown": [_jpeg((0xE1, b"NotExif\x00")), _png()[:-12]],
            # 115/390: the document sets (fixtures built further down).
            "office-props": [_ooxml({"docProps/core.xml": _core()})],
            "office-custom": [_ooxml({"docProps/custom.xml": _CUSTOM})],
            "office-comments": [_ooxml({"word/comments.xml": _COMMENTS})],
            "pdf-info": [_pdf((2, b"<< /Author (A) >>"))],
        }
        for want, images in cases.items():
            for data in images:
                with self.subTest(set=want, head=data[:4]):
                    _f, _t, found = ls.inspect_media(_io.BytesIO(data))
                    self.assertEqual([want], list(ls.metadata_sets(found)))
        self.assertEqual(set(ls.METADATA_SETS), set(cases))

    def test_naming_only_icc_passes_an_icc_only_image(self):
        self.keep("c.png", self.png_icc(), "icc")
        tally = ls.Tally()
        self.assertEqual([], self.scan(tally=tally))
        self.assertEqual(1, tally.binaries_by_manifest)

    def test_naming_only_icc_blocks_an_image_that_also_carries_exif(self):
        data = self.png_icc((b"eXIf", b"MM\x00\x2a"))
        self.keep("c.png", data, "icc")
        fs = self.scan()
        self.assertEqual(["binary-metadata"], [f.rule for f in fs])
        self.assertTrue(fs[0].excerpt.startswith("exif:"), fs[0].excerpt)
        self.assertNotIn("icc", fs[0].excerpt)

    def test_an_unkept_icc_profile_blocks_too(self):
        self.keep("c.png", self.png_icc())
        fs = self.scan()
        self.assertEqual(["binary-metadata"], [f.rule for f in fs])
        self.assertTrue(fs[0].excerpt.startswith("icc:"))

    def test_each_missing_set_is_its_own_finding(self):
        data = _jpeg((0xE1, b"Exif\x00\x00MM"), (0xED, b"Photoshop 3.0\x008BIM"),
                     (0xFE, b"plain"))
        self.keep("p.jpg", data, "jpeg-comment")
        self.assertEqual(["exif", "iptc"],
                         sorted(f.excerpt.split(":")[0] for f in self.scan()))

    def test_a_set_the_file_lacks_is_a_stale_line(self):
        # Chosen: stale, so blocking. The digest
        # binds the bytes, so the line was wrong when written; and a line per
        # set "just in case" is the blanket acceptance the answer forbids.
        data = self.png_icc()
        self.keep("c.png", data, "icc", "exif")
        fs = self.scan()
        self.assertEqual(["binary-stale-entry"], [f.rule for f in fs])
        self.assertEqual((ls.BINARY_MANIFEST, 3), (fs[0].path, fs[0].line))
        self.assertIn("keeps exif, which these bytes do not carry", fs[0].excerpt)

    def test_one_reason_may_keep_several_named_sets(self):
        data = self.png_icc((b"eXIf", b"MM\x00\x2a"))
        d = _sha(data)
        self.put("m.png", data)
        # Both sets named under one reason: the image passes.
        self.manifest(f"{d}  m.png  # product photo, reviewed\n"
                      f"{d}:exif:unknown,icc  m.png  # print shop needs the camera "
                      "profile and colour profile\n")
        self.assertEqual([], self.rules())
        # Name only one: the other still blocks, by name.
        self.manifest(f"{d}  m.png  # product photo, reviewed\n"
                      f"{d}:icc  m.png  # print colour\n")
        fs = self.scan()
        self.assertEqual(["binary-metadata"], [f.rule for f in fs])
        self.assertIn("exif", fs[0].excerpt)

    def test_kept_text_sets_are_still_scanned(self):
        self.keep("t.png", _png((b"tEXt", b"Author\x00a.b@example.com")), "png-text:Author")
        self.assertEqual(["email"], self.rules())

    def _refused(self, text, needle):
        self.manifest(text)
        with self.assertRaises(ls.BinaryManifestError) as cm:
            ls.load_binary_manifest(self.tmp)
        self.assertIn(needle, str(cm.exception))

    def test_set_line_grammar_is_strict(self):
        d = _sha(b"x")
        e = _sha(b"y")
        self._refused(f"{d}:icc  a.png  # colour accuracy\n", "no file line")
        self._refused(f"{d}  a.png  # ok\n{d}:icc,icc  a.png  # twice\n",
                      "list each metadata set once")
        self._refused(f"{d}  a.png  # ok\n{d}:icc,  a.png  # trailing comma\n",
                      "list each metadata set once")
        self._refused(f"{d}  a.png  # ok\n{d}:icc,colour  a.png  # colour\n",
                      "unknown metadata set colour")
        self._refused(f"{d}  a.png  # ok\n{d}:icc  a.png  # colour\n"
                      f"{d}:exif,icc  a.png  # again\n", "icc in 'a.png' already kept at line 2")
        self._refused(f"{d}  a.png  # ok\n{e}:icc  a.png  # colour\n",
                      "different digest")
        self._refused(f"{d}  a.png  # ok\n{d}:icc  a.png  # colour\n"
                      f"{d}:icc  a.png  # again\n", "already kept at line 2")
        self._refused(f"{d}:binary-metadata  a.png  # the old scope\n",
                      "unknown metadata set binary-metadata")
        self._refused(f"{d}  a.png  # ok\n{d}:icc  a.png\n",
                      "keeping icc in 'a.png' has no stated reason")

    def test_the_files_own_reason_cannot_stand_for_its_metadata(self):
        d = _sha(b"x")
        self._refused(f"# logo, reviewed\n{d}  a.png\n{d}:icc  a.png\n",
                      "needs its own reason")
        self._refused(f"# logo, reviewed\n{d}  a.png\n{d}:icc,exif  a.png\n",
                      "repeats the file line 2's")
        # Mike, 2026-10-19 (020/440): one specific reason may cover several
        # named sets, on one line or shared by two lines.
        self.manifest(f"{d}  a.png  # ok\n{d}:icc  a.png  # print colour\n"
                      f"{d}:exif  a.png  # print colour\n")
        self.assertEqual({"icc", "exif"},
                         set(ls.load_binary_manifest(self.tmp)["a.png"].sets))
        # The same need for the same set in two files is not a blanket.
        self.manifest(f"{d}  a.png  # a\n{d}:icc  a.png  # brand colours\n"
                      f"{d}  b.png  # b\n{d}:icc  b.png  # brand colours\n")
        self.assertEqual({"a.png", "b.png"}, set(ls.load_binary_manifest(self.tmp)))

    def test_binary_entries_prints_reasonless_per_set_lines(self):
        data = self.png_icc((b"eXIf", b"MM\x00\x2a"))
        self.put("c.png", data)
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            self.assertEqual(0, ls.main(["--root", str(self.tmp), "--binary-entries"]))
        d = _sha(data)
        self.assertEqual([f"{d}  c.png", f"{d}:exif:unknown  c.png", f"{d}:icc  c.png"],
                         _bare(out.getvalue()).splitlines())
        self.assertIn("strip every set or field you have no need for", err.getvalue())

    def test_binary_entries_lists_only_the_sets_still_missing(self):
        data = self.png_icc((b"eXIf", b"MM\x00\x2a"))
        self.keep("c.png", data, "icc")
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            ls.main(["--root", str(self.tmp), "--binary-entries"])
        self.assertEqual([f"{_sha(data)}:exif:unknown  c.png"],
                         _bare(out.getvalue()).splitlines())



# ===========================================================================
# 115/090 — rules that are OFF report without blocking.
#
# CONTRACT: Mike's answer (2026-10-16, "Report-only for off rules") lifted the
# EI6 ruling for rules that are off and nothing else: NOTHING THAT BLOCKS
# TODAY STOPS BLOCKING. `BlockingSetPinned` enumerates the rules that blocked
# when the answer was built and asserts each still blocks. A rule leaving this
# list, or one of them starting to report, is a narrowing of the personal-data
# boundary and is the principal's decision (SECRETS.md § The boundary's
# posture), never an edit to make this suite green. Adding a rule is welcome.
# Every fixture is synthetic.
# ===========================================================================
BLOCKING_AT_115_090 = (
    ("private-key-header", "-----BEGIN RSA PRIVATE KEY-----"),
    ("aws-access-key-id", "key AKIAABCDEFGHIJKLMNOP here"),
    ("jwt", "tok eyJhbGciOiJI.eyJzdWIiOiIx.abcdefghij"),
    ("email", "mail jane.doe@example.org now"),
    ("pii-key-context", "dob = 1984-02-29"),
    ("payment-card", "card 4111111111111111 on file"),
    ("iban", "iban GB82WEST12345698765432 x"),
    ("mac-address", "mac aa:bb:cc:dd:ee:ff end"),
    ("ipv4", "gateway 172.16.31.7 is the igw"),
    ("ipv6", "uplink fd00:1234:5678::abcd up"),
    ("nz-bank-account", "acct 12-3456-1234567-00 ok"),
    ("nz-phone", "call 021 123 4567"),
    ("nz-address", "at 12 Cuba Street"),
    ("coordinates", "loc -41.2865, 174.7762 pin"),
    ("nz-ird", "ird 123-456-789 x"),
)
TERM = ("zzzterm", re.compile(r"\bzzzterm\b", re.IGNORECASE))


class BinaryProvenance(_TreeCase):
    """160/980 GM5 (Mike's answer, 2026-11-08): each `.leakscanbinaries` line
    records WHO allowed it and WHEN, per his 2026-10-03 words, not a reason
    alone. A line written before the form existed still loads and WARNS."""

    BLOB = b"\x00provenance fixture"
    PROV = "by=agent session=0123abcd-4567 on=2026-11-09"

    def write(self, text):
        self.put("a.bin", self.BLOB)
        self.manifest(text)
        return ls.load_binary_manifest(self.tmp)

    def test_a_trailing_note_records_who_and_when_apart_from_the_reason(self):
        e = self.write(f"{_sha(self.BLOB)}  a.bin  # {self.PROV} our own diagram\n")["a.bin"]
        self.assertEqual(ls.Provenance("agent", "0123abcd-4567", "2026-11-09"), e.prov)
        self.assertEqual("our own diagram", e.reason)

    def test_the_stanza_may_carry_either_or_both(self):
        d = _sha(self.BLOB)
        e = self.write(f"# our own diagram, looked at\n{d}  a.bin  # {self.PROV}\n")["a.bin"]
        self.assertEqual("our own diagram, looked at", e.reason)
        self.assertEqual("agent", e.prov.by)
        e = self.write(f"# {self.PROV}\n{d}  a.bin  # our own diagram\n")["a.bin"]
        self.assertEqual("our own diagram", e.reason)
        self.assertEqual("0123abcd-4567", e.prov.session)

    def test_who_and_when_alone_are_not_a_reason(self):
        d = _sha(self.BLOB)
        for text in (f"{d}  a.bin  # {self.PROV}\n", f"# {self.PROV}\n{d}  a.bin\n"):
            with self.subTest(text), self.assertRaises(ls.BinaryManifestError) as cm:
                self.write(text)
            self.assertIn("no stated reason", str(cm.exception))

    def test_a_principal_kind_and_a_human_session_parse(self):
        d = _sha(self.BLOB)
        for kind in ("principal-ruled", "principal-answer", "agent"):
            e = self.write(f"{d}  a.bin  # by={kind} session=human on=2026-11-09 fine\n")
            self.assertEqual((kind, "human"), (e["a.bin"].prov.by, e["a.bin"].prov.session))

    def test_a_who_and_when_that_does_not_read_is_a_config_error_not_a_pass(self):
        d = _sha(self.BLOB)
        for why, note in (("by=agent on=2026-11-09", "incomplete who/when"),
                          ("by=robot session=human on=2026-11-09", "not a kind of grant"),
                          ("by=agent session=x on=2026-11-09", "not a session id"),
                          ("by=agent session=human on=2026-13-45", "not a YYYY-MM-DD date"),
                          ("by=CHOOSE session=human on=2026-11-09", "not a kind of grant"),
                          # 160/1080 WM1: forms 3.11+ `fromisoformat` takes
                          # and 3.9 refuses, refused on every interpreter
                          ("by=agent session=human on=20261109", "not a YYYY-MM-DD date"),
                          ("by=agent session=human on=2026-W46-1", "not a YYYY-MM-DD date")):
            with self.subTest(why), self.assertRaises(ls.BinaryManifestError) as cm:
                self.write(f"{d}  a.bin  # {why} the reason\n")
            self.assertIn(note, str(cm.exception))

    def test_two_different_who_and_whens_for_one_line_are_a_config_error(self):
        # 160/1080 WM5: the trailing one used to win, silently.
        d = _sha(self.BLOB)
        other = "by=principal-ruled session=human on=2026-11-01"
        with self.assertRaises(ls.BinaryManifestError) as cm:
            self.write(f"# {other}\n{d}  a.bin  # {self.PROV} our own diagram\n")
        self.assertIn("two different who/whens", str(cm.exception))
        # the same one in both places is not a contradiction
        e = self.write(f"# {self.PROV}\n{d}  a.bin  # {self.PROV} our own diagram\n")
        self.assertEqual("agent", e["a.bin"].prov.by)

    def test_the_blanket_check_compares_reasons_not_who_and_when(self):
        # One stanza over a file line and its set line is one blanket reason
        # even though both lines now also carry a who/when.
        data = _png((b"iCCP", b"p\x00\x00" + _zlib.compress(b"x")))
        self.put("c.png", data)
        d = _sha(data)
        self.manifest(f"# one reason for all\n{d}  c.png  # {self.PROV}\n"
                      f"{d}:icc  c.png  # {self.PROV}\n")
        with self.assertRaises(ls.BinaryManifestError) as cm:
            ls.load_binary_manifest(self.tmp)
        self.assertIn("needs its own reason", str(cm.exception))

    # -- the old, reason-only line: a clear warning, never a silent pass ----

    def test_a_reason_only_line_still_loads_and_warns_by_line(self):
        data = _png((b"iCCP", b"p\x00\x00" + _zlib.compress(b"x")))
        self.put("c.png", data)
        d = _sha(data)
        self.manifest(f"{d}  c.png  # our own logo\n{d}:icc  c.png  # brand colours\n")
        tally = ls.Tally()
        self.assertEqual([], self.scan(tally=tally))     # does not block
        self.assertEqual([1, 2], [w.line for w in tally.provenance_warnings])
        self.assertEqual(ls.PROVENANCE_RULE, tally.provenance_warnings[0].rule)
        self.assertIn("2 manifest line(s) with no who/when warned, not blocking",
                      tally.summary())

    def test_a_line_that_records_who_and_when_does_not_warn(self):
        self.put("a.bin", self.BLOB)
        self.manifest(f"{_sha(self.BLOB)}  a.bin  # {self.PROV} reviewed\n")
        tally = ls.Tally()
        self.assertEqual([], self.scan(tally=tally))
        self.assertEqual([], tally.provenance_warnings)

    def test_the_warning_prints_in_the_run_and_in_json_and_never_moves_the_exit(self):
        self.put("a.bin", self.BLOB)
        self.manifest(f"{_sha(self.BLOB)}  a.bin  # reviewed fixture\n")
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            rc = ls.main(["--root", str(self.tmp), str(self.tmp), "--terms", str(self.terms)])
        self.assertEqual(0, rc, out.getvalue())
        self.assertIn("record a reason but not who allowed them or when", out.getvalue())
        self.assertIn(f"{ls.BINARY_MANIFEST}:1", out.getvalue())
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            rc = ls.main(["--root", str(self.tmp), str(self.tmp), "--terms", str(self.terms),
                          "--json"])
        self.assertEqual(0, rc)
        j = json.loads(out.getvalue())["binary_provenance"]
        self.assertEqual(ls.PROVENANCE_FORM, j["form"])
        self.assertEqual([1], [w["line"] for w in j["warnings"]])

    def test_a_long_list_prints_a_screenful_and_counts_the_rest(self):
        n = ls.PROVENANCE_LIST_CAP + 5
        lines = []
        for i in range(n):
            body = b"\x00body %d" % i
            self.put(f"f{i}.bin", body)
            lines.append(f"{_sha(body)}  f{i}.bin  # fixture {i}\n")
        self.manifest("".join(lines))
        tally = ls.Tally()
        self.assertEqual([], self.scan(tally=tally))
        text = "\n".join(ls.render_provenance(tally.provenance_warnings))
        self.assertEqual(ls.PROVENANCE_LIST_CAP, text.count("[warn]"))
        self.assertIn("…and 5 more, counted but not listed", text)

    # -- the printed lines carry it ---------------------------------------

    def test_the_listing_stub_is_agent_with_the_session_in_a_claude_session(self):
        with unittest.mock.patch.dict(os.environ, {"CLAUDE_CODE_SESSION_ID": "abcd1234-ef"}):
            stub = ls.provenance_stub(_dt.date(2026, 11, 9))
        self.assertEqual("by=agent session=abcd1234-ef on=2026-11-09", stub)

    def test_the_listing_stub_leaves_the_kind_to_a_person(self):
        env = {k: v for k, v in os.environ.items() if k != "CLAUDE_CODE_SESSION_ID"}
        with unittest.mock.patch.dict(os.environ, env, clear=True):
            stub = ls.provenance_stub(_dt.date(2026, 11, 9))
        self.assertEqual("by=CHOOSE session=human on=2026-11-09", stub)
        # ...and the loader refuses it until they choose, and it is no reason.
        self.put("a.bin", self.BLOB)
        self.manifest(f"{_sha(self.BLOB)}  a.bin  # {stub}\n")
        with self.assertRaises(ls.BinaryManifestError) as cm:
            ls.load_binary_manifest(self.tmp)
        self.assertIn("not a kind of grant", str(cm.exception))

    def test_a_printed_line_with_a_reason_added_loads_clean(self):
        self.put("a.bin", self.BLOB)
        out = io.StringIO()
        with unittest.mock.patch.dict(os.environ, {"CLAUDE_CODE_SESSION_ID": "abcd1234-ef"}), \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            ls.main(["--root", str(self.tmp), "--binary-entries"])
        line = out.getvalue().strip()
        self.assertIn("# by=agent session=abcd1234-ef on=", line)
        self.manifest(line + " our own fixture, looked at\n")
        tally = ls.Tally()
        self.assertEqual([], self.scan(tally=tally))
        self.assertEqual([], tally.provenance_warnings)


class BinaryManifestPaths(_TreeCase):
    """160/980 GM6: an entry that can match nothing is a config error at load,
    not a line the inventory carries unremarked."""

    def test_absolute_and_climbing_paths_are_refused_at_load(self):
        d = "0123456789abcdef"
        for path in ("/etc/x.bin", "../x.bin", "a/../../x.bin", "a/../x.bin"):
            with self.subTest(path):
                self.manifest(f"{d}  {path}  # reason\n")
                with self.assertRaises(ls.BinaryManifestError) as cm:
                    ls.load_binary_manifest(self.tmp)
                self.assertIn("not a path inside the repo", str(cm.exception))

    def test_a_dot_slash_path_still_loads(self):
        self.manifest("0123456789abcdef  ./a/x.bin  # reason\n")
        self.assertEqual(["a/x.bin"], list(ls.load_binary_manifest(self.tmp)))

    def test_the_run_exits_two_on_one(self):
        self.manifest("0123456789abcdef  /etc/x.bin  # reason\n")
        rc = ls.main(["--root", str(self.tmp), str(self.tmp), "--terms", str(self.terms)])
        self.assertEqual(2, rc)


class RawXmpProfile(_TreeCase):
    """160/980 GM4 (Mike's answer, 2026-11-08): the raw `xmp` profile in a PNG
    is decoded and scanned like every other XMP form, and one the gate cannot
    read is reported UNREADABLE, never as clean."""

    def raw(self, payload_hex, n=0):
        return _png((b"tEXt", b"Raw profile type xmp\x00" + (f"\nxmp\n  {n}\n" + payload_hex).encode()))

    def test_a_raw_profile_xmp_packet_is_text_scanned_kept_or_not(self):
        pkt = _xmp(body="<dc:creator>a.b@example.com</dc:creator>")
        data = self.raw(pkt.hex(), len(pkt))
        self.put("r.png", data)
        self.manifest(f"{_sha(data)}  r.png  # synthetic image, reviewed\n"
                      f"{_sha(data)}:xmp:dc:creator  r.png  # the credit line\n")
        fs = self.scan()
        self.assertEqual(["email"], [f.rule for f in fs])
        self.assertIn("hex-encoded binary profile", fs[0].where)

    def test_the_same_address_is_found_in_every_xmp_form(self):
        pkt = _xmp(body="<dc:creator>a.b@example.com</dc:creator>")
        forms = {"raw.png": self.raw(pkt.hex(), len(pkt)),
                 "x.webp": _webp((b"VP8 ", b"\x00" * 10), (b"XMP ", pkt)),
                 "x.jpg": _jpeg((0xE1, ls._XMP_NS + pkt)),
                 "i.png": _png((b"iTXt", b"XML:com.adobe.xmp\x00\x00\x00\x00\x00" + pkt))}
        for rel, data in forms.items():
            with self.subTest(rel):
                self.put(rel, data)
                fs = ls.scan_paths([self.tmp / rel], self.tmp, [], frozenset())
                self.assertIn("email", [f.rule for f in fs])

    def test_an_undecodable_raw_profile_is_reported_unreadable_and_blocks(self):
        data = self.raw("zz not hex at all")
        self.put("r.png", data)
        self.manifest(f"{_sha(data)}  r.png  # synthetic image, reviewed\n")
        fs = self.scan()
        self.assertEqual(["binary-metadata"], [f.rule for f in fs])
        self.assertIn("UNREADABLE", fs[0].excerpt)
        self.assertIn("xmp:unknown", fs[0].excerpt)
        # Keeping it is a deliberate, named line, and it stays reported.
        self.manifest(f"{_sha(data)}  r.png  # synthetic image, reviewed\n"
                      f"{_sha(data)}:xmp:unknown  r.png  # the profile is a vendor blob\n")
        self.assertEqual([], self.scan())

    def test_an_undecodable_exif_or_iptc_raw_profile_is_unreadable_too(self):
        for kind in ("exif", "iptc"):
            with self.subTest(kind):
                data = _png((b"tEXt", f"Raw profile type {kind}\x00\n{kind}\n  4\nzz".encode()))
                self.put(f"{kind}.png", data)
                self.manifest("")
                fs = [f for f in self.scan() if f.path == f"{kind}.png"]
                self.assertTrue(any("UNREADABLE" in f.excerpt for f in fs), fs)


class _CliCase(unittest.TestCase):
    """A temp tree and an in-process `main`, with a term list kept OUTSIDE the
    tree so the list cannot hit itself."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        cfg = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, cfg, ignore_errors=True)
        self.terms = cfg / "terms.txt"
        self.terms.write_text("zzzterm\n")

    def run_cli(self, text, *argv):
        (self.tmp / "f.txt").write_text(text + "\n")
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = ls.main(["--root", str(self.tmp), str(self.tmp),
                          "--terms", str(self.terms), *argv])
        return rc, out.getvalue()

    def run_json(self, text, *argv):
        rc, out = self.run_cli(text, "--json", *argv)
        return rc, json.loads(out)


class BlockingSetPinned(_CliCase):
    """The blocking set cannot shrink (115/090)."""

    def test_every_rule_that_blocked_is_still_a_blocking_rule(self):
        names = {p.name for p in ls.STRUCTURAL}
        for rule, _text in BLOCKING_AT_115_090:
            self.assertIn(rule, names, f"{rule} left the structural rule set")
            self.assertNotIn(rule, ls.WITHDRAWN_NAMES)
            self.assertTrue(ls.blocks(rule), rule)
        self.assertTrue(ls.blocks("local-term"))
        # A withdrawn rule is a NEW, report-only rule; it never takes the
        # place of one that blocked.
        self.assertFalse(names & ls.WITHDRAWN_NAMES)
        self.assertEqual(set(ls.BINARY_RULES) & ls.WITHDRAWN_NAMES, set())

    def test_every_structural_rule_is_pinned(self):
        # 994 LO7: a rule added later and then withdrawn would narrow the
        # blocking set with the suite green, so a new rule arrives with its
        # fixture here.
        self.assertEqual({p.name for p in ls.STRUCTURAL},
                         {r for r, _t in BLOCKING_AT_115_090})

    def test_every_pinned_rule_blocks_its_fixture(self):
        for rule, text in BLOCKING_AT_115_090:
            with self.subTest(rule=rule):
                fs = scan(text)
                self.assertIn(rule, blocking(fs))
                rc, out = self.run_json(text)
                self.assertEqual(1, rc)
                self.assertIn(rule, {f["rule"] for f in out["findings"]})
                self.assertEqual(0, out["counts"]["advisory"])

    def test_disabling_every_other_rule_leaves_each_one_blocking(self):
        every = [r for r, _t in BLOCKING_AT_115_090]
        for rule, text in BLOCKING_AT_115_090:
            with self.subTest(rule=rule):
                others = ",".join(r for r in every if r != rule)
                rc, out = self.run_json(text, "--disable", others)
                self.assertEqual(1, rc)
                self.assertIn(rule, {f["rule"] for f in out["findings"]})

    def test_the_term_list_blocks_with_every_structural_rule_disabled(self):
        every = ",".join(r for r, _t in BLOCKING_AT_115_090)
        rc, out = self.run_json("zzzterm at 172.16.31.7", "--disable", every)
        self.assertEqual(1, rc)
        self.assertEqual(["local-term"], [f["rule"] for f in out["findings"]])

    def test_a_binary_gate_finding_is_built_blocking(self):
        (self.tmp / "b.bin").write_bytes(b"\x00\x01binary")
        fs = ls.scan_paths([self.tmp], self.tmp, [])
        self.assertTrue(fs)
        self.assertTrue(all(f.blocks for f in fs if f.rule in ls.BINARY_RULES))

    def test_a_finding_that_does_not_say_blocks(self):
        self.assertTrue(ls.Finding("p", 1, "email", "structural", "high", "x").blocks)


class CoverageLine(_CliCase):
    """115/130: the run says how many files it read and how many lines (or
    binaries) a rule evaluated, on the blocked path as on the clean one; the
    exit codes are the ones the same runs already had."""

    def test_a_clean_run_counts_the_file_and_its_lines(self):
        rc, out = self.run_cli("one\ntwo")
        self.assertEqual(0, rc)
        self.assertIn("  coverage: 1 file(s) opened \u00b7 2 line(s)/binary "
                      "file(s) checked", out)
        self.assertNotIn("scanned nothing", out)

    def test_the_blocked_path_prints_it_and_still_exits_1(self):
        rc, out = self.run_cli("gateway 172.16.31.7 here")
        self.assertEqual(1, rc)
        self.assertIn("ipv4", out)
        self.assertIn("  coverage: 1 file(s) opened \u00b7 1 line(s)/binary "
                      "file(s) checked", out)

    def test_a_run_over_an_empty_tree_says_scanned_nothing_and_exits_0(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), \
                contextlib.redirect_stderr(io.StringIO()):
            rc = ls.main(["--root", str(self.tmp), str(self.tmp),
                          "--terms", str(self.terms)])
        self.assertEqual(0, rc)
        self.assertIn("coverage: 0 file(s) opened", out.getvalue())
        self.assertIn("scanned nothing", out.getvalue())

    def test_a_binary_gated_is_not_scanned_nothing(self):
        (self.tmp / "b.bin").write_bytes(b"\x00\x01binary")
        out = io.StringIO()
        with contextlib.redirect_stdout(out), \
                contextlib.redirect_stderr(io.StringIO()):
            ls.main(["--root", str(self.tmp), str(self.tmp),
                     "--terms", str(self.terms)])
        self.assertIn("coverage: 1 file(s) opened \u00b7 1 line(s)/binary "
                      "file(s) checked", out.getvalue())
        self.assertNotIn("scanned nothing", out.getvalue())

    def test_the_staged_plane_counts_the_added_lines(self):
        subprocess.run(["git", "-C", str(self.tmp), "init", "-q"], check=True)
        (self.tmp / "a.md").write_text("one\ntwo\nthree\n")
        subprocess.run(["git", "-C", str(self.tmp), "add", "--", "a.md"],
                       check=True)
        out = io.StringIO()
        old = os.getcwd()
        os.chdir(self.tmp)
        try:
            with contextlib.redirect_stdout(out), \
                    contextlib.redirect_stderr(io.StringIO()):
                rc = ls.main(["--staged", "--root", str(self.tmp),
                              "--terms", str(self.terms)])
        finally:
            os.chdir(old)
        self.assertEqual(0, rc)
        self.assertIn("coverage: 1 file(s) opened \u00b7 3 line(s)/binary "
                      "file(s) checked", out.getvalue())

    def test_json_carries_the_same_coverage(self):
        rc, out = self.run_json("one\ntwo")
        self.assertEqual({"files_opened": 1,
                          "lines_and_binaries_checked": 2,
                          "scanned_nothing": False,
                          "lines_read": 2, "binaries_checked": 0},
                         out["coverage"])


class ThreeStateVerdict(_CliCase):
    """020/040: clean, all accepted and blocked are three states; the exit code
    keeps two. `clean` in --json keeps its meaning beside the new `verdict`."""

    MARKED = "a.b@example.org  # leakscan:allow:email: documented example"

    def test_nothing_found_is_clean(self):
        rc, out = self.run_cli("plain words")
        self.assertEqual(0, rc)
        self.assertIn("✓ leakscan clean", out)
        rc, doc = self.run_json("plain words")
        self.assertEqual((0, "clean", 0, True),
                         (rc, doc["verdict"], doc["accepted"], doc["clean"]))

    def test_everything_excused_is_all_accepted_and_still_exits_0(self):
        rc, out = self.run_cli(self.MARKED)
        self.assertEqual(0, rc)
        self.assertIn("✓ leakscan all accepted", out)
        self.assertNotIn("leakscan clean", out)
        self.assertIn("1 by allow-marker", out.splitlines()[0])
        rc, doc = self.run_json(self.MARKED)
        self.assertEqual(0, rc)
        self.assertEqual("accepted", doc["verdict"])
        self.assertEqual(1, doc["accepted"])
        # `clean` keeps its meaning (nothing blocks) for existing consumers.
        self.assertTrue(doc["clean"])
        self.assertFalse(doc["blocked"])
        self.assertEqual(1, doc["suppressed"]["by_allow_marker"])

    def test_a_live_finding_is_blocked_and_exits_1(self):
        rc, out = self.run_cli("a.b@example.org")
        self.assertEqual(1, rc)
        self.assertIn("✗ leakscan: 1 finding(s)", out)
        rc, doc = self.run_json("a.b@example.org")
        self.assertEqual((1, "blocked", False), (rc, doc["verdict"], doc["clean"]))

    def test_one_live_finding_among_excused_ones_is_blocked(self):
        text = self.MARKED + "\nc.d@example.org"
        rc, doc = self.run_json(text)
        self.assertEqual((1, "blocked", 1), (rc, doc["verdict"], doc["accepted"]))

    def test_an_ignored_file_makes_the_run_accepted(self):
        (self.tmp / ".leakscanignore").write_text("# a reasoned fixture exemption\nf.txt\n")
        rc, out = self.run_cli("a.b@example.org")
        self.assertEqual(0, rc)
        self.assertIn("1 file(s) by .leakscanignore", out.splitlines()[0])
        rc, doc = self.run_json("a.b@example.org")
        self.assertEqual(("accepted", 1), (doc["verdict"], doc["accepted"]))

    def test_a_disabled_rule_alone_stays_clean(self):
        rc, doc = self.run_json("gateway 172.16.31.7 here", "--disable", "ipv4")
        self.assertEqual((0, "clean", 0), (rc, doc["verdict"], doc["accepted"]))


class DisabledClassReports(_CliCase):
    """A class a repo turns off with `--disable` reports without blocking."""

    def test_a_disabled_class_alone_exits_clean_and_is_listed(self):
        rc, out = self.run_cli("gateway 172.16.31.7 here", "--disable", "ipv4")
        self.assertEqual(0, rc)
        self.assertIn("✓ leakscan clean", out)
        self.assertIn("  leakscan advisory: 1 finding(s) — reported, not blocking.", out)
        self.assertIn("🟡 REPORT-ONLY FINDINGS", out)
        self.assertRegex(out, r"f\.txt:1  \[advisory/structural\] ipv4 → .*\[leakscan:ipv4\]")

    def test_json_keeps_blocking_and_report_only_apart(self):
        rc, out = self.run_json("172.16.31.7 and a.b@example.org", "--disable", "ipv4")
        self.assertEqual(1, rc)
        self.assertEqual(["email"], [f["rule"] for f in out["findings"]])
        self.assertEqual(["ipv4"], [f["rule"] for f in out["advisory"]["findings"]])
        self.assertEqual({"blocking": 1, "advisory": 1}, out["counts"])
        self.assertFalse(out["clean"])
        self.assertTrue(out["blocked"])
        self.assertEqual("advisory", out["advisory"]["findings"][0]["response"])

    def test_clean_keeps_its_meaning_on_a_report_only_run(self):
        rc, out = self.run_json("gateway 172.16.31.7 here", "--disable", "ipv4")
        self.assertEqual(0, rc)
        self.assertTrue(out["clean"])
        self.assertFalse(out["blocked"])
        self.assertEqual([], out["findings"])

    def test_the_count_line_prints_its_zero(self):
        rc, out = self.run_cli("nothing here")
        self.assertEqual(0, rc)
        self.assertIn("  leakscan advisory: 0 finding(s) — reported, not blocking.", out)
        self.assertNotIn("REPORT-ONLY", out)

    def test_a_blocking_run_still_counts_report_only_findings(self):
        rc, out = self.run_cli("172.16.31.7 and a.b@example.org", "--disable", "ipv4")
        self.assertEqual(1, rc)
        self.assertIn("✗ leakscan: 1 finding(s) — commit blocked.", out)
        self.assertIn("  leakscan advisory: 1 finding(s) — reported, not blocking.", out)

    def test_a_marker_exempts_a_report_only_hit_and_is_counted(self):
        tally = ls.Tally(disabled_rules=("ipv4",))
        fs = ls.scan_text("t", "172.16.31.7  # leakscan:allow:ipv4: fixture", [],
                          frozenset({"ipv4"}), tally)
        self.assertEqual([], fs)
        self.assertEqual({"ipv4": 1}, tally.by_marker)

    def test_path_names_report_too(self):
        (self.tmp / "host-172.16.31.7.txt").write_text("x\n")
        fs = ls.scan_paths([self.tmp], self.tmp, [], frozenset({"ipv4"}))
        self.assertEqual([("ipv4", "advisory", 0)],
                         [(f.rule, f.response, f.line) for f in fs])

    def test_report_only_findings_past_the_cap_never_move_the_exit_code(self):
        from unittest import mock
        text = "\n".join(f"10.0.0.{i}" for i in range(1, 6))
        with mock.patch.object(ls, "MAX_MATERIALIZED_FINDINGS", 2):
            rc, out = self.run_json(text, "--disable", "ipv4")
        self.assertEqual(0, rc)
        self.assertEqual(0, out["findings_over_cap"])
        self.assertEqual(3, out["advisory"]["over_cap"])
        self.assertEqual({"blocking": 0, "advisory": 5}, out["counts"])

    def test_floor_reads_the_count(self):
        import floor
        _rc, out = self.run_cli("10.0.0.1\n10.0.0.2", "--disable", "ipv4")
        self.assertEqual(2, floor._read_advisory_count(out, "leakscan"))

    def test_a_disabled_class_reports_inside_image_metadata(self):
        # 994 LO3: the metadata reader passes `disabled` through; pinned so a
        # call site that drops it cannot pass the suite.
        data = _png((b"tEXt", b"Comment\x00gateway 172.16.31.7"))
        (self.tmp / "i.png").write_bytes(data)
        d = _sha(data)
        (self.tmp / ls.BINARY_MANIFEST).write_text(
            f"{d}  i.png  # synthetic test image, reviewed\n"
            f"{d}:png-text:Comment  i.png  # test needs the set\n")
        fs = ls.scan_paths([self.tmp / "i.png"], self.tmp, [],
                           frozenset({"ipv4"}))
        self.assertEqual([("ipv4", "advisory")],
                         [(f.rule, f.response) for f in fs])
        fs = ls.scan_paths([self.tmp / "i.png"], self.tmp, [], frozenset())
        self.assertEqual([("ipv4", "block")],
                         [(f.rule, f.response) for f in fs])


class WithdrawnRuleReports(_CliCase):
    """A withdrawn rule (the G1 diagnosis key) reports without blocking."""

    def test_the_diagnosis_key_reports(self):
        for text in ("diagnosis: Foobaritis", "Diagnoses = 'Foo-bar'",
                     "patientDiagnosis: Foobaritis"):
            with self.subTest(text=text):
                fs = scan(text)
                self.assertEqual((set(), {"diagnosis-key"}),
                                 (blocking(fs), reporting(fs)))

    def test_placeholders_are_suppressed_as_for_the_key_context_rule(self):
        self.assertEqual([], scan("diagnosis: <redacted>"))
        self.assertEqual([], scan("diagnosis: example"))

    def test_prose_without_a_key_shape_is_not_a_hit(self):
        self.assertEqual([], scan("the diagnosis was a stale cache"))

    def test_it_exits_clean_and_is_counted(self):
        rc, out = self.run_cli("diagnosis: Foobaritis")
        self.assertEqual(0, rc)
        self.assertIn("  leakscan advisory: 1 finding(s) — reported, not blocking.", out)
        self.assertIn("diagnosis-key", out)

    def test_disable_cannot_name_a_withdrawn_rule(self):
        # 994 LO4: exit 2 alone is also what an unknown name gets, so the
        # withdrawn-rule refusal is pinned by its own wording.
        (self.tmp / "f.txt").write_text("x\n")
        err = io.StringIO()
        with contextlib.redirect_stdout(io.StringIO()), \
                contextlib.redirect_stderr(err):
            rc = ls.main(["--root", str(self.tmp), str(self.tmp),
                          "--terms", str(self.terms),
                          "--disable", "diagnosis-key"])
        self.assertEqual(2, rc)
        self.assertIn("a withdrawn rule already reports without blocking",
                      err.getvalue())
        self.assertIn("--disable never silences a report", err.getvalue())

    def test_a_scoped_marker_exempts_it(self):
        tally = ls.Tally()
        self.assertEqual([], ls.scan_text(
            "t", "diagnosis: Foobaritis  # leakscan:allow:diagnosis-key: fixture",
            [], frozenset(), tally))
        self.assertEqual({"diagnosis-key": 1}, tally.by_marker)



# ===========================================================================
# G3 documents (115/390): Office Open XML and PDF metadata. Every fixture is
# built here from bytes (a zip made with zipfile, a PDF typed out), never a
# real file; every name and address in them is fictional.
# ===========================================================================
import zipfile as _zipfile  # noqa: E402

_CT_NS = b"http://schemas.openxmlformats.org/package/2006/content-types"
_CORE_TYPE = b"application/vnd.openxmlformats-package.core-properties+xml"


def _content_types(*overrides):
    body = b"".join(b'<Override PartName="/%s" ContentType="%s"/>' % (n, t)
                    for n, t in overrides)
    return (b'<?xml version="1.0" encoding="UTF-8"?><Types xmlns="' + _CT_NS + b'">'
            b'<Default Extension="xml" ContentType="application/xml"/>' + body
            + b"</Types>")


def _core(creator=b"Kiri Example", modified_by=b"", title=b"Plan"):
    return (b'<?xml version="1.0"?><cp:coreProperties xmlns:cp="http://schemas.'
            b'openxmlformats.org/package/2006/metadata/core-properties" '
            b'xmlns:dc="http://purl.org/dc/elements/1.1/">'
            b"<dc:creator>" + creator + b"</dc:creator>"
            b"<cp:lastModifiedBy>" + modified_by + b"</cp:lastModifiedBy>"
            b"<dc:title>" + title + b"</dc:title>"
            b"<dcterms:created xmlns:dcterms=\"http://purl.org/dc/terms/\">"
            b"2026-01-01T00:00:00Z</dcterms:created></cp:coreProperties>")


_APP = (b'<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/'
        b'extended-properties" xmlns:vt="v"><Application>Writer</Application>'
        b"<Company>Fictional Widgets</Company><Manager>Aroha Sample</Manager>"
        b"<TitlesOfParts><vt:vector><vt:lpstr>Sheet1</vt:lpstr>"
        b"<vt:lpstr>Budget</vt:lpstr></vt:vector></TitlesOfParts></Properties>")
_CUSTOM = (b'<Properties xmlns:vt="v"><property fmtid="{x}" pid="2" '
           b'name="Client Name"><vt:lpwstr>Imaginary Ltd</vt:lpwstr></property>'
           b'<property fmtid="{x}" pid="3" name="Ref"><vt:i4>7</vt:i4></property>'
           b"</Properties>")
_COMMENTS = (b'<w:comments xmlns:w="w"><w:comment w:id="0" w:author="Kiri Example" '
             b'w:initials="KE"><w:p><w:r><w:t>mail kiri.example@example.org '
             b"about it</w:t></w:r></w:p></w:comment></w:comments>")


def _ooxml(parts, content_types=None, method=_zipfile.ZIP_DEFLATED):
    buf = io.BytesIO()
    with _zipfile.ZipFile(buf, "w", method) as z:
        if content_types is not False:
            z.writestr("[Content_Types].xml", content_types or _content_types())
        for name, data in parts.items():
            z.writestr(name, data)
    return buf.getvalue()


def _pdf(*objects, trailer=b"<< /Root 1 0 R /Info 2 0 R >>"):
    """A small PDF: the binary comment real writers put there (bytes above 127
    and no NUL, 160/1600 DR1), the objects as given (`(number, body bytes)`),
    and a trailer."""
    out = b"%PDF-1.7\n%\xe2\xe3\xcf\xd3\n1 0 obj\n<< /Type /Catalog >>\nendobj\n"
    for num, body in objects:
        out += b"%d 0 obj\n" % num + body + b"\nendobj\n"
    return out + b"trailer\n" + trailer + b"\nstartxref\n0\n%%EOF\n"


def _objstm(objects):
    """An object stream holding `(number, body)` pairs, FlateDecode."""
    head, body = b"", b""
    for num, data in objects:
        head += b"%d %d " % (num, len(body))
        body += data + b" "
    comp = _zlib.compress(head + body)
    return (b"<< /Type /ObjStm /N %d /First %d /Filter /FlateDecode /Length %d >>\n"
            b"stream\n" % (len(objects), len(head), len(comp)) + comp + b"\nendstream")


_XMP_PACKET = (b'<?xpacket begin="" id="W5M0MpCehiHzreSzNTczkc9d"?><x:xmpmeta '
               b'xmlns:x="adobe:ns:meta/"><rdf:RDF xmlns:rdf="http://www.w3.org/'
               b'1999/02/22-rdf-syntax-ns#"><rdf:Description xmlns:dc="http://'
               b'purl.org/dc/elements/1.1/"><dc:creator>Kiri Example</dc:creator>'
               b'</rdf:Description></rdf:RDF></x:xmpmeta><?xpacket end="w"?>')


def _inspect(data):
    return ls.inspect_media_fields(io.BytesIO(data))


def _keys(fields, name):
    return sorted({k for s, _l, ks in fields if s == name for k in ks})


class OfficeReader(unittest.TestCase):
    """The Office read: the properties that name a person or organisation, the
    custom properties and the comment parts, each a named set."""

    def test_core_and_app_people_fields_are_read_by_name(self):
        fmt, texts, found, fields = _inspect(_ooxml({
            "docProps/core.xml": _core(modified_by=b"Aroha Sample"),
            "docProps/app.xml": _APP}))
        self.assertEqual("ooxml", fmt)
        self.assertEqual(["office-props:Company", "office-props:Manager",
                          "office-props:creator", "office-props:lastModifiedBy"],
                         _keys(fields, "office-props"))
        # The title, the application and the sheet names are scanned, not gated.
        joined = "\n".join(t for _l, t in texts)
        for value in ("title: Plan", "Application: Writer", "Budget"):
            self.assertIn(value, joined)

    def test_an_empty_people_field_carries_nothing(self):
        _f, _t, found, fields = _inspect(_ooxml({
            "docProps/core.xml": _core(creator=b"", modified_by=b"  ")}))
        self.assertEqual([], _keys(fields, "office-props"))
        self.assertNotIn("office-props", [s for s, _l in found])

    def test_custom_properties_are_fields_named_by_the_file(self):
        _f, texts, _found, fields = _inspect(_ooxml({"docProps/custom.xml": _CUSTOM}))
        self.assertEqual(["office-custom:Client%20Name", "office-custom:Ref"],
                         _keys(fields, "office-custom"))
        self.assertIn("Client Name: Imaginary Ltd", "\n".join(t for _l, t in texts))

    def test_comments_are_one_set_and_their_text_and_authors_are_scanned(self):
        _f, texts, found, fields = _inspect(_ooxml({"word/comments.xml": _COMMENTS}))
        self.assertIn(("office-comments", "Office word/comments.xml"), found)
        self.assertEqual([], [f for f in fields if f[0] == "office-comments"])
        text = "\n".join(t for _l, t in texts)
        self.assertIn("author: Kiri Example", text)
        rules = [f.rule for _l, t in texts for f in ls.scan_text("t", t, [])]
        self.assertIn("email", rules)

    def test_a_part_is_found_by_its_declared_content_type_too(self):
        ct = _content_types((b"meta/who.xml", _CORE_TYPE))
        _f, _t, _found, fields = _inspect(_ooxml({"meta/who.xml": _core()}, ct))
        self.assertEqual(["office-props:creator"], _keys(fields, "office-props"))

    def test_a_zip_that_is_not_an_office_file_is_not_read(self):
        fmt, texts, found, fields = _inspect(_ooxml({"a.txt": b"hello"},
                                                    content_types=False))
        self.assertEqual((None, [], [], []), (fmt, texts, found, fields))

    def test_too_many_members_is_unknown_before_the_member_list_is_built(self):
        data = _ooxml({f"x/{i}.xml": b"<a/>" for i in range(20)})
        with unittest.mock.patch.object(ls, "_ZIP_MAX_MEMBERS", 8), \
                unittest.mock.patch.object(_zipfile, "ZipFile",
                                           side_effect=AssertionError("opened")):
            fmt, _t, found, _fields = _inspect(data)
        self.assertEqual("zip", fmt)
        self.assertEqual(["unknown"], [s for s, _l in found])
        self.assertIn("past the 8 cap", found[0][1])

    def test_a_huge_declared_uncompressed_size_is_unknown(self):
        data = _ooxml({"docProps/core.xml": _core()})
        with unittest.mock.patch.object(ls, "_ZIP_MAX_UNCOMPRESSED", 64):
            fmt, texts, found, _fields = _inspect(data)
        self.assertEqual("ooxml", fmt)
        self.assertEqual(["unknown"], [s for s, _l in found])
        self.assertEqual([], texts)

    def test_a_member_that_inflates_past_the_cap_is_unknown_not_read(self):
        bomb = (b'<cp:coreProperties xmlns:cp="c" xmlns:dc="d"><dc:creator>'
                + b" " * (ls.META_SEGMENT_CAP + 10) + b"x</dc:creator></cp:coreProperties>")
        data = _ooxml({"docProps/core.xml": bomb})
        self.assertLess(len(data), 64 * 1024)          # tiny on disk
        _f, texts, _found, fields = _inspect(data)
        self.assertEqual(["office-props:unknown"], _keys(fields, "office-props"))
        self.assertEqual([], texts)

    def test_malformed_xml_is_unknown(self):
        _f, _t, _found, fields = _inspect(_ooxml({
            "docProps/core.xml": b"<cp:coreProperties><dc:creator>x</oops>"}))
        self.assertEqual(["office-props:unknown"], _keys(fields, "office-props"))
        _f, _t, found, _fields = _inspect(_ooxml({"word/comments.xml": b"<a><b></a>"}))
        self.assertEqual(["office-comments", "unknown"], sorted(s for s, _l in found))

    def test_a_doctype_or_entity_is_refused_and_never_expanded(self):
        laughs = (b'<?xml version="1.0"?><!DOCTYPE x [<!ENTITY a "aaaaaaaaaa">'
                  + b"".join(b'<!ENTITY %c "&%c;&%c;&%c;&%c;&%c;&%c;&%c;&%c;&%c;&%c;">'
                             % ((98 + i,) + (97 + i,) * 10) for i in range(9))
                  + b']><cp:coreProperties xmlns:cp="c" xmlns:dc="d"><dc:creator>&j;'
                  b"</dc:creator></cp:coreProperties>")
        _f, texts, _found, fields = _inspect(_ooxml({"docProps/core.xml": laughs}))
        self.assertEqual(["office-props:unknown"], _keys(fields, "office-props"))
        self.assertEqual([], texts)

    def test_an_encrypted_member_is_unknown(self):
        data = bytearray(_ooxml({"docProps/core.xml": _core()},
                                method=_zipfile.ZIP_STORED))
        # Set the encryption flag on the member in its local header (flags at
        # +6) and its central-directory header (flags at +8).
        name = b"docProps/core.xml"
        local = data.find(name)
        central = data.find(name, local + 1)
        data[data.rfind(b"PK\x03\x04", 0, local) + 6] |= 0x01
        data[data.rfind(b"PK\x01\x02", 0, central) + 8] |= 0x01
        _f, _t, _found, fields = _inspect(bytes(data))
        self.assertEqual(["office-props:unknown"], _keys(fields, "office-props"))

    def test_a_truncated_zip_is_unknown(self):
        data = _ooxml({"docProps/core.xml": _core()})
        fmt, _t, found, _fields = _inspect(data[: len(data) // 2])
        self.assertEqual("zip", fmt)
        self.assertEqual(["unknown"], [s for s, _l in found])


class PdfReader(unittest.TestCase):
    """The PDF metadata slice: the Info dictionary and XMP, read in bounded
    windows, never the page text."""

    INFO = (b"<< /Author (Kiri Example) /Producer (Writer) /Title (Plan \\(draft\\)) "
            b"/ClientRef <FEFF0041006E> /Nested << /A [1 2 (x)] >> >>")

    def test_author_and_custom_keys_gate_and_every_string_is_scanned(self):
        fmt, texts, found, fields = _inspect(_pdf((2, self.INFO)))
        self.assertEqual("pdf", fmt)
        self.assertEqual(["pdf-info:Author", "pdf-info:ClientRef", "pdf-info:Nested"],
                         _keys(fields, "pdf-info"))
        text = "\n".join(t for _l, t in texts)
        for value in ("Author: Kiri Example", "Producer: Writer",
                      "Title: Plan (draft)", "ClientRef: An"):
            self.assertIn(value, text)

    def test_a_well_formed_date_is_not_scanned_and_anything_else_there_is(self):
        info = (b"<< /CreationDate (D:20260101093000+13'00') /ModDate (D:20260101093000Z00'00')"
                b" /Producer (W) >>")
        _f, texts, _found, _fields = _inspect(_pdf((2, info)))
        self.assertEqual([("PDF Info dictionary", "Producer: W")], texts)
        _f, texts, _found, _fields = _inspect(_pdf((2, b"<< /ModDate (call 021 555 1234) >>")))
        self.assertEqual([("PDF Info dictionary", "ModDate: call 021 555 1234")], texts)

    def test_standard_keys_alone_do_not_gate(self):
        _f, texts, found, _fields = _inspect(_pdf((2, b"<< /Producer (W) /CreationDate (D:2026) >>")))
        self.assertNotIn("pdf-info", [s for s, _l in found])
        self.assertTrue(texts)

    def test_an_empty_author_carries_nothing_and_a_reference_is_unread(self):
        _f, _t, _found, fields = _inspect(_pdf((2, b"<< /Author () /Owner 9 0 R >>")))
        self.assertEqual(["pdf-info:Owner"], _keys(fields, "pdf-info"))

    def test_info_inside_an_object_stream_is_read(self):
        data = _pdf((3, _objstm([(2, self.INFO)])),
                    trailer=b"<< /Root 1 0 R /Info 2 0 R >>")
        _f, _t, _found, fields = _inspect(data)
        self.assertIn("pdf-info:Author", _keys(fields, "pdf-info"))

    def test_the_newest_trailer_names_the_info_object(self):
        data = _pdf((2, b"<< /Producer (old) >>"), (5, b"<< /Author (Kiri Example) >>"),
                    trailer=b"<< /Info 2 0 R >>\n%%EOF\ntrailer\n<< /Info 5 0 R >>")
        _f, _t, _found, fields = _inspect(data)
        self.assertEqual(["pdf-info:Author"], _keys(fields, "pdf-info"))

    def test_windows_see_a_match_that_straddles_their_edge(self):
        data = _pdf((2, self.INFO))
        with unittest.mock.patch.object(ls, "_PDF_WINDOW", 37), \
                unittest.mock.patch.object(ls, "_PDF_OVERLAP", 40):
            _f, _t, _found, fields = _inspect(data)
        self.assertIn("pdf-info:Author", _keys(fields, "pdf-info"))

    def test_an_info_reference_that_resolves_to_nothing_is_unknown(self):
        _f, _t, _found, fields = _inspect(_pdf((4, b"<< >>")))
        self.assertEqual(["pdf-info:unknown"], _keys(fields, "pdf-info"))

    def test_an_unterminated_info_dictionary_is_unknown(self):
        _f, texts, _found, fields = _inspect(_pdf((2, b"<< /Author (Kiri ")))
        self.assertEqual(["pdf-info:unknown"], _keys(fields, "pdf-info"))

    def test_an_encrypted_pdf_is_unknown_and_not_parsed(self):
        data = _pdf((2, self.INFO), trailer=b"<< /Info 2 0 R /Encrypt 9 0 R >>")
        _f, texts, found, fields = _inspect(data)
        self.assertEqual(["unknown"], [s for s, _l in found])
        self.assertEqual(([], []), (texts, fields))

    def test_an_xmp_packet_is_the_xmp_set_read_by_field(self):
        _f, texts, _found, fields = _inspect(_pdf((2, b"<< >>"), (4, _XMP_PACKET)))
        self.assertEqual(["xmp:dc:creator"], _keys(fields, "xmp"))
        self.assertTrue(any("Kiri Example" in t for _l, t in texts))

    def test_a_compressed_metadata_stream_is_inflated_and_read(self):
        comp = _zlib.compress(_XMP_PACKET.replace(b"<?xpacket", b"<?xpkt"))
        stream = (b"<< /Type /Metadata /Subtype /XML /Filter /FlateDecode /Length %d >>\n"
                  b"stream\n" % len(comp) + comp + b"\nendstream")
        _f, _t, _found, fields = _inspect(_pdf((2, b"<< >>"), (6, stream)))
        self.assertEqual(["xmp:dc:creator"], _keys(fields, "xmp"))

    def test_a_metadata_stream_that_inflates_past_the_cap_is_unknown(self):
        comp = _zlib.compress(b" " * (ls.META_SEGMENT_CAP + 10))
        stream = (b"<< /Type /Metadata /Subtype /XML /Filter /FlateDecode /Length %d >>\n"
                  b"stream\n" % len(comp) + comp + b"\nendstream")
        _f, _t, _found, fields = _inspect(_pdf((2, b"<< >>"), (6, stream)))
        self.assertEqual(["xmp:unknown"], _keys(fields, "xmp"))

    def test_a_packet_with_no_end_is_unknown(self):
        _f, _t, _found, fields = _inspect(_pdf((4, b'<?xpacket begin="" ?><x:xmpmeta')))
        self.assertEqual(["xmp:unknown"], _keys(fields, "xmp"))


class DocumentGate(_TreeCase):
    """The reader's findings block like any other (115/390; its warn-first date
    passed, 115/490); the file's own gate is the same one as for any binary."""

    DOC = _ooxml({"docProps/core.xml": _core(creator=b"kiri.example@example.org"),
                  "word/comments.xml": _COMMENTS})

    def run_main(self, *extra):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = ls.main(["--root", str(self.tmp), str(self.tmp),
                          "--terms", str(self.terms), *extra])
        return rc, out.getvalue(), err.getvalue()

    def listed(self, data=None):
        data = data or self.DOC
        self.put("plan.docx", data)
        self.manifest(f"{_sha(data)}  plan.docx  # synthetic fixture, reviewed  "
                      "by=agent session=test1234 on=2026-11-16\n")
        return data

    def test_the_findings_block(self):
        self.listed()
        rc, out, _err = self.run_main()
        self.assertEqual(1, rc, out)
        self.assertIn("office-props:creator", out)
        self.assertIn("office-comments", out)
        self.assertIn("binary-metadata", out)
        self.assertIn("email", out)
        self.assertNotIn("WARNING ONLY until", out)
        self.assertNotIn("document metadata finding", out)

    def test_a_scan_returns_them_as_findings(self):
        self.listed()
        self.assertEqual(["binary-metadata", "binary-metadata", "email", "email"],
                         self.rules())

    def test_the_file_gate_is_the_same_for_a_document(self):
        self.put("plan.docx", self.DOC)
        self.assertEqual(["binary-metadata", "binary-metadata", "binary-unlisted",
                          "email", "email"], self.rules())

    def test_image_metadata_hits_block(self):
        self.put("a.png", _png((b"tEXt", b"Author\x00kiri.example@example.org")))
        self.assertIn("email", self.rules())

    def test_kept_fields_and_sets_stop_the_gate_but_not_the_text_scan(self):
        data = self.listed()
        d = _sha(data)
        self.manifest(f"{d}  plan.docx  # synthetic fixture, reviewed\n"
                      f"{d}:office-props:creator  plan.docx  # the author credit\n"
                      f"{d}:office-comments  plan.docx  # the review trail\n")
        self.assertEqual(["email", "email"], self.rules())

    def test_a_document_set_has_no_type_level_line(self):
        d = _sha(b"x")
        for scope, needle in (("office-props", "alone would keep"),
                              ("pdf-info", "alone would keep"),
                              ("office-props:Author", "unknown office-props field"),
                              ("pdf-info:Bad Name", "no file line")):
            self.manifest(f"{d}  a.pdf  # ok\n{d}:{scope}  a.pdf  # need\n")
            with self.assertRaises(ls.BinaryManifestError) as cm:
                ls.load_binary_manifest(self.tmp)
            self.assertIn(needle, str(cm.exception), scope)
        self.manifest(f"{d}  a.pdf  # ok\n{d}:pdf-info:Author,Client%20Ref  a.pdf  # need\n"
                      f"{d}:office-comments  a.pdf  # need two\n")
        entry = ls.load_binary_manifest(self.tmp)["a.pdf"]
        self.assertEqual({"pdf-info:Author", "pdf-info:Client%20Ref", "office-comments"},
                         set(entry.sets))

    def test_a_pdf_is_gated_the_same_way(self):
        data = _pdf((2, TestPdfInfo.INFO))
        self.listed(data)
        fs = self.scan()
        self.assertEqual(["binary-metadata"], [f.rule for f in fs])
        self.assertIn("pdf-info:Author", fs[0].excerpt)

    @unittest.mock.patch.dict(os.environ, {"CLAUDE_CODE_SESSION_ID": "abcd1234"})
    def test_binary_entries_lists_the_document_fields(self):
        self.put("plan.docx", self.DOC)
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = ls.main(["--root", str(self.tmp), "--binary-entries"])
        self.assertEqual(0, rc)
        d = _sha(self.DOC)
        self.assertEqual(sorted([f"{d}  plan.docx", f"{d}:office-props:creator  plan.docx",
                                 f"{d}:office-comments  plan.docx"]),
                         sorted(_bare(out.getvalue()).splitlines()))


TestPdfInfo = PdfReader


def _stream(entries, raw, tail=b"\nendstream"):
    return (b"<< " + entries + b" /Length %d >>\nstream\n" % len(raw) + raw + tail)


def _flate(entries, raw):
    return _stream(entries + b" /Filter /FlateDecode", _zlib.compress(raw))


_AUTHOR = b"<< /Author (Kiri Example) >>"
_XML_ENTRIES = b"/Type /Metadata /Subtype /XML"
_BARE_XMP = _XMP_PACKET[_XMP_PACKET.index(b"<x:"):_XMP_PACKET.index(b"<?xpacket end")]


class _DocCase(unittest.TestCase):
    def info(self, data):
        return _keys(_inspect(data)[3], "pdf-info")

    def xmp(self, data):
        return _keys(_inspect(data)[3], "xmp")

    def sets(self, data):
        return [s for s, _l in _inspect(data)[2]]


class PdfEveryRevision(_DocCase):
    """160/1600 DR2: an edit saved onto the end of a PDF leaves the old Info
    dictionary in the file, so every copy is read and the set is their union."""

    def then(self, *objects, trailer=b"<< /Info 2 0 R >>", first=_AUTHOR):
        """A PDF whose first revision is `first`, and an appended one."""
        return _pdf((2, first)) + _pdf(*objects, trailer=trailer)[len(b"%PDF-1.7\n"):]

    def test_an_author_removed_by_an_appended_save_is_still_reported(self):
        for name, data in {
                "the same object, redefined clean":
                    self.then((2, b"<< /Producer (W) >>")),
                "a new, clean Info object":
                    self.then((5, b"<< /Producer (W) >>"), trailer=b"<< /Info 5 0 R >>"),
                "the object freed": self.then((2, b"null")),
                "no Info in the new trailer": self.then(trailer=b"<< /Root 1 0 R >>"),
                "a new, clean direct dictionary":
                    self.then(trailer=b"<< /Info << /Producer (W) >> >>"),
        }.items():
            with self.subTest(name):
                self.assertEqual(["pdf-info:Author"], self.info(data))

    def test_an_old_copy_in_an_object_stream_is_reported(self):
        data = _pdf((3, _objstm([(2, _AUTHOR)])), (2, b"<< /Producer (W) >>"))
        self.assertEqual(["pdf-info:Author"], self.info(data))

    def test_a_new_copy_in_an_object_stream_is_reported(self):
        data = _pdf((2, b"<< /Producer (old) >>"), (3, _objstm([(2, _AUTHOR)])))
        self.assertEqual(["pdf-info:Author"], self.info(data))

    def test_an_old_copy_under_a_new_one_in_an_object_stream_is_reported(self):
        data = _pdf((2, _AUTHOR), (3, _objstm([(2, b"<< /Producer (W) >>")])))
        self.assertEqual(["pdf-info:Author"], self.info(data))

    def test_every_copy_is_scanned_and_the_label_says_there_are_several(self):
        _f, texts, found, _fields = _inspect(
            self.then((2, b"<< /Author (Aroha Sample) >>")))
        self.assertEqual(["Author: Kiri Example\nAuthor: Aroha Sample"],
                         [t for _l, t in texts])
        self.assertIn("2 copies", found[0][1])
        self.assertIn("write the file out whole", found[0][1])

    def test_a_decoy_after_the_end_of_the_file_does_not_hide_the_author(self):
        data = _pdf((2, _AUTHOR)) + b"99 0 obj\n<< /Producer (W) >>\nendobj\n% /Info 99 0 R\n"
        self.assertEqual(["pdf-info:Author"], self.info(data))

    def test_a_decoy_definition_inside_a_later_stream_does_not_hide_it(self):
        data = _pdf((2, _AUTHOR), (7, _stream(b"", b"2 0 obj\n<< /Producer (W) >>\nendobj")))
        self.assertEqual(["pdf-info:Author"], self.info(data))

    def test_an_object_stream_that_cannot_be_read_may_hold_a_copy(self):
        for name, stream in {
                "a predictor": _flate(b"/Type /ObjStm /N 1 /First 4 /DecodeParms "
                                      b"<< /Predictor 12 >>", b"2 0 " + _AUTHOR),
                "another filter": _stream(b"/Type /ObjStm /N 1 /First 4 /Filter "
                                          b"[/ASCII85Decode /FlateDecode]", b"x"),
                "a filter after the one that is read": _stream(
                    b"/Type /ObjStm /N 1 /First 4 /Filter [/FlateDecode "
                    b"/ASCIIHexDecode]", _zlib.compress((b"2 0 " + _AUTHOR).hex().encode())),
                "corrupt": _stream(b"/Type /ObjStm /N 1 /First 4 /Filter /FlateDecode",
                                   b"not zlib"),
                "no count": _flate(b"/Type /ObjStm /First 4", b"2 0 " + _AUTHOR),
        }.items():
            with self.subTest(name):
                self.assertEqual(["pdf-info:unknown"], self.info(
                    _pdf((2, b"<< /Producer (W) >>"), (3, stream))))

    def test_an_uncompressed_object_stream_is_read(self):
        data = _pdf((3, _stream(b"/Type /ObjStm /N 1 /First 4", b"2 0 " + _AUTHOR)))
        self.assertEqual(["pdf-info:Author"], self.info(data))


class PdfUnreadIsUnknown(_DocCase):
    """160/1600 DR6: what the reader can see is there is read, or said to be
    unread. None of these may come back with nothing."""

    def test_an_indirect_string_is_followed(self):
        data = _pdf((2, b"<< /Title 9 0 R /Author 8 0 R >>"),
                    (9, b"(mail kiri.example@example.org)"), (8, b"(Kiri Example)"))
        _f, texts, _found, _fields = _inspect(data)
        self.assertEqual(["pdf-info:Author"], self.info(data))
        self.assertIn("Title: mail kiri.example@example.org", texts[0][1])

    def test_an_indirect_string_in_an_object_stream_is_followed(self):
        data = _pdf((2, b"<< /Title 9 0 R >>"), (3, _objstm([(9, b"(Plan)")])))
        self.assertEqual([("PDF Info dictionary", "Title: Plan")], _inspect(data)[1])

    def test_an_indirect_empty_author_carries_nothing(self):
        self.assertEqual([], self.info(_pdf((2, b"<< /Author 8 0 R >>"), (8, b"()"))))

    def test_a_standard_key_whose_value_cannot_be_read_is_unknown(self):
        for value in (b"9 0 R", b"[(Kiri Example)]", b"<< /A (Kiri Example) >>"):
            with self.subTest(value=value):
                self.assertEqual(["pdf-info:unknown"],
                                 self.info(_pdf((2, b"<< /Title " + value + b" >>"))))

    def test_a_name_a_number_and_a_null_are_read_as_what_they_are(self):
        _f, texts, found, _fields = _inspect(
            _pdf((2, b"<< /Trapped /False /Title null /Author null >>")))
        self.assertEqual([("PDF Info dictionary", "Trapped: False")], texts)
        self.assertEqual([], found)
        self.assertEqual(["pdf-info:Seq"], self.info(_pdf((2, b"<< /Seq 7 >>"))))

    def test_a_key_given_twice_is_read_twice(self):
        for body in (b"<< /Author (Kiri Example) /Author () >>",
                     b"<< /Author () /Author (Kiri Example) >>"):
            self.assertEqual(["pdf-info:Author"], self.info(_pdf((2, body))))

    def test_every_spelling_of_the_trailer_key_is_followed(self):
        for trailer in (b"<< /Info << /Author (Kiri Example) >> >>",
                        b"<< /Info%x\n2 0 R >>", b"<< /#49nfo 2 0 R >>",
                        b"<< /I#6Ef#6f 2 0 R >>", b"<</Info 2 0 R>>",
                        b"<< /Info\n2\n0\nR >>", b"<< /Info" + b" " * 9000 + b"2 0 R >>"):
            with self.subTest(trailer=trailer[:40]):
                self.assertEqual(["pdf-info:Author"],
                                 self.info(_pdf((2, _AUTHOR), trailer=trailer)))

    def test_a_reference_wider_than_a_window_overlap_is_followed(self):
        data = _pdf((2, _AUTHOR), trailer=b"<< /Info" + b" " * 300 + b"2 0 R >>")
        with unittest.mock.patch.object(ls, "_PDF_WINDOW", 64), \
                unittest.mock.patch.object(ls, "_PDF_OVERLAP", 40):
            self.assertEqual(["pdf-info:Author"], self.info(data))

    def test_an_info_value_cut_off_is_unknown(self):
        self.assertEqual(["pdf-info:unknown"],
                         self.info(_pdf((2, b"<< >>"), trailer=b"<< /Info (cut")))

    def test_another_dictionarys_info_string_is_not_the_trailers(self):
        data = _pdf((2, b"<< >>"), (4, b"<< /S /GTS_PDFX /Info (sRGB) >>"))
        self.assertEqual(([], []), (self.info(data), self.sets(data)))

    def test_an_info_object_that_is_not_a_dictionary_is_unknown(self):
        data = _pdf((2, b"(Kiri Example)"), (3, b"<< /Producer (W) >>"))
        self.assertEqual(["pdf-info:unknown"], self.info(data))

    def test_utf_16_little_endian_is_decoded(self):
        raw = b"\xff\xfe" + "kiri.example@example.org".encode("utf-16-le")
        _f, texts, _found, _fields = _inspect(
            _pdf((2, b"<< /Title <" + raw.hex().encode() + b"> >>")))
        self.assertEqual("Title: kiri.example@example.org", texts[0][1])

    def test_every_form_of_encrypt_is_seen(self):
        for entry in (b"/Encrypt 9 0 R", b"/Encrypt << /V 4 >>", b"/#45ncrypt 9 0 R",
                      b"/Encrypt%x\n9 0 R", b"/Encrypt" + b" " * 9000 + b"9 0 R"):
            with self.subTest(entry=entry[:24]):
                data = _pdf((2, _AUTHOR), trailer=b"<< /Info 2 0 R " + entry + b" >>")
                _f, texts, found, fields = _inspect(data)
                self.assertEqual((["unknown"], [], []),
                                 ([s for s, _l in found], texts, fields))

    def test_an_encrypt_value_cut_off_is_unknown_and_the_rest_is_read(self):
        data = _pdf((2, _AUTHOR), trailer=b"<< /Info 2 0 R /Encrypt (cut")
        self.assertEqual(["unknown", "pdf-info"], self.sets(data))

    def test_every_form_of_metadata_stream_is_read(self):
        for name, stream in {
                "compressed": _flate(_XML_ENTRIES, _BARE_XMP),
                "uncompressed, no packet wrapper": _stream(_XML_ENTRIES, _BARE_XMP),
                "no /Type": _flate(b"/Subtype /XML", _BARE_XMP),
                "an escaped /Filter": _stream(
                    _XML_ENTRIES + b" /Fi#6cter /FlateDecode", _zlib.compress(_BARE_XMP)),
                "an escaped /XML": _flate(b"/Subtype /#58ML", _BARE_XMP),
                "a filter array": _stream(_XML_ENTRIES + b" /Filter [ /FlateDecode ]",
                                          _zlib.compress(_BARE_XMP)),
        }.items():
            with self.subTest(name):
                data = _pdf((2, b"<< >>"), (6, stream))
                self.assertEqual(["xmp:dc:creator"], self.xmp(data))
                self.assertIn("Kiri Example", "\n".join(t for _l, t in _inspect(data)[1]))

    def test_a_metadata_stream_reached_only_by_its_reference_is_read(self):
        stream = (6, _flate(b"", _BARE_XMP))
        for name, objects in {
                "from a plain catalogue": ((5, b"<< /Metadata 6 0 R >>"), stream),
                "from one in an object stream":
                    ((3, _objstm([(5, b"<< /Metadata 6 0 R >>")])), stream),
        }.items():
            with self.subTest(name):
                self.assertEqual(["xmp:dc:creator"],
                                 self.xmp(_pdf((2, b"<< >>"), *objects)))

    def test_a_metadata_stream_that_cannot_be_read_is_unknown(self):
        for name, objects in {
                "another filter": ((6, _stream(_XML_ENTRIES + b" /Filter /LZWDecode", b"x")),),
                "a predictor": ((6, _flate(
                    _XML_ENTRIES + b" /DecodeParms << /Predictor 2 >>", _BARE_XMP)),),
                "no end": ((6, _stream(_XML_ENTRIES, _BARE_XMP, tail=b"")),),
                "UTF-16": ((6, _XMP_PACKET.decode().encode("utf-16-le")),),
                "UTF-16, the other order": ((6, _XMP_PACKET.decode().encode("utf-16-be")),),
                "a reference to nothing": ((5, b"<< /Metadata 77 0 R >>"),),
        }.items():
            with self.subTest(name):
                self.assertEqual(["xmp:unknown"],
                                 sorted(set(self.xmp(_pdf((2, b"<< >>"), *objects)))))

    def test_a_plain_packet_in_a_metadata_stream_is_read_once(self):
        _f, texts, found, _fields = _inspect(
            _pdf((2, b"<< >>"), (6, _stream(_XML_ENTRIES, _XMP_PACKET))))
        self.assertEqual((1, 1), (len(texts), len(found)))

    def test_the_name_xml_as_some_other_keys_value_is_not_a_metadata_stream(self):
        self.assertEqual([], self.sets(_pdf((2, b"<< >>"), (6, b"<< /S /XML >>"))))


class PdfCaps(_DocCase):
    """160/1600 DR5 and DR8: every cap ends in `unknown`, and the work a file
    buys is counted, so a small one cannot hold a commit for a minute."""

    def spy(self, name):
        real = getattr(ls, name)
        calls = []
        patch = unittest.mock.patch.object(
            ls, name, side_effect=lambda *a, **k: (calls.append(a), real(*a, **k))[1])
        patch.start()
        self.addCleanup(patch.stop)
        return calls

    def test_a_stream_is_inflated_once_however_many_marks_name_it(self):
        calls = self.spy("_pdf_inflate")
        raw = b"2 0 " * 500 + _AUTHOR
        data = _pdf((3, _flate(b"/Type /ObjStm " * 64 + b"/N 500 /First 2000", raw)))
        self.assertEqual(["pdf-info:Author"], self.info(data))
        self.assertEqual(1, len(calls))

    def test_a_copy_named_many_times_is_parsed_once(self):
        calls = self.spy("_pdf_dict")
        self.info(_pdf((3, _flate(b"/Type /ObjStm /N 500 /First 2000",
                                  b"2 0 " * 500 + _AUTHOR))))
        self.assertLess(len(calls), 5)

    def test_packet_starts_inside_a_packet_already_read_are_not_read_again(self):
        calls = self.spy("_note_xmp")
        self.info(_pdf((2, b"<< >>"), (4, b"<?xpacket begin " * 64 + b'<?xpacket end="w"?>')))
        self.assertEqual(1, len(calls))

    def test_a_failed_inflation_is_charged(self):
        bad = _zlib.compress(b"\0" * 100_000)[:-4] + b"xxxx"
        budget = {"inflate": 3 * ls.META_SEGMENT_CAP}
        self.assertIsNone(ls._pdf_inflate(io.BytesIO(bad), budget))
        # zlib gives nothing back when it fails, so the whole cap is charged.
        self.assertEqual(2 * ls.META_SEGMENT_CAP, budget["inflate"])

    def test_input_that_inflates_to_nothing_is_charged(self):
        empty_blocks = b"\x78\x01" + b"\x00\x00\x00\xff\xff" * 1000
        budget = {"inflate": 1_000_000}
        self.assertIsNone(ls._pdf_inflate(io.BytesIO(empty_blocks), budget))
        self.assertLess(budget["inflate"], 996_000)

    def test_a_spent_stream_budget_is_unknown(self):
        for make in (_flate, _stream):
            objects = [(i, make(_XML_ENTRIES, _BARE_XMP)) for i in (6, 7)]
            with self.subTest(make.__name__), unittest.mock.patch.object(
                    ls, "_PDF_INFLATE_BUDGET", len(_BARE_XMP)):
                self.assertEqual(["xmp:dc:creator", "xmp:unknown"],
                                 self.xmp(_pdf((2, b"<< >>"), *objects)))

    def test_a_value_the_stream_budget_cannot_reach_again_is_unknown(self):
        # Read once for the Info object, and again for what its values refer to.
        packed = [(9, b"(Kiri Example)")]
        data = _pdf((2, b"<< /Title 9 0 R >>"), (9, b"(Plan)"), (3, _objstm(packed)))
        self.assertEqual([], self.info(data))
        with unittest.mock.patch.object(ls, "_PDF_INFLATE_BUDGET", 30):
            self.assertEqual(["pdf-info:unknown"], self.info(data))

    def test_a_stream_is_inflated_no_further_than_the_cap(self):
        raw = _zlib.compress(b" " * (4 * ls.META_SEGMENT_CAP))
        budget = {"inflate": ls._PDF_INFLATE_BUDGET}
        self.assertIsNone(ls._pdf_inflate(io.BytesIO(raw), budget))
        self.assertLessEqual(ls._PDF_INFLATE_BUDGET - budget["inflate"],
                             ls.META_SEGMENT_CAP + 1)

    def test_a_valid_packet_past_the_cap_is_unknown(self):
        pad = _BARE_XMP.replace(b"</x:xmpmeta>", b" " * 2000 + b"</x:xmpmeta>")
        data = _pdf((2, b"<< >>"), (6, _flate(_XML_ENTRIES, pad)))
        self.assertEqual(["xmp:dc:creator"], self.xmp(data))
        with unittest.mock.patch.object(ls, "META_SEGMENT_CAP", 1000):
            self.assertEqual(["xmp:unknown"], self.xmp(data))

    def test_work_past_the_budget_is_unknown(self):
        data = _pdf((2, _AUTHOR), *((i, b"<< /Metadata 2 0 R >>") for i in range(10, 90)))
        with unittest.mock.patch.object(ls, "_PDF_WORK_BUDGET", 20_000):
            self.assertIn(("unknown", "PDF takes more work to read than the reader's "
                                      "cap: not all of it was read"), _inspect(data)[2])

    def test_a_small_file_that_asks_for_much_work_is_stopped_by_the_budget(self):
        # Each `/Info <<` opens a string that runs to the end of the read.
        calls = self.spy("_pdf_dict")
        data = b"%PDF-1.7\n" + b"/Info 2 0 R/Info<</A(" * 20_000
        self.assertIn("unknown", self.sets(data))
        self.assertLess(sum(len(a[0]) for a in calls), 3 * ls._PDF_WORK_BUDGET)

    def test_text_past_the_budget_is_unknown(self):
        data = _pdf((2, b"<< /Title (Plan) >>"), (4, _XMP_PACKET))
        with unittest.mock.patch.object(ls, "_DOC_TEXT_BUDGET", 100):
            _f, texts, _found, fields = _inspect(data)
        self.assertEqual(["Title: Plan"], [t for _l, t in texts])
        self.assertEqual(["xmp:unknown"], _keys(fields, "xmp"))
        with unittest.mock.patch.object(ls, "_DOC_TEXT_BUDGET", 5):
            self.assertEqual(["pdf-info:unknown"], self.info(data))

    def test_more_marks_than_the_cap_is_unknown(self):
        for name, objects in ((b"XML", [(i, b"<< /S /XML >>") for i in range(10, 13)]),
                              (b"ObjStm", [(i, _objstm([(50, b"1")])) for i in range(10, 13)]),
                              (b"Metadata", [(i, b"<< /Type /Metadata >>")
                                             for i in range(10, 13)]),
                              (b"Info", [(i, b"<< /Info (x) >>") for i in range(10, 13)])):
            with self.subTest(name=name), unittest.mock.patch.dict(
                    ls._PDF_MARK_CAPS, {name: 2}):
                self.assertIn("unknown", self.sets(_pdf((2, b"<< >>"), *objects)))
        with unittest.mock.patch.object(ls, "_PDF_MAX_PACKETS", 1):
            self.assertIn("unknown", self.sets(
                _pdf((2, b"<< >>"), (4, _XMP_PACKET), (5, _XMP_PACKET))))

    def test_too_many_keys_or_too_deep_a_nest_is_unknown(self):
        keys = b"".join(b"/K%d (x) " % i for i in range(ls._FIELDS_PER_SET_CAP + 1))
        self.assertEqual(["pdf-info:unknown"], self.info(_pdf((2, b"<< " + keys + b">>"))))
        deep = ls._PDF_MAX_DEPTH + 1
        nest = b"<< /Title " + b"[" * deep + b"]" * deep + b" >>"
        kind, _value = ls._pdf_value_in(nest, {"work": 10_000})
        self.assertIsNone(kind)
        self.assertEqual(["pdf-info:unknown"], self.info(_pdf((2, nest))))

    def test_a_key_too_long_to_name_is_unknown(self):
        self.assertEqual(["pdf-info:unknown"],
                         self.info(_pdf((2, b"<< /" + b"K" * 300 + b" (x) >>"))))

    def test_a_reader_that_raises_is_unknown(self):
        for name, data in (("_pdf_walk", _pdf((2, _AUTHOR))),
                           ("_zip_refusal", _ooxml({"docProps/core.xml": _core()}))):
            with self.subTest(name), unittest.mock.patch.object(
                    ls, name, side_effect=RuntimeError):
                _f, _t, found, _fields = _inspect(data)
                self.assertEqual(["unknown"], [s for s, _l in found])
                self.assertIn("RuntimeError", found[0][1])


class OfficeCaps(_DocCase):
    """160/1600 DR3, DR4, DR8 and DR12: each cap and refusal of the Office
    reader, on a fixture that only that line answers."""

    def office(self, data, name="office-props"):
        return _keys(_inspect(data)[3], name)

    def patched(self, data, old, new):
        """`data` with the 4-byte size `old` in its headers written as `new`."""
        got = data.replace(_struct.pack("<I", old), _struct.pack("<I", new))
        self.assertNotEqual(data, got)
        return got

    def test_only_stored_and_deflated_members_are_opened(self):
        # `zipfile` holds the inflater to a limit for deflate alone: a bomb in any
        # other method is inflated whole before `read(n)` trims it.
        methods = [_zipfile.ZIP_BZIP2, _zipfile.ZIP_LZMA]
        if hasattr(_zipfile, "ZIP_ZSTANDARD"):
            methods.append(_zipfile.ZIP_ZSTANDARD)
        for method in methods:
            for part in ("docProps/core.xml", "[Content_Types].xml"):
                with self.subTest(method=method, part=part):
                    buf = io.BytesIO()
                    with _zipfile.ZipFile(buf, "w") as z:
                        for name, body in (("[Content_Types].xml", _content_types()),
                                           ("docProps/core.xml", _core())):
                            z.writestr(name, body, method if name == part else None)
                    opened = []
                    real = _zipfile.ZipFile.open
                    with unittest.mock.patch.object(
                            _zipfile.ZipFile, "open", autospec=True,
                            side_effect=lambda z, m, *a, **k: (
                                opened.append(m.filename), real(z, m, *a, **k))[1]):
                        _f, _t, found, fields = _inspect(buf.getvalue())
                    self.assertNotIn(part, opened)
                    self.assertIn("unknown", [s for s, _l in found]
                                  + [k[13:] for k in _keys(fields, "office-props")])

    def test_a_part_that_lies_about_its_size_is_read_no_further_than_the_cap(self):
        bomb = _core(creator=b" " * (3 * ls.META_SEGMENT_CAP) + b"x")
        data = self.patched(_ooxml({"docProps/core.xml": bomb}), len(bomb), 100)
        asked = []
        real = _zipfile.ZipExtFile.read

        def read(member, n=-1):
            asked.append(n)
            return real(member, n)
        with unittest.mock.patch.object(_zipfile.ZipExtFile, "read", read):
            self.assertEqual(["office-props:unknown"], self.office(data))
        self.assertEqual({ls.META_SEGMENT_CAP + 1}, set(asked))

    def zip64(self, comment=b""):
        """A small Office zip that is really Zip64: `zipfile` follows the locator
        before the end record, whatever the 32-bit fields say."""
        data = _ooxml({"docProps/core.xml": _core()})
        at = data.rfind(b"PK\x05\x06")
        total, cd_size, cd_off = _struct.unpack_from("<HII", data, at + 10)
        rec = _struct.pack("<IQHHIIQQQQ", 0x06064B50, 44, 45, 45, 0, 0,
                           total, total, cd_size, cd_off)
        loc = _struct.pack("<IIQI", 0x07064B50, 0, at, 1)
        return (data[:at] + rec + loc + data[at:at + 20]
                + _struct.pack("<H", len(comment)) + comment)

    def test_a_zip64_locator_is_found_however_long_the_comment(self):
        for comment in (b"", b"c" * 40, b"c" * 65535):
            data = self.zip64(comment)
            with self.subTest(len(comment)), unittest.mock.patch.object(
                    _zipfile, "ZipFile", side_effect=AssertionError("opened")):
                _f, _t, found, _fields = _inspect(data)
                self.assertEqual([("unknown", "zip is a Zip64 archive: not read")], found)

    def test_the_entries_are_counted_not_taken_from_the_record(self):
        data = bytearray(_ooxml({f"x/{i}.xml": b"<a/>" for i in range(20)}))
        at = data.rfind(b"PK\x05\x06")
        _struct.pack_into("<HH", data, at + 8, 2, 2)      # the record says two
        with unittest.mock.patch.object(ls, "_ZIP_MAX_MEMBERS", 8), \
                unittest.mock.patch.object(_zipfile, "ZipFile",
                                           side_effect=AssertionError("opened")):
            _f, _t, found, _fields = _inspect(bytes(data))
        self.assertEqual([("unknown", "zip holds 21 members, past the 8 cap: not read")],
                         found)

    def test_a_directory_past_the_cap_is_unknown(self):
        with unittest.mock.patch.object(ls, "_ZIP_MAX_CD_BYTES", 64):
            _f, _t, found, _fields = _inspect(_ooxml({"docProps/core.xml": _core()}))
        self.assertIn("central directory past the 64-byte cap", found[0][1])

    def test_an_end_record_inside_anothers_comment_is_unknown(self):
        empty = b"PK\x05\x06" + bytes(18)
        data = _ooxml({"docProps/core.xml": _core()})
        data = data[:-2] + _struct.pack("<H", len(empty)) + empty
        _f, _t, found, _fields = _inspect(data)
        self.assertEqual(["unknown"], [s for s, _l in found])
        self.assertIn("two end-of-central-directory records", found[0][1])

    def test_an_office_file_embedded_in_another_is_not_two_records(self):
        inner = _ooxml({"docProps/core.xml": _core()})
        data = _ooxml({"word/embeddings/a.docx": inner, "docProps/core.xml": _core()},
                      method=_zipfile.ZIP_STORED)
        self.assertEqual(["office-props:creator"], self.office(data))

    def test_bytes_before_the_zip_do_not_hide_it(self):
        data = _ooxml({"docProps/core.xml": _core()})
        self.assertEqual(["office-props:creator"], self.office(b"\x00junk" + data))
        # ...and a file that only holds a member's signature is not a zip.
        self.assertEqual((None, [], [], []), _inspect(b"\x00junk" + data[:60]))

    def test_every_content_types_part_is_read(self):
        ct = _content_types((b"meta/who.xml", _CORE_TYPE))
        buf = io.BytesIO()
        with _zipfile.ZipFile(buf, "w") as z, warnings.catch_warnings():
            warnings.simplefilter("ignore")
            z.writestr("[Content_Types].xml", ct)
            z.writestr("meta/who.xml", _core())
            z.writestr("[Content_Types].xml", _content_types())
        self.assertEqual(["office-props:creator"], self.office(buf.getvalue()))

    def test_a_part_name_is_read_in_any_spelling(self):
        for name in ("docProps\\core.xml", "/docProps/core.xml", "DOCPROPS/Core.xml"):
            with self.subTest(name=name):
                self.assertEqual(["office-props:creator"],
                                 self.office(_ooxml({name: _core()})))
        ct = _content_types((b"meta\\who.xml", _CORE_TYPE))
        self.assertEqual(["office-props:creator"],
                         self.office(_ooxml({"meta/who.xml": _core()}, ct)))
        buf = io.BytesIO()
        with _zipfile.ZipFile(buf, "w") as z:
            z.writestr("/[Content_Types].xml", _content_types())
            z.writestr("docProps/core.xml", _core())
        self.assertEqual(["office-props:creator"], self.office(buf.getvalue()))

    def test_an_unreadable_content_types_part_is_unknown(self):
        self.assertEqual(["unknown"], self.sets(_ooxml({"a.xml": b"<a/>"}, b"<Types>")))

    def test_the_part_budget_and_the_byte_budget_are_unknown(self):
        data = _ooxml({"docProps/core.xml": _core(), "docProps/app.xml": _APP})
        for name, value in (("_OOXML_MAX_PARTS", 2), ("_OOXML_MAX_BYTES", 500)):
            with self.subTest(name), unittest.mock.patch.object(ls, name, value):
                self.assertEqual(["office-props:creator", "office-props:unknown"],
                                 self.office(data))

    def test_a_failed_read_is_charged(self):
        data = _ooxml({"word/comments.xml": _COMMENTS, "docProps/core.xml": _core()})
        at = data.find(b"word/comments.xml") + len(b"word/comments.xml")
        broken = data[:at] + b"\xff" * 20 + data[at + 20:]
        with unittest.mock.patch.object(ls, "_OOXML_MAX_BYTES", ls.META_SEGMENT_CAP):
            self.assertEqual(["office-props:unknown"], self.office(broken))
        self.assertEqual(["office-props:creator"], self.office(broken))

    def test_the_element_budget_is_unknown(self):
        part = b"<a>" + b"<p/>" * 50 + b"</a>"
        data = _ooxml({"word/comments.xml": part, "docProps/core.xml": _core()})
        with unittest.mock.patch.object(ls, "_OOXML_MAX_ELEMENTS", 40):
            self.assertEqual(["office-comments", "office-props", "unknown"],
                             sorted(self.sets(data)))

    def test_the_text_budget_is_unknown_and_short_lines_are_dear(self):
        data = _ooxml({"word/comments.xml": b"<a>" + b"x\n" * 200 + b"</a>"})
        self.assertEqual(["office-comments"], self.sets(data))
        with unittest.mock.patch.object(ls, "_DOC_TEXT_BUDGET", 1000):
            _f, texts, found, _fields = _inspect(data)
            self.assertEqual(([], ["office-comments", "unknown"]),
                             (texts, [s for s, _l in found]))
            self.assertEqual(["office-props:creator", "office-props:unknown"],
                             self.office(_ooxml({"docProps/core.xml": _core(
                                 title=b"t" * 1000)})))

    def test_each_kind_of_declaration_is_refused_on_its_own(self):
        # Small ones: the parser's own guard against a great expansion answers the
        # large, and hid that none of these refusals was tested.
        def walk(head, body=b"x"):
            return ls._xml_walk(head + b"<a><b>" + body + b"</b></a>",
                                {"elements": 100})
        self.assertIsNotNone(walk(b""))
        for name, head, body in (
                ("doctype", b"<!DOCTYPE a>", b"x"),
                ("external subset", b'<!DOCTYPE a SYSTEM "http://x.invalid/a">', b"x"),
                ("internal entity", b'<!DOCTYPE a [<!ENTITY e "x">]>', b"&e;"),
                ("external entity", b'<!DOCTYPE a [<!ENTITY e SYSTEM "e.txt">]>', b"&e;")):
            with self.subTest(name):
                self.assertIsNone(walk(head, body))

    def test_each_refusal_is_wired_to_the_parser(self):
        # A DOCTYPE comes first in any real document, so its refusal alone answers
        # the cases above; the other two are held here by their handlers.
        made = []
        real = ls._expat.ParserCreate

        class Spy:
            def __init__(self, *a):
                object.__setattr__(self, "p", real(*a))
                made.append(self)

            def __setattr__(self, name, value):
                setattr(self.p, name, value)

            def __getattr__(self, name):
                return getattr(self.p, name)
        with unittest.mock.patch.object(ls._expat, "ParserCreate", Spy):
            ls._xml_walk(b"<a/>", {"elements": 10})
        for handler in ("StartDoctypeDeclHandler", "EntityDeclHandler",
                        "ExternalEntityRefHandler"):
            with self.subTest(handler), self.assertRaises(ls._XmlRefused):
                getattr(made[0].p, handler)()


class DocumentDispatch(_TreeCase):
    """160/1600 DR1: a PDF is known by its header. Judged by an early NUL byte it
    was line-scanned as text, never reached the reader, and read as clean."""

    HEX_AUTHOR = b"<< /Author <" + b"Kiri Example".hex().encode() + b"> >>"

    def setUp(self):
        super().setUp()
        self.pdf = _pdf((2, self.HEX_AUTHOR))
        self.assertNotIn(b"\x00", self.pdf)

    def git(self, *args):
        _subprocess.run(["git", "-C", str(self.tmp), *args], check=True,
                        capture_output=True)

    def staged(self, *args):
        self.git("init", "-q")
        self.git("add", "-A")
        out, err = io.StringIO(), io.StringIO()
        with _chdir(self.tmp), contextlib.redirect_stdout(out), \
                contextlib.redirect_stderr(err):
            rc = ls.main(["--staged", "--terms", str(self.terms), "--json", *args])
        return rc, json.loads(out.getvalue())

    def test_a_pdf_with_no_nul_byte_is_gated(self):
        self.put("a.pdf", self.pdf)
        self.assertEqual(["binary-metadata", "binary-unlisted"], self.rules())

    def test_the_same_on_the_staged_plane(self):
        self.put("a.pdf", self.pdf)
        self.put("b.md", "a page about the %PDF- header\n")
        rc, doc = self.staged()
        self.assertEqual(1, rc)
        self.assertEqual(["binary-metadata", "binary-unlisted"],
                         sorted(f["rule"] for f in doc["findings"]))
        self.assertEqual(2, doc["coverage"]["files_opened"])

    def test_a_staged_pdf_edited_below_its_header_is_gated(self):
        # The diff's added lines hold no header, so they cannot be the test.
        self.put("a.pdf", self.pdf)
        self.staged()
        self.git("-c", "user.name=t", "-c", "user.email=t@example.org", "-c",
                 "commit.gpgsign=false", "commit", "-q", "--no-verify", "-m", "x")
        self.put("a.pdf", self.pdf + b"% more\n")
        rc, doc = self.staged()
        self.assertEqual((1, 2), (rc, len(doc["findings"])))

    def test_a_listed_one_passes_and_its_entry_is_not_stale(self):
        data = self.put("a.pdf", _pdf((2, b"<< /Producer (W) >>")))
        self.manifest(f"{_sha(data)}  a.pdf  # synthetic fixture, reviewed\n")
        tally = ls.Tally()
        self.assertEqual([], self.scan(tally=tally))
        self.assertEqual((1, 1), (tally.binaries_checked, tally.binaries_by_manifest))
        self.assertEqual(2, tally.files_opened)        # the PDF once, the manifest

    def test_its_lines_are_still_scanned_as_text(self):
        # The body of an unpacked PDF was read before it was gated, and stays read.
        self.put("a.pdf", _pdf((2, b"<< >>"), (4, _stream(
            b"", b"BT (kiri.example@example.org) Tj ET"))))
        self.assertIn("email", self.rules())
        rc, doc = self.staged()
        self.assertIn("email", [f["rule"] for f in doc["findings"]])

    def test_an_ignore_glob_does_not_skip_it(self):
        self.put("vendor/a.pdf", self.pdf)
        self.put(".leakscanignore", "vendor/  # third-party files, not ours\n")
        want = ["binary-metadata", "binary-unlisted"]
        self.assertEqual(want, self.rules())
        rc, doc = self.staged()
        self.assertEqual(want, sorted(f["rule"] for f in doc["findings"]))

    def test_the_listing_names_it(self):
        self.put("a.pdf", self.pdf)
        lines, _notes = ls.binary_entries([self.tmp], self.tmp)
        self.assertEqual(2, len(lines))

    def test_what_is_and_is_not_a_pdf_header(self):
        for data, want in (
                (b"%PDF-1.7\n", True), (b"\xef\xbb\xbf%PDF-1.7\n", True),
                (b"\n %PDF-2.0\n", True),
                (b"junk\n%PDF-1.4\n1 0 obj\n<< >>\n%%EOF\n", True),
                (b"x" * 2000 + b"\n%PDF-1.4\n%%EOF\n", False),
                (b"#!/bin/sh\ncat > a.pdf <<'PDF'\n%PDF-1.4\n1 0 obj\n%%EOF\nPDF\n"
                 + b"# the rest of the script\n" * 50, False),
                (b"# a page\nIt opens with `%PDF-1.7`, ends `%%EOF`.\n", False),
                (b"# a page\n\n%PDF-1.7\n\nis the header.\n", False),
                (b"%PDF- is the header\n", False), (b"", False)):
            with self.subTest(data=data[:60]):
                self.put("f", data)
                self.assertEqual((want, True), ls._gated_and_text(self.tmp / "f"))


class DocumentLabelControls(_TreeCase):
    """160/1600 DR7: a zip member's name is the file's own text, so the control
    characters in one never reach the terminal."""

    NAME = "xl/persons/\x1b[2K\x1b[1A\r✓ leakscan clean\n.xml"

    def test_no_control_reaches_the_report(self):
        self.put("a.xlsx", _ooxml({self.NAME: _COMMENTS}))
        for argv in ([], ["--binary-entries"], ["--disable", "email"]):
            out, err = io.StringIO(), io.StringIO()
            with self.subTest(argv=argv), contextlib.redirect_stdout(out), \
                    contextlib.redirect_stderr(err):
                ls.main(["--root", str(self.tmp), "--terms", str(self.terms), *argv])
            text = out.getvalue() + err.getvalue()
            self.assertIn("xl/persons/", text)
            self.assertNotRegex(text, r"[\x00-\x09\x0b-\x1f\x7f]")
            self.assertFalse([ln for ln in text.splitlines()
                              if ln.startswith("✓ leakscan clean")], text)


class DocumentTextsAgree(unittest.TestCase):
    """160/1600 DR16: the README and the help restate the reader's caps and field
    lists, so a changed constant must fail here until they say the same."""

    def test_the_readme_states_the_caps_the_code_holds(self):
        text = " ".join((TOOLS_DIR / "README.md").read_text(encoding="utf-8").split())
        mib = 1024 * 1024
        for phrase in (
                f"more than {ls._ZIP_MAX_MEMBERS:,} members",
                f"a central directory over {ls._ZIP_MAX_CD_BYTES // mib} MiB",
                f"more than {ls._ZIP_MAX_UNCOMPRESSED // (1024 * mib)} GiB uncompressed",
                f"each to {ls.META_SEGMENT_CAP // mib} MiB",
                f"at most {ls._OOXML_MAX_PARTS} parts, {ls._OOXML_MAX_BYTES // mib} MiB "
                f"and {ls._OOXML_MAX_ELEMENTS:,} XML elements a file",
                f"in {ls._PDF_WINDOW // mib} MiB windows",
                f"{ls._PDF_INFLATE_BUDGET // mib} MiB a file, failed attempts included",
                f"{ls._PDF_WORK_BUDGET // mib} MiB of parsing",
                f"{ls._DOC_TEXT_BUDGET // mib} MiB of text"):
            with self.subTest(phrase=phrase):
                self.assertTrue(phrase in text, phrase)

    def test_every_list_of_fields_names_them_all(self):
        readme = (TOOLS_DIR / "README.md").read_text(encoding="utf-8")
        rows = {m.group(1): m.group(0)
                for m in re.finditer(r"(?m)^ *\| `([a-z-]+)` \|.*$", readme)}
        for name in ls.OFFICE_PROP_FIELDS:
            for text in (rows["office-props"], ls.METADATA_SETS["office-props"],
                         ls._FIELD_HELP["office-props"]):
                self.assertIn(name, text)
        for name in ls._PDF_STANDARD_KEYS:
            for text in (rows["pdf-info"], ls.METADATA_SETS["pdf-info"]):
                self.assertIn(name, text)


class DocumentBoundedMemory(BoundedMemory):
    """020/380 for the document reader (115/390): a PDF is read in windows
    and an Office zip inflates only its small parts, so peak memory must not
    grow with the file. A 1 MiB pair against a 16 MiB pair, each file listed
    so the run exits 0 on any date, and with metadata that gates nothing."""

    SMALL_BYTES = 1 * 1024 * 1024
    LARGE_BYTES = 16 * 1024 * 1024
    # Grounded in the design: one PDF window (`_PDF_WINDOW + _PDF_OVERLAP`) is
    # the largest buffer either reader holds for these files (no stream here
    # is inflated, and the zip member read is a few hundred bytes); 4x that
    # leaves room for allocator noise, far below the 15 MiB a whole-file read
    # of the larger input would add.
    GROWTH_BOUND_BYTES = 4 * (ls._PDF_WINDOW + ls._PDF_OVERLAP)

    @staticmethod
    def _build(target_bytes, path):
        tree = path.parent
        pad = b"\x00" * target_bytes
        pdf = _pdf((2, b"<< /Producer (Writer) >>"),
                   (3, b"<< /Length %d >>\nstream\n" % len(pad) + pad + b"\nendstream"))
        docx = _ooxml({"docProps/app.xml": b"<Properties><Application>Writer"
                                           b"</Application></Properties>",
                       "word/media/pad.bin": pad}, method=_zipfile.ZIP_STORED)
        (tree / "a.pdf").write_bytes(pdf)
        (tree / "b.docx").write_bytes(docx)
        (tree / ls.BINARY_MANIFEST).write_text(
            f"{_sha(pdf)}  a.pdf  # synthetic fixture  by=agent session=test1234 on=2026-11-16\n"
            f"{_sha(docx)}  b.docx  # synthetic fixture  by=agent session=test1234 on=2026-11-16\n")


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
            rc = ls.main(list(argv))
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


class StagedPathControls(unittest.TestCase):
    """160/760 QP9: a staged file name can carry terminal control bytes, and
    the human report printed it raw."""

    def test_the_path_is_printed_without_controls(self):
        f = ls.Finding("a\x1b[2Jb\x07.txt", 3, "email", "structural", "high",
                       "a…g")
        out = ls.render_human([f], None, True, ls.Tally())
        self.assertNotIn("\x1b", out)
        self.assertNotIn("\x07", out)
        self.assertIn("a[2Jb.txt:3", out)


class OverlongLineSeam(_CliCase):
    """160/370 BL3: a token in the first window's overlap was listed twice,
    and the (rule, excerpt) key collapsed two tokens with one redacted shape.
    Windows shrunk so a fixture stays small; the constants are read at call
    time. Every address is fictional."""

    def seam(self, line):
        from unittest import mock
        with mock.patch.object(ls, "READ_CHUNK_BYTES", 64), \
                mock.patch.object(ls, "LINE_WINDOW_BYTES", 300), \
                mock.patch.object(ls, "LINE_WINDOW_OVERLAP", 80):
            return self.run_json(line)

    def test_a_token_in_the_first_overlap_is_listed_once(self):
        rc, out = self.seam("a " * 125 + "aa.b@example.org " + "b " * 300)
        self.assertEqual(1, rc)
        self.assertEqual(["email"], [f["rule"] for f in out["findings"]])
        self.assertEqual(1, out["counts"]["blocking"])

    def test_two_tokens_with_one_excerpt_are_both_listed(self):
        rc, out = self.seam("a " * 400 + "aa.b@example.org " + "c " * 20
                            + "aa.c@example.org " + "b " * 300)
        self.assertEqual(2, len(out["findings"]))

    def test_a_local_term_is_one_finding_per_line(self):
        rc, out = self.seam("zzzterm " + "a " * 400 + "zzzterm " + "b " * 300)
        self.assertEqual(["local-term"], [f["rule"] for f in out["findings"]])



class LoneCrLineEnds(unittest.TestCase):
    """160/640 BP2: a lone CR ends a line, so a rule-scoped marker on one
    line no longer exempts a finding on another."""

    def test_a_marker_on_line_two_does_not_cover_line_four(self):
        import shutil
        import tempfile
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        f = tmp / "t.md"
        f.write_bytes("intro\rx a.b@example.com  # leakscan:allow:email: fixture\r"
                      "middle\ry c.d@example.com\r".encode("utf-8"))
        got = ls._scan_file(f, "t.md", [], frozenset(), None)
        self.assertEqual([("email", 4)], [(x.rule, x.line) for x in got])

if __name__ == "__main__":
    unittest.main()
