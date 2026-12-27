#!/usr/bin/env python3
"""pathscan — the mechanical check that a NAMED repo path resolves.

The rule (2026-07-22 invariant-candidates review, seam S2): a doc that names a
repo path — a directory, a file, a template dir — must have that path exist,
whether the reference is a Markdown link *or bare prose*. `linkscan` already
resolves Markdown `[text](path)` links; this scanner's new value is the other
half — a path NAMED in running prose or wrapped in a single backtick span,
with no `](...)` around it at all. The occurrences that motivated this (S2's
own citations): `foundation H2` (a README listing `docs/decisions/` before it
existed), `post-method B14` (an ACCESS pointer at a map that doesn't exist),
`post-method B11` ("seed from `templates/`" — no such dir). All three are bare
prose, none is a Markdown link — exactly the gap `linkscan` cannot see.

STATUS — IN THE FLOOR REGISTRY, WARN-ONLY, REVIEWED ONCE, NOT GATING. It has
been a `tools/floor.py` registry entry since 2026-08-06 (PS5), so it runs on
every child's hook and CI through the floor, with `--warn` in the registry
template (never blocks). It began as a bespoke step in atelier's own `ci.yml`,
which the review flagged (PS5) as the vendored-policy shape the registry exists
to end; the registry line retired that step. Its first-of-kind cold review
(rule 4, Fable, 2026-07-26) returned PASS-WITH-FINDINGS — 3 MAJOR, 5 MINOR —
and recommended KEEPING IT ADVISORY until four preconditions land. The funded
rescope (Mike's ruling, 2026-08-04) discharged three of them: the fourth anchor
and root-file scope (PS1), the gated-surface residual burn-down (one true
positive fixed, the false positives marked), and the docstring corrections
(PS2, PS3, PS6, PS7, PS8); registry promotion (PS5) followed on 2026-08-06
UTC (`166fa003`).
THE FLIP TO BLOCKING IS STILL A DECISION, not this build's to take: it is the
removal of `--warn` from the registry template.

THE CHECK, deliberately narrow (a broad flaky path-guesser is worse than a
sharp honest one):

  1. Read each Markdown file outside fenced (``` ```) code blocks — a fenced
     block is an illustrative example, not a live claim (matches every
     sibling scanner). Only FENCED blocks are exempt: an INDENTED (four-space)
     code block is still scanned, so a path inside one is a live claim as far
     as this scanner is concerned. That is a knowing limit, not an oversight —
     the sibling scanners share it — but it is worth stating plainly here
     because step 1's rationale ("a fenced block is an illustrative example")
     would otherwise read as if example-exemption were general.

  1b. In a repo that does NOT hold `docs/method/PROPAGATION.md`, also skip a
     `<!-- stamp:begin source=docs/method/PROPAGATION.md region=floor -->` …
     `<!-- stamp:end -->` block (320/610). That text is atelier's floor copied
     word for word; `stampscan` checks it against the canonical copy, and the
     child's tree cannot resolve the atelier-relative paths it names
     (`method/TOOLBOX.md`). Where the canonical source IS in the tree
     (atelier itself), the stamped copy is scanned like any other text.
     Markers count only outside a fence; an unterminated begin skips to end
     of file (stampscan reports that as malformed).

  2. Blank out two things that are NOT this scanner's job before hunting for
     candidates, so their content can't seed a false one:
       - ANGLE-BRACKET PLACEHOLDERS, `<...>` — `<repo>/docs/foo.md` is an
         illustrative slot-filler, not a real pointer (the S2 rule's own
         "angle-bracket placeholders" exemption). The whole bracketed span is
         blanked, which also stops its tail (`/docs/foo.md`) being picked up
         as a bare candidate — see BLIND SPOT below on why that is a
         deliberate trade, not an oversight.
       - MARKDOWN LINK DESTINATIONS, `](dest)` — already `linkscan`'s job.
         Blanking the destination (not the link TEXT before it) keeps this
         scanner from re-litigating what `linkscan` already owns, while
         still catching a backtick-wrapped path sitting in the visible link
         text (`` [see `docs/foo.md`](docs/foo.md) `` — the text half is
         still scanned).
       - SCHEME URLS (`https://…`, `mailto:…`) and PROTOCOL-RELATIVE
         (`//host/…`) — external, not this repo's filesystem; a different
         tool's job (same exemption `linkscan` states).
       - A leading HOME-PATH PREFIX, `~` or `~name` immediately before a `/` —
         `~/nosuch/same.sh` and `~claude/nosuch/same.sh` name a path outside
         this repo's tree entirely, on whatever machine or account the prose
         was written on. `~/…` already failed to match `_PATH_TOKEN` by
         accident (its lookbehind excludes the `/` that follows the blanked
         tilde, the same guard that skips a root-anchored `/docs/x.md`); a
         bare `~name/…` did not, because nothing before this stopped the match
         starting at `name` — `~` is not in the token class, so the lookbehind
         saw no reason to block it (320/170, a second child's false-positive
         report, 2026-09-06). Blanking the prefix here closes both spellings
         the same way, rather than leaving the first clean by coincidence and
         the second flagged by omission.

  3. Over what remains — bare prose AND single-backtick `` `code span` ``
     text alike (deliberately NOT stripped, unlike the sibling scanners:
     backtick-wrapping a path is this house's *normal* way to name one in
     running prose, not an "it's just an example" signal) — find PATH-SHAPED
     tokens: two or more `/`-separated segments of word/dot/hyphen
     characters. A single trailing sentence period is trimmed (`` `foo.md`. ``
     at a sentence's end must not read as target `foo.md.`).
     Two shapes are handled here rather than reported (320/010 class C,
     320/170): a BRACE-EXPANSION token such as `docs/X-{A,B}.md` is expanded
     and EACH alternative checked (a `{slug}` with no comma, or an expansion
     past 64 alternatives, is skipped as a placeholder; so is any token that
     would take one file past 1,024 alternatives in all, and that skip is
     COUNTED, 160/490 PX1); and a `./`-led token opening an inline backtick
     span AND FOLLOWED BY AN ARGUMENT, `` `./x.sh run` ``, is a command run
     from the reader's directory, not a repo pointer, and is skipped the way
     a fenced block already is. A span holding only the `./` path is a
     citation and is checked (PX2): nothing about it tells a command from a
     pointer, and a bare command that is meant to be absent takes the allow
     marker. A finding for an expanded token names the text as written.

     WHAT THESE TWO SHAPES COST, stated (160/490 PX3, PX4, PX7, PX9, PX10):
       - A group with no comma discards its WHOLE token, directory prefix
         included: `docs/nosuch/{slug}.md` is clean though `docs/nosuch/` does
         not exist (it used to be flagged at the truncated directory).
       - A path written directly against a brace (`{docs/x.md}`, `x{docs/y.md`)
         is not seen: `{` and `}` are in the token lookbehind. The spaced form
         is still caught.
       - A group with a space after its comma, a nested group under a deeper
         prefix and an unbalanced brace still truncate or skip as they did
         before expansion existed; the path before the brace is checked.
       - The `./` rule reads parity of backticks on ONE line: a `./` token after
         a closing backtick on a line that begins inside a wrapped span, a
         double-backtick span and a span that wraps to the next line do not
         all answer alike. Same text, different answer, accepted.
       - An expansion can resolve outside the root, as a literal `..` token
         already could: existence only, no content is read. One token can make
         up to 64 such probes.
       - A brace group accepts any character but braces, whitespace and `/`, so
         a quantifier (`docs/x{2,3}`) or a format string expands to targets
         nobody wrote. The finding names the written token; the human line has
         control and bidi characters stripped (`--json` escapes them).

  4. A path-shaped token is a CANDIDATE only if it starts with a known
     top-level repo directory (`docs/`, `tools/`, `skills/`, `commands/`,
     `instruments/`, `.github/`, `.claude/`, `.claude-plugin/`) OR ends in a
     known doc/code extension (`.md`, `.markdown`, `.py`, `.yml`, `.yaml`,
     `.json`, `.sh`, `.txt`). This is the load-bearing heuristic — see
     DETECTION HEURISTIC below for why, and its stated failure modes.

  5. A candidate is resolved against THREE base anchors, and passes if it
     exists under ANY of them (see `_resolves` for the full rationale).
     **The docstring/message discrepancy 320/010 found and fixes here:** an
     earlier version of this section called these anchors FOUR. The RUNTIME
     FAILURE MESSAGE (`scan_text`) has only ever named three, because the
     third slot is ONE anchor with two mutually exclusive forms depending on
     where the referencing file sits — never both at once, so no single
     resolution ever tries more than three. The message was right; this
     docstring was wrong, and is corrected here rather than the message
     rounded up to match a miscount.
       - the SCAN ROOT — `README.md` at the repo root writes `docs/decisions/`
         root-relative;
       - the CANDIDATE FILE's OWN DIRECTORY — matches `linkscan`'s
         link-relative convention;
       - THE DOCS ANCHOR, in whichever of its two forms applies to this file:
           - for a file UNDER `docs/`: the OUTERMOST ENCLOSING `docs/`
             DIRECTORY, at whatever depth the referencing file sits — a doc
             `docs/build/REPO-STANDARD.md` still writes `method/RECORD.md`
             meaning `docs/method/RECORD.md`, dropping the `docs/` prefix
             regardless of its OWN nesting under `docs/build/` (OUTERMOST,
             not nearest — see `_outermost_named_ancestor` on why:
             `docs/build/templates/docs/` is itself a nested `docs`-named
             dir);
           - for a file NOT under `docs/`: `<root>/docs/` — DOCS-RELATIVE
             SHORTHAND, the dominant convention in this house's ROOT files. A
             root `README.md` or `CHANGELOG.md` writes `method/REVIEW.md`
             meaning `docs/method/REVIEW.md` exactly the way a doc inside
             `docs/` does; it just has no `docs/` ancestor for the first form
             to find. Without this anchor the root files a gate most wants to
             cover false-positive wholesale (51 of 64 findings on the
             doctrine surface + root `*.md` were this one shape before it
             was added).
     Each candidate is also retried with `.md`/`.markdown` APPENDED under
     every anchor when the token has no extension at all — GitHub's
     directory-index convention, so `tools/README` finds `tools/README.md`
     (see STATED RESIDUAL for the silent-mask cost this buys).
     Running this scanner over the live repo found both forms of the docs
     anchor were not optional. Widening what counts as "resolves" can only
     ever DROP a finding, never invent one: a genuinely broken path fails
     under all three and is still flagged. The flip side is a real, named
     cost — see the silent-false-negative bullet under STATED RESIDUAL.

     A `..` token that resolves nowhere above gets one more try through
     `estate.landings` (`320/180`, `320/660`): read from the main checkout
     when the scan runs in a linked worktree, and under each repo-holding
     folder when the estate root is set (`ATELIER_ESTATE_ROOT`, or else the
     git config `hooks.atelierEstateRoot`). So `../<sibling>/x.md` gives
     the same answer from a worktree as from the main checkout.

  6. A repo may DECLARE EXTRA RESOLUTION ROOTS in `.atelier-floor.json`,
     tried IN ADDITION to the three base anchors above, never instead of
     them — see DECLARED RESOLUTION ROOTS below for the full picture
     (schema, validation, and the failure message's contract to name every
     anchor it actually tried, declared roots included).

DECLARED RESOLUTION ROOTS — a repo may widen step 5's anchors (320/010)
-------------------------------------------------------------------------

Mike's ruling, 2026-09-19 (board `320/010`, Class A), over the offered
options of auto-detecting `src/` or leaving it: *"The declared per repo
option but we make those repos add them by putting the work on their
boards, and we consider blocking instead of warning."* This delta ships the
declared half of that ruling; the per-child board items and the blocking
question (`320/310`) are separate and unshipped here.

A repo laid out `src/<pkg>/` — a Python package source root, not this
house's own docs-first shape — writes prose naming a module
`sub/module.py`, meaning `src/<pkg>/sub/module.py`. None of THE CHECK's
three base anchors reach it: it is not root-relative, not relative to the
referencing file's own directory, and it is not a docs-relative mention.
Measured against a real child's corpus this ONE gap was 34 of 46 findings —
three quarters of the noise the item that funded this fix was filed over,
all of it false.

A repo closes the gap for itself by declaring the root in
`.atelier-floor.json`:

  {
    "roots": {
      "pathscan": {
        "paths": ["src/mypkg"],
        "why": "package source root; prose drops the src/mypkg/ prefix"
      }
    }
  }

Read directly by THIS scanner (`load_declared_roots`), not by `tools/floor.py`
— pathscan has no dependency on `floor.py` by design (it needs only the
stdlib and the sibling `filewalk`, `allowmarker`, `report` and `estate`; see this
docstring's closing paragraph: "a peer who adopts atelier can run it with the
system python3 and no install"), so it parses the one key it needs out of the shared config
file itself rather than depending on `floor.py`'s `Config` class. `floor.py`
does not read the `roots` key at all: an unrecognised top-level key in
`.atelier-floor.json` passes through it unexamined, exactly as any other key
a future tool might add would.

Validated on the same principle `floor.py`'s `scope` and `local` blocks
already carry (`GUARDS.md`: an unexplained or broken exemption fails loudly,
never silently):
  - `why` is REQUIRED — a declared root nobody can state the point of is one
    nobody will re-check when the layout changes.
  - `paths` is a list of strings (or one string); the document itself is a
    JSON object (160/350 SP5).
  - every path in `paths` must be REPO-RELATIVE and must not ESCAPE the repo
    (no leading `/`, no `..` segment, and, resolved through any symlink,
    still inside the repo, 160/350 SP6) — a root naming another tree does not
    add a resolution anchor, it points this scanner somewhere else entirely,
    the same membership rule `floor.py`'s `scope` enforces on itself. `""`
    and `"."` are refused: the repo root is already an anchor.
  - every path must EXIST as a directory in this repo — a declared root that
    isn't there must not read as a root that resolves anything.
A bad declaration is a CONFIG ERROR (`FloorConfigError`), exit 2 — the same
fail-loud contract `.pathscanignore`'s unreasoned globs carry
(`IgnoreFileError`). ABSENCE is NOT an error: no file, or no `roots.pathscan`
key, means no extra roots, so a repo that declares nothing keeps today's
three anchors exactly — this feature cannot change behaviour anywhere it is
not opted into.

Declared roots are tried IN ADDITION to the three base anchors, never
instead of them — widening what counts as "resolves" can only ever drop a
finding, never invent one, the same safety argument THE CHECK step 5 already
makes for the base anchors. The failure message names every anchor actually
tried, so a declared root that still fails to resolve a candidate is visible
on the same line as the base anchors, not silently absent from the
explanation (see `scan_text`).

DETECTION HEURISTIC — the genuinely hard, judgement-heavy part, stated
honestly, not rounded up:

  Distinguishing "a real repo-path reference that should resolve" from
  "arbitrary prose that happens to contain a slash" has no clean rule. The
  heuristic chosen — known-top-dir-prefix OR known-extension-suffix — was
  picked because it is the cheapest test that rejects the dominant false-
  positive shape (an ordinary fraction, ratio, or date-as-numerals: `3/4`,
  `50/50`, `23/07/2026` start with neither a repo dir nor end in a doc
  extension, so none of them become candidates) while still catching two of
  the three cited occurrences (`docs/decisions/` and the ACCESS-style
  pointer) without a repo-specific allowlist of "real" paths to maintain.

  THE THIRD CITED OCCURRENCE IS NOT CAUGHT, and an earlier version of this
  paragraph claimed it was. B11 as the intent record states it — "seed from
  `templates/`" — is a SINGLE-segment token, and `_PATH_TOKEN` requires two
  or more `/`-separated segments, so it yields no candidate at all. The
  single-segment floor is itself a deliberate, defensible choice (see the
  first FALSE NEGATIVE below); the overclaim was the defect, and it is
  corrected here rather than quietly dropped.

  FALSE POSITIVES (a candidate that isn't really a repo-path claim), named:
    - A path-shaped mention of ANOTHER project's tree that happens to share a
      known extension or a coincidental top-dir-shaped prefix (e.g. a worked
      example describing a *different* repo's `docs/method.py`) will be
      checked against THIS repo and flagged if absent, even though the prose
      never claimed it lives here.
    - A version-like or identifier-like token that happens to end in a known
      extension by coincidence has no realistic example in this corpus, but
      is not ruled out by construction.
    - The extension-suffix leg alone (with no top-dir prefix) is the noisier
      of the two — `some/other/thing.py` is a candidate purely because it
      ends `.py`, even in a sentence not making a repo-path claim at all.

  FALSE NEGATIVES (a real broken reference this scanner will NOT catch),
  named:
    - A single-segment top-level file mentioned with no directory at all
      (`see LICENSE`, `read CLAUDE.md`) never matches — the token regex
      requires at least one `/`, a deliberate floor against flagging every
      dotted abbreviation and version number in ordinary prose ("e.g.",
      "v1.2.3") as a one-segment "path".
    - A path built by string concatenation, a variable, or split across a
      line-wrap is invisible to a line-local regex. The same line-local limit
      applies to the BLANKING pass of step 2, in the opposite direction: an
      angle-bracket placeholder span that WRAPS across a line break is never
      matched by `_ANGLE_PLACEHOLDER`, so a path sitting inside it is not
      blanked and is scanned as if it were a live claim — a false POSITIVE
      arising from the same one-line horizon. The date-placeholder exemption
      below covers the common shape of this; the allow marker covers the rest.
    - EMPHASIS-WRAPPED paths are invisible: `**docs/x.md**`, `*docs/x.md*`
      and `_docs/x.md_` all fail to match, because `_PATH_TOKEN`'s lookbehind
      excludes `*`, and an underscore is itself a word character, so no match
      can start inside the emphasis run. Emphasis PLUS backticks — the shape
      `` **`docs/x.md`** `` — IS caught: the backticks give a clean
      boundary. Emphasis runs are not stripped before token-hunting: the
      house names paths in backticks, so this shape is rare here, and
      stripping `*`/`_` runs correctly (they nest, and `_` is legal inside a
      filename) is more machinery than the class earns. A named gap, not a
      fixed one.
    - A genuinely broken path sharing a line with a `TODO` cue about
      something ELSE scans clean. The stub exemption below is LINE-level by
      design (the narrowing is stated there), and this is its cost:
      ``fix `docs/ghost.md` — TODO tidy this prose later`` yields no finding
      even though the TODO was never about the path.
    - A genuinely broken reference that avoids both legs of the heuristic —
      no known top-dir prefix, no known extension (a bare directory name with
      no extension, one level deep, e.g. a made-up `foo/bar` with neither
      cue) — scans clean. This is the accepted cost of a heuristic that does
      not hard-code every real directory name as a second allowlist.
    - Leading `/` ROOT-ANCHORED bare-prose mentions (`/docs/x.md`,
      `/.well-known/security.txt`) are not picked up as candidates: the
      token regex's lookbehind excludes `/`, so no match can start at the
      first segment of such a path. Same shape as the angle-bracket blind
      spot above — distinguishing a genuine root-relative repo mention from
      a site URL path or the tail of a just-blanked placeholder is not
      attempted; all of them are skipped rather than guessed at. Note the
      leading `/` is the ONLY reason they are skipped, not "the match must
      start at a word character": the token class also admits `.`, `-`, `*`
      and `?` as a first character, so `.github/workflows/ci.yml` in bare
      prose IS a candidate.
      UNTIL 2026-08-10 THIS BULLET DESCRIBED AN INTENT THE CODE DID NOT
      HONOUR (E8, reported by a child repo). The skip was not whole: a
      hyphen anywhere before the token's last `/` let the match resync
      mid-path, so `/.well-known/security.txt` was extracted as
      `known/security.txt` and reported missing — a truncated path nobody
      wrote, flagged against a file that existed. `/docs/x.md` (no hyphen)
      really was skipped, which is why the class hid behind a bullet that
      read as true. Fixed at the regex, not at the call site: see
      `_PATH_TOKEN`'s comment for the invariant that closes it.

  The fabricated-quote subset of the S2 proposal (`foundation H3` — a quote
  attributed to a doc that never said it) is explicitly OUT OF SCOPE per the
  brief: it requires reading semantic meaning, not resolving a path, and
  stays review-only.

EXEMPTIONS, same three-layer shape as the sibling scanners:

  * STUB / DELIBERATELY-FUTURE PATHS. If the SAME LINE carries a `TODO` cue
    (case-insensitive, e.g. `<!-- TODO -->`) or the literal phrase
    "(none yet)" (case-insensitive), the whole line is exempt — the doc is
    explicitly flagging the path as not-yet-real, not silently claiming it
    exists. Narrowed to the same line, not a fuzzy "nearby" window: a
    line-local cue is unambiguous; guessing whether a cue two lines up still
    applies is not (an honest narrowing, not a rounding-up).
  * ILLUSTRATIVE / PLACEHOLDER PATHS. A token containing a glob wildcard
    (`*` or `?`) is skipped (`src/**/*.go`); a token starting with the literal
    `path/to` (case-insensitive) is skipped (the S2 rule's own named
    placeholder shape); angle-bracket-wrapped spans are blanked before
    candidate-hunting even starts (see THE CHECK, step 2); a token
    immediately followed by an ellipsis (`…` or `...`) is skipped — a
    "truncated for brevity" marker, e.g. `` `docs/reviews/2026-07-10-…` ``
    (found live on this repo's own baseline run), the same shape-not-claim
    signal as `path/to/thing`; and a token carrying a DATE/TIME PLACEHOLDER
    segment — the literal uppercase `YYYY` or `HHMM` — is skipped, because
    `docs/reviews/YYYY-MM-DD-HHMM-slug.md` is a naming-convention TEMPLATE,
    not a claim that some file of that literal name exists. Deliberately
    narrow: only `YYYY` and `HHMM` are cues. `MM` and `DD` alone are not,
    because two-letter uppercase runs occur in ordinary filenames and would
    exempt real paths; a template that reaches for `MM`/`DD` in practice
    always writes `YYYY` first.
  * A PATH SAID TO BE IN A PRIVATE REPO. `` `docs/x.md` (private repo) `` is
    skipped (320/170): the words "(private repo)", in any case, straight after
    the path or its closing backtick, say it is not in this tree. Only that one
    path is skipped, never the rest of its line, and only for those exact
    words: `(a private repo)`, the words on the next line, and a repo's NAME
    written before the path are all still checked. WHAT IS NO LONGER FLAGGED: a
    path that is really this repo's own, is stale, and carries the words.
  * THE ALLOW MARKER / IGNORE FILE. `pathscan:allow: <reason>` anywhere on a
    line exempts every candidate on that line. The grammar is the shared one
    (`allowmarker.py`: word boundary, colon, non-empty reason), so a bare
    mention of the marker text, or a scope with no reason after it, exempts
    nothing. A glob in `.pathscanignore` at the scan root exempts a path
    wholesale.

STATED RESIDUAL, HONESTLY (do not round this to "solved" or "clean"):

  * This is a FIRST-OF-KIND heuristic, reviewed ONCE (see STATUS above). Its
    accuracy is bounded, not proven — see DETECTION HEURISTIC above for the
    named false-positive and false-negative shapes, several of which the
    review added because the first version of this header missed them. A
    noisy baseline over this repo's own RECORDS is EXPECTED and permanent,
    not a bug to silently round away; see SCOPE below for which surface that
    noise does and does not live on.
  * Three-anchor resolution (root / own-directory / docs-anchor-in-either-
    form, see THE CHECK step 5), plus any repo-declared extra root (step 6),
    closes the dominant noise sources found on this repo's own corpus, but
    is still a fixed set of heuristic anchors, not a grammar: a path meant
    relative to some OTHER file's directory, or a repo whose doc tree isn't
    named `docs/`, still won't resolve unless the repo declares a root for
    it, and is flagged even if a human reader would understand it from
    context. The `docs` name is hard-coded in the docs anchor's own two
    forms — atelier-shaped, and a stated residual for any adopter whose doc
    tree is named otherwise (a declared root works around it per-repo; the
    hard-coded name itself is not fixed by this).
  * SILENT FALSE NEGATIVE, the price of every widening above: because a
    candidate passes if it resolves under ANY anchor, a reference that is
    genuinely WRONG can be masked by a same-named file under a different
    anchor. `method/RECORD.md` written from a root file, meaning some other
    repo's `method/RECORD.md`, resolves against `<root>/docs/` and scans
    clean. The scanner checks EXISTENCE SOMEWHERE, not correctness — it can
    prove a path is broken, never that it is right.
  * A bare mention with no extension at all (`tools/README`,
    `instruments/README` — GitHub's directory-index convention) IS now
    retried with `.md`/`.markdown` appended under every anchor, so
    `tools/README` finds `tools/README.md`. Monotone-safe (it can only drop
    findings) and grounded in the convention, not in the count. Its cost is
    the masking class above in miniature: a reference to a genuinely absent
    DIRECTORY `foo/bar` scans clean if a file `foo/bar.md` happens to exist.
    Only a fully extensionless token is retried; `docs/decisions/0001` is
    tried as `0001.md` and, no such file existing, stays flagged.
  * Directories and files are both accepted as "resolves" — a candidate
    ending in a known extension that turns out to be a directory on disk (or
    vice versa) is NOT distinguished; only existence is checked, matching
    `linkscan`'s own file-vs-directory looseness.
  * SCOPE, and why the default is not the whole story. With no paths given
    the scanner walks `<root>/docs` (mirrors `datescan`); code comments,
    commit messages, and non-Markdown prose are out of scope entirely. But
    `docs/` alone CANNOT SEE THIS SCANNER'S OWN MOTIVATING CASE — S2's first
    citation is a ROOT README naming `docs/decisions/`. Root-level `*.md`
    files are fully scannable (pass them as explicit paths) and, since
    anchor 4, they come back clean rather than false-positiving wholesale.
    The scope a GATE should bind on is therefore the DOCTRINE SURFACE plus
    the root files that are live doctrine — `docs/method docs/build
    docs/decisions README.md CLAUDE.md SECURITY.md` — all of it prose that
    is true NOW and must resolve NOW.
    RECORDS are deliberately NOT gateable, and that includes two root-level
    `*.md` files: `CHANGELOG.md` and `ROADMAP-DONE.md` are records as much
    as `docs/reviews/` and `docs/sessions/` are, and so is every CLOSED
    board item (`docs/roadmap/<section>/<item>.md` whose state line is
    `- [x]`, read by `board.item_state`; 320/880): open, claimed and
    review-queued items, and section READMEs, stay scanned. A record legitimately names
    the tree as it stood when it was written — since-renamed tools, other
    repos' trees, ephemeral worktrees, gitignored paths — and this scanner
    has no time axis, so records can never come clean without mass
    allow-markers that would falsify the record itself. Scan them advisory
    or not at all. So `*.md` at the root is NOT the right gate glob; name
    the live root files. Where the gate is actually wired is a decision for
    the caller, not a claim made here.

Exit codes (fail-safe — anything but a clean scan is non-zero, UNLESS --warn):
  0  clean; or --warn was given (advisory rollout — never blocks)
  1  findings, and --warn was NOT given
  2  usage / config error (a broken scan is NOT a pass)

Zero third-party dependencies; stdlib only, so a peer who adopts atelier can
run it with the system python3 and no install — and CI needs nothing but
Python.
"""

from __future__ import annotations

import argparse
import codecs
import fnmatch
import json
import re
import sys
from dataclasses import dataclass, field, asdict
from pathlib import Path, PurePosixPath

sys.path.insert(0, str(Path(__file__).resolve().parent))
import filewalk  # noqa: E402
import allowmarker  # noqa: E402
import anchoredrx  # noqa: E402
import report  # noqa: E402
import estate  # noqa: E402
import board  # noqa: E402  (only `item_state` and `BOARD_DIR`, 320/880)

# A line carrying this marker is intentionally exempt from every check on
# that line. Same tightened contract as datescan (DSR8): word boundary, then
# a colon and a non-empty reason, so a bare mention of the marker text alone
# does not silently exempt the line.
ALLOW_MARKER = "pathscan:allow"
ALLOW_SCOPE_RX = allowmarker.marker_rx(ALLOW_MARKER, scope="one", group="kind")

# The one kind a marker's scope can name (160/480 AM4): this scanner has one
# finding kind, so the line already IS the narrowest allowance and a sub-rule
# would be ceremony rather than narrowness (`method/GUARDS.md`, rule a). The
# unscoped form and `:missing-path:` are the same hatch; a scope naming
# anything else keeps the whole-line reach (`allowmarker.covers`).
FINDING_KINDS = frozenset({"missing-path"})


def parse_allow(line: str) -> str | None:
    """The scope of the line's allow-marker, or None if it carries none.

    `""` is the unscoped form; `"missing-path"` is the one kind named.
    A marker with no reason returns None — a mention, not an exemption."""
    return allowmarker.scope_of(ALLOW_SCOPE_RX, line, "kind")


# 110/120 — the run-wide cap on fully built findings, reused from leakscan /
# secretscan / conflictscan (020/380) rather than re-derived: each held
# `Finding` costs on the order of 1 KiB (its target and detail are clipped to
# `MAX_HELD_TEXT_CHARS`, BP4), so ~50 MiB of findings regardless of input
# size. Past it a finding is COUNTED (`Tally.findings_over_cap`),
# never dropped silently, and the true total is `len(findings) + over_cap`.
MAX_MATERIALIZED_FINDINGS = 50_000


@dataclass
class Tally:
    """What the scan removed AFTER finding it — rule (b) of `method/GUARDS.md`.

    A guard that subtracts silently prints the same clean tick for "nothing
    matched" and "everything matched and was exempted"."""
    by_marker: dict[str, int] = field(default_factory=dict)
    files_by_glob: int = 0
    files_by_records: int = 0
    # 110/120 — see MAX_MATERIALIZED_FINDINGS. Every pathscan finding is one
    # kind, so one counter suffices.
    findings_over_cap: int = 0
    # 160/490 PX1 — brace tokens skipped because their FILE had spent its
    # expansion allowance (`_MAX_EXPANSIONS_PER_FILE`): counted, never silent.
    brace_tokens_over_cap: int = 0
    # 115/130 coverage: Markdown files read as sources, and the candidate
    # repo-path references evaluated in them, so a tree with no candidate to
    # check reads differently from a tree whose references all resolve.
    files_opened: int = 0
    refs_checked: int = 0
    # 110/060 - the `review-by` dates `.pathscanignore`'s globs declare
    # (`allowmarker.read_ignore_deferments`). A lapsed or unreadable date
    # WARNS and never blocks.
    deferments: list = field(default_factory=list)
    # 110/060 part 4 - the `review-by` dates a counted line marker's reason
    # declares (`allowmarker.record_marker_deferment`); warn-only, like the
    # glob form, and reported on the same `deferments:` line.
    marker_deferments: list = field(default_factory=list)
    _materialized: int = field(default=0, repr=False, compare=False)

    def deferment_report(self) -> str:
        return allowmarker.deferment_report(
            IGNORE_FILE, self.deferments + self.marker_deferments)

    def coverage(self) -> str:
        return report.coverage_line(self.files_opened, self.refs_checked,
                                    unit="path reference(s) checked",
                                    noun="Markdown file(s) opened",
                                    units_what="path references")

    @property
    def marker_total(self) -> int:
        return sum(self.by_marker.values())

    def accepted_parts(self) -> list[tuple[int, str]]:
        """What the scan met and then excused by a mechanism the repo wrote
        down (020/040): allow-markers and `.pathscanignore` globs. Not the record
        files the scan leaves out by default (its own rule, counted on
        `suppressed:` and lifted by `--include-records`), and not the over-cap
        or brace-cap counts (coverage gaps, said on their own lines)."""
        return report.marker_glob_parts(self.marker_total, self.files_by_glob,
                                        IGNORE_FILE)

    def take_finding_slot(self) -> bool:
        """True if a finding may still be fully built and held; False once
        the run-wide cap is reached, in which case it is counted in
        `findings_over_cap` instead and the caller builds nothing."""
        if self._materialized < MAX_MATERIALIZED_FINDINGS:
            self._materialized += 1
            return True
        self.findings_over_cap += 1
        return False

    def note_marker(self, kind: str) -> None:
        self.by_marker[kind] = self.by_marker.get(kind, 0) + 1

    def summary(self) -> str:
        """One stable line, known zeros printed, so two runs compare. The
        over-cap count prints every run, 0 included, exactly as leakscan,
        secretscan and conflictscan do (the field set never varies)."""
        return report.suppressed_line(
            [f"{self.marker_total} by allow-marker",
             f"{self.files_by_glob} file(s) by .pathscanignore",
             f"{self.files_by_records} record file(s) excluded by default",
             report.cap_part(self.findings_over_cap, MAX_MATERIALIZED_FINDINGS),
             f"{self.brace_tokens_over_cap} brace token(s) past the "
             f"{_MAX_EXPANSIONS_PER_FILE}-alternative per-file cap "
             "(counted, not checked)"],
            breakdown=self.by_marker)


# Only these extensions are scanned as SOURCE files — dated/dotted repo docs,
# not code or config elsewhere. Matches linkscan/datescan's MARKDOWN_SUFFIXES.
MARKDOWN_SUFFIXES = {".md", ".markdown"}

# Paths never worth walking — VCS, dependency, and tool-cache dirs. Matches
# the sibling scanners (see linkscan.py's header for why an ambiguous name
# like `build`/`dist` is deliberately absent from this list).
SKIP_DIR_NAMES = {".git", "node_modules", "__pycache__", ".venv", "venv",
                  ".mypy_cache", ".ruff_cache", ".pytest_cache",
                  ".idea", ".vscode"}

# Known top-level repo directories. A candidate path starting with one of
# these is very likely a genuine repo-path claim, not incidental prose.
KNOWN_TOP_DIRS = (
    "docs/", "tools/", "skills/", "commands/", "instruments/",
    ".github/", ".claude/", ".claude-plugin/",
)

# Known doc/code file extensions. A candidate path ENDING in one of these,
# even without a known top-dir prefix, is likely a genuine file reference —
# the noisier of the two legs (see header's DETECTION HEURISTIC).
KNOWN_EXTENSIONS = (
    ".md", ".markdown", ".py", ".yml", ".yaml", ".json", ".sh", ".txt",
)

# A path-shaped token: 2+ segments joined by `/`, not preceded by another
# such character (so it's matched whole, not as a substring of a longer
# run). The character class includes `*` and `?` so a glob example
# (`src/**/*.go`) is captured WHOLE — letting the placeholder filter (which
# checks for those characters) see them, rather than the regex silently
# truncating the token before the wildcard and leaving a shorter, innocent-
# looking candidate behind. The lookbehind EXCLUDES `*`/`?` too (not just
# `\w./`) for the same reason — without it, a match could spuriously START
# right after a wildcard character (e.g. `toolu_*.txt/.json` splitting into
# a truncated `.txt/.json` candidate, found live on this repo's own baseline
# run), defeating the very placeholder check the whole-token capture above
# was for. Deliberately excludes a leading `/` via the lookbehind — a
# leading `/` (root-relative, or the tail of a just-blanked `<placeholder>`)
# is out of scope, see the header's named false-negative.
#
# THE LOOKBEHIND MUST EXCLUDE EVERY CHARACTER THE TOKEN CLASS ACCEPTS, plus
# `/`. That is the whole invariant, and the ONE character missing from it —
# the hyphen — was a real defect (E8, reported by a child repo 2026-08-09,
# fixed 2026-08-10). A run of token characters is only ever blocked at its
# START by a preceding `/`, because every other lookbehind character is
# itself in the token class and so would have been consumed as part of the
# same run. So a hyphen inside a `/`-anchored run was the one place a match
# could resync mid-token: `/.well-known/security.txt` yielded
# `known/security.txt` — a path nobody wrote, reported missing against a file
# that plainly existed. Same shape as the `*`/`?` hole above, same fix. The
# leading-`/` skip is therefore now what the header always claimed it was:
# the token is skipped WHOLE, never truncated into a plausible-looking lie.
#
# BRACE EXPANSION (320/010 class C). A `{a,b}` group is part of the token, so
# `docs/COLLECTING-{X,Y}.md` is matched WHOLE rather than truncated to
# `docs/COLLECTING-` (the `{` used to end the run). Only a balanced, flat
# `{...}` group with no `/` or whitespace inside is accepted as a token
# piece; `{` and `}` also join the lookbehind (same invariant as above), and
# `iter_candidates` skips a token that opens right after `$`, so
# `${HOME}/x.md` is skipped whole as it always was, never expanded.
# `iter_candidates` then expands the groups and checks each alternative.
_PATH_TOKEN = re.compile(
    r"(?<![\w.\-/*?{}])(?:[\w.\-*?]|\{[^{}\s/]*\})+"
    r"(?:/(?:[\w.\-*?]|\{[^{}\s/]*\})+)+")

_BRACE_GROUP = re.compile(r"\{([^{}]*)\}")

# Most alternatives one token may expand to before it is skipped rather than
# checked; a runaway cross-product is not a path anyone wrote by hand.
_MAX_BRACE_EXPANSION = 64

# Most alternatives ONE FILE may expand to in all (160/490, PX1). The per-token
# cap above bounds a token, not a line or a file: 25,000 tokens of 64
# alternatives each on one line took 142 s and 1.8 GB before the finding cap,
# and still ~100 s after it, because every alternative is resolved on disk.
# Grounded in the corpus, not fitted to a probe: the busiest real file across
# every repo with a floor config expanded 35 alternatives in all, so 1,024
# leaves about thirty times that and ends the cost at a fixed constant per file.
# A token that would pass the cap is skipped whole (never half-expanded) and
# COUNTED (`Tally.brace_tokens_over_cap`), printed every run, a known zero
# included.
_MAX_EXPANSIONS_PER_FILE = 1024


class _ExpansionBudget:
    """One file's remaining brace-expansion allowance (160/490, PX1)."""

    def __init__(self, limit: int | None = None):
        self.remaining = _MAX_EXPANSIONS_PER_FILE if limit is None else limit
        self.skipped = 0            # tokens skipped whole for want of budget

    def take(self, n: int) -> bool:
        if n > self.remaining:
            self.skipped += 1
            return False
        self.remaining -= n
        return True


def _expand_braces(token: str) -> list[str] | None:
    """Expand `{a,b}` groups in `token`, left to right. Returns [token] when
    there is no brace; None when the token must be SKIPPED whole: a group
    with no comma (`{slug}`, `{1..3}` — a template placeholder or range, not
    a list of real names, the same shape-not-claim call as `<repo>`), or an
    expansion beyond `_MAX_BRACE_EXPANSION`. An empty alternative
    (`x{,.bak}`) is legal and expands to nothing."""
    results = [token]
    while any("{" in r for r in results):
        nxt: list[str] = []
        for r in results:
            m = _BRACE_GROUP.search(r)
            if not m:
                nxt.append(r)
                continue
            if "," not in m.group(1):
                return None
            for alt in m.group(1).split(","):
                nxt.append(r[:m.start()] + alt + r[m.end():])
        if len(nxt) > _MAX_BRACE_EXPANSION:
            return None
        results = nxt
    return results

# Angle-bracket placeholder span, e.g. `<repo>/docs/foo.md` or bare `<repo>`.
_ANGLE_PLACEHOLDER = re.compile(r"<[^<>]*>")

# A scheme URL (http:, mailto:, ftp'ish…) or protocol-relative `//host`.
_SCHEME_URL_RX = re.compile(r"\b[a-zA-Z][a-zA-Z0-9+.\-]*://\S+|//\S+|\bmailto:\S+")


class _SchemeUrl:
    """`_SCHEME_URL_RX`'s matches in linear time (BP9, 160/640). Its first
    branch restarts the scheme run at every word boundary, so a long run of
    dotted words cost O(n^2) (80 KB took 5.5 s, a 1 MiB window about a
    quarter of an hour). The first branch goes through `anchoredrx`, which
    tries a run once (the GT1 fix); the other two branches start only at
    `//` or `mailto:` and stay plain. Leftmost wins, the first branch on a
    tie, exactly as the alternation decides, so the matches are the same."""

    original = _SCHEME_URL_RX
    pattern = _SCHEME_URL_RX.pattern
    flags = _SCHEME_URL_RX.flags
    _scheme = anchoredrx.AnchoredRx(
        re.compile(r"\b[a-zA-Z][a-zA-Z0-9+.\-]*://\S+"),
        run=r"[a-zA-Z0-9+.\-]+", literal="://", start=r"\b[a-zA-Z]")
    _rest = re.compile(r"//\S+|\bmailto:\S+")

    def search(self, line: str, pos: int = 0) -> "re.Match[str] | None":
        a = self._scheme.search(line, pos)
        b = self._rest.search(line, pos)
        if a is None:
            return b
        if b is None or a.start() <= b.start():
            return a
        return b

    def finditer(self, line: str):
        pos = 0
        while True:
            m = self.search(line, pos)
            if m is None:
                return
            yield m
            pos = m.end()

    def sub(self, repl, line: str) -> str:
        out, last = [], 0
        for m in self.finditer(line):
            out.append(line[last:m.start()])
            out.append(repl(m))
            last = m.end()
        out.append(line[last:])
        return "".join(out)


_SCHEME_URL = _SchemeUrl()

# A leading home-path prefix: bare `~` or `~name`, immediately before the `/`
# that makes it look path-shaped. Blanked so `~claude/nosuch/same.sh` is
# skipped the same way `~/nosuch/same.sh` already was — see THE CHECK, step 2.
# The lookbehind keeps this to a PREFIX position (start of line, or after
# whitespace/punctuation) so a mid-word `~` — unusual here, but not this
# scanner's to interpret — is left alone rather than blanked on a guess.
_HOME_PATH_PREFIX = re.compile(r"(?<![\w~])~[\w.\-]*(?=/)")

# A Markdown link/image DESTINATION only — `](dest)` or `](dest "title")` —
# matches linkscan's own destination shape, so the same span is skipped here.
_LINK_DEST = re.compile(
    r"\]\(\s*(<[^>]*>|(?:[^()\s]|\([^()\s]*\))+)(?:\s+(?:\"[^\"]*\"|'[^']*'))?\s*\)")

_FENCE = re.compile(r"^(`{3,}|~{3,})")

# Same-line stub cues: a TODO marker anywhere, or the literal phrase
# "(none yet)" — see header's STUB exemption.
_STUB_CUE_RX = re.compile(r"\btodo\b|\(none yet\)", re.IGNORECASE)

# A date/time PLACEHOLDER segment inside a token — the literal uppercase
# `YYYY` or `HHMM` of a naming-convention template such as
# `docs/reviews/YYYY-MM-DD-HHMM-slug.md`. Case-SENSITIVE and deliberately
# narrow: `MM`/`DD` alone are not cues (two-letter uppercase runs occur in
# real filenames), and a template that uses them writes `YYYY` first anyway.
# This is the placeholder shape angle-bracket blanking misses when the
# `<...>` span wraps across a line break — see header, FALSE NEGATIVES.
_DATE_PLACEHOLDER_RX = re.compile(r"YYYY|HHMM")

# Suffixes tried when an extensionless token might be naming a directory
# index (GitHub's convention): `tools/README` is really `tools/README.md`.
_INDEX_SUFFIXES = (".md", ".markdown")


# BP4 (160/640): the finding cap counts findings, and a held finding used to
# carry its whole token twice (target and detail), so 1,200 findings of 50 KB
# tokens held 609 MiB. Clipping both makes the cap's ~1 KiB-per-finding
# premise true: no real path token is near this length.
MAX_HELD_TEXT_CHARS = 512


def clip_held(text: str) -> str:
    """`text` cut to `MAX_HELD_TEXT_CHARS`, saying how much was cut."""
    if len(text) <= MAX_HELD_TEXT_CHARS:
        return text
    return f"{text[:MAX_HELD_TEXT_CHARS]}…(+{len(text) - MAX_HELD_TEXT_CHARS} chars)"


@dataclass
class Finding:
    path: str          # the flagged Markdown file (repo-relative)
    line: int
    kind: str          # "missing-path"
    target: str        # the candidate token, as matched (post-trim), clipped
    detail: str        # human hint at what's missing, clipped

    def __post_init__(self) -> None:
        self.target = clip_held(self.target)
        self.detail = clip_held(self.detail)


# The inlined-floor stamp pair (child/copy side), COPIED from
# `tools/stampscan.py` (`_STAMP_BEGIN_RX`/`_STAMP_END_RX`, `FLOOR_SOURCE`/
# `FLOOR_REGION`) so this tool does not import `stampscan` - a test pins the
# two in step. Same anchoring as stampscan: the marker opens the (stripped) line.
_STAMP_BEGIN_RX = re.compile(
    r"^<!--\s*stamp:begin\s+source=(?P<source>\S+)\s+region=(?P<region>\S+)"
    r"(?:\s+narrow=(?P<narrow>.(?:.*?\S)??))?\s*-->"
)
_STAMP_END_RX = re.compile(r"^<!--\s*stamp:end\s*-->")
FLOOR_SOURCE = "docs/method/PROPAGATION.md"
FLOOR_REGION = "floor"


def floor_region_skipped(root: Path) -> bool:
    """True when a `stamp:begin … region=floor` block in a scan of `root`
    should be skipped (320/610). That text is a verbatim copy of atelier's
    floor, checked by `stampscan` against the canonical copy, NOT by the
    copying repo's own tree — it names atelier-relative paths
    (`method/TOOLBOX.md`) no child can resolve, and the child cannot silence
    the finding without drifting from the canonical text. So the skip applies
    exactly where the canonical source is NOT in the tree: if `root` holds
    `docs/method/PROPAGATION.md` it IS atelier (or a repo carrying the
    canonical source), the stamped copy there can be checked against the
    tree, and it still is.

    The convention this rests on is the file's name alone: a repo that keeps a
    `docs/method/PROPAGATION.md` of its own is read as the canonical source, so
    a stamped floor there is scanned and its atelier-only path is reported
    (160/997 FK8)."""
    return not (root / FLOOR_SOURCE).is_file()


class _FenceState:
    """Fence-tracking state, shared by the in-memory reader (`_content_lines`)
    and the streaming file reader (`_iter_file_content_lines`) so the two can
    never drift apart (`tools/fence.py`'s rule). Fence pairing
    matches linkscan/datescan exactly: a fence closes only on a run of the
    same character at least as long as the opener, no trailing info string
    on the closer. A fence DELIMITER is a handful of characters, so it always
    fits in a line's FIRST read window; the streaming reader therefore calls
    `is_content` only there, and a continuation window just inherits
    `skipping`.

    With `skip_floor` the state also tracks a `stamp:begin … region=floor` …
    `stamp:end` block (320/610, see `floor_region_skipped`): every line from
    the begin marker to the end marker, markers included, is not content.
    Markers are recognised only OUTSIDE a fence, as stampscan does (a fenced
    EXAMPLE of the markers is not a stamp), and fence state keeps tracking
    inside the region, so a fence opened in the region is still closed the
    same way it always was. An unterminated begin skips to end of file;
    stampscan reports that as a malformed stamp, so it is not silent."""

    def __init__(self, skip_floor: bool = False):
        self.in_fence = False
        self.fence_char = ""
        self.fence_len = 0
        self.skip_floor = skip_floor
        self.in_region = False

    @property
    def skipping(self) -> bool:
        """What a continuation window of an overlong line inherits."""
        return self.in_fence or self.in_region

    def _in_floor_region(self, line: str) -> bool:
        """Advance the floor-region state on a line seen OUTSIDE a fence;
        True when the line is a region marker or inside the region."""
        stripped = line.strip()
        if not self.in_region:
            m = _STAMP_BEGIN_RX.match(stripped)
            if m and m.group("source") == FLOOR_SOURCE \
                    and m.group("region") == FLOOR_REGION:
                self.in_region = True
                return True
            return False
        if _STAMP_END_RX.match(stripped):
            self.in_region = False
        return True

    def is_content(self, line: str) -> bool:
        stripped = line.lstrip()
        m = _FENCE.match(stripped)
        if self.in_fence:
            if m and m.group(1)[0] == self.fence_char and len(m.group(1)) >= self.fence_len \
                    and stripped.rstrip() == m.group(1):
                self.in_fence = False
            return False
        skipped = self.skip_floor and self._in_floor_region(line)
        if m:
            self.in_fence = True
            self.fence_char = m.group(1)[0]
            self.fence_len = len(m.group(1))
            return False
        return not skipped


def _content_lines(text: str, skip_floor: bool = False):
    """Yield (lineno, line) for lines outside fenced code blocks, from an
    in-memory string (what `scan_text` and direct tests use). Real files go
    through `_iter_file_content_lines` instead (110/120)."""
    state = _FenceState(skip_floor)
    for lineno, line in enumerate(text.splitlines(), start=1):
        if state.is_content(line):
            yield lineno, line


# Streaming-read tuning (110/120): the same mechanism as secretscan's 020/370
# and leakscan's 020/380 reader, with this guard's own window size. Every
# constant is FIXED, independent of the file or tree scanned: peak memory
# reading ANY one file is bounded by LINE_WINDOW_BYTES + LINE_WINDOW_OVERLAP
# (plus one READ_CHUNK_BYTES), never by the file's size. The window is
# grounded in this tool's own shape, as linkscan's is: a path token is
# bounded by PATH_MAX-ish lengths (a few KiB), so a 4 KiB overlap keeps any
# real token whole in one window, and 256 KiB is far more generous than any
# real Markdown line. Copied, not imported (each guard's reader differs).
READ_CHUNK_BYTES = 1 * 1024 * 1024
LINE_WINDOW_BYTES = 256 * 1024
LINE_WINDOW_OVERLAP = 4 * 1024
# Every line end `str.splitlines()` honours, `\r\n` as one. The reader used to
# split on `\n` alone and leave the rest to `splitlines()` on each piece, so a
# stretch of 256 KiB with no `\n` (a lone-CR file) became windows with one
# line number and one fence verdict, and a fence at the top could silence the
# whole file (BP1, 160/640); a form feed before `\n` counted as one line end
# where `splitlines()` counts two (BP6).
_LINE_END = re.compile("\r\n|[\n\r\x0b\x0c\x1c\x1d\x1e\x85\u2028\u2029]")


def _iter_physical_segments(path: Path):
    """Yield `(text, is_final_window)` for each physical line of `path`
    (split on every `_LINE_END`, as `str.splitlines()` splits), decoding in
    fixed chunks. A line longer than
    `LINE_WINDOW_BYTES` comes out as several windows sharing
    `LINE_WINDOW_OVERLAP` characters; every window but the last is
    `is_final_window=False`. No binary sniff: `Path.read_text` never had
    one, and a NUL-bearing .md must keep being scanned. Offsets walk
    forward instead of re-slicing the remainder per line, so a chunk of
    many short lines costs linear time, not quadratic."""
    decoder = codecs.getincrementaldecoder("utf-8")(errors="replace")
    pending = ""
    with open(path, "rb") as fh:
        while True:
            chunk = fh.read(READ_CHUNK_BYTES)
            if not chunk:
                break
            pending += decoder.decode(chunk)
            start = 0
            while True:
                m = _LINE_END.search(pending, start)
                if m is None:
                    break
                if m.end() == len(pending) and pending[m.start()] == "\r":
                    break       # a `\r\n` may straddle the chunk cut: wait
                yield pending[start:m.start()], True
                start = m.end()
            if start:
                pending = pending[start:]
            if len(pending) >= LINE_WINDOW_BYTES:
                yield pending, False
                pending = pending[-LINE_WINDOW_OVERLAP:]
        pending += decoder.decode(b"", final=True)
        start = 0
        for m in _LINE_END.finditer(pending):   # EOF: a held `\r` ends a line
            yield pending[start:m.start()], True
            start = m.end()
        if start < len(pending):
            yield pending[start:], True


def _iter_file_content_lines(path: Path, skip_floor: bool = False):
    """Yield `(lineno, line, first_window, final_window)` for lines outside
    fenced code, streaming `path` (110/120). Replaces `read_text()` +
    `splitlines()`, which held the file whole. Line numbers and fence state
    match the old reader: the physical reader splits on every line end
    `str.splitlines()` honours (`\r`, `\x0c`, U+2028…, `\r\n` as one), so
    only a stretch of `LINE_WINDOW_BYTES` with no line end of any kind is
    windowed. Its windows are ONE line number whose fence verdict is taken on
    its first window, and an allow marker or stub cue reaches only the window
    it sits in (BP5, 160/640): on such a line a marker at one end does not
    exempt a path at the other."""
    state = _FenceState(skip_floor)
    lineno = 1
    first = True
    for seg, final in _iter_physical_segments(path):
        if first and final:
            for line in (seg.splitlines() or [""]):
                if state.is_content(line):
                    yield lineno, line, True, True
                lineno += 1
            continue
        content = state.is_content(seg) if first else not state.skipping
        if content:
            yield lineno, seg, first, final
        if final:
            lineno += 1
            first = True
        else:
            first = False


def _blank_span(line: str, m: "re.Match[str]") -> str:
    return line[:m.start()] + " " * (m.end() - m.start()) + line[m.end():]


# Longest line (characters) that still gets the exact blank-and-rescan loop
# below. That loop restarts every search at column 0 after each blanking, so
# it is quadratic in the number of matches on a line; beyond this the cost is
# measured in minutes per line (110/120). Past it each pattern is applied in
# ONE left-to-right pass. The two differ only where blanking one span creates
# a NEW match out of the spaces it left (e.g. `<a <b> c>` nesting), an
# adversarial shape that does not occur in ordinary prose; below the
# threshold, which covers every real line, behaviour is untouched.
_EXACT_BLANK_MAX_CHARS = 16 * 1024


def _strip_non_candidates(line: str) -> str:
    """Blank angle-bracket placeholders, scheme URLs, leading home-path
    prefixes, and Markdown link destinations before candidate-hunting — see
    header, THE CHECK step 2."""
    out = line
    if len(out) > _EXACT_BLANK_MAX_CHARS:
        for rx in (_ANGLE_PLACEHOLDER, _SCHEME_URL, _HOME_PATH_PREFIX, _LINK_DEST):
            out = rx.sub(lambda m: " " * (m.end() - m.start()), out)
        return out
    for rx in (_ANGLE_PLACEHOLDER, _SCHEME_URL, _HOME_PATH_PREFIX):
        while True:
            m = rx.search(out)
            if not m:
                break
            out = _blank_span(out, m)
    while True:
        m = _LINK_DEST.search(out)
        if not m:
            break
        out = _blank_span(out, m)
    return out


def _is_stub_marked(line: str) -> bool:
    return bool(_STUB_CUE_RX.search(line))


def _is_placeholder(token: str) -> bool:
    if "*" in token or "?" in token:
        return True
    if token.lower().startswith("path/to"):
        return True
    if _DATE_PLACEHOLDER_RX.search(token):
        return True
    return False


def _is_known_candidate(token: str) -> bool:
    lower = token.lower()
    if lower.startswith(KNOWN_TOP_DIRS):
        return True
    return lower.endswith(KNOWN_EXTENSIONS)


def _trim_trailing_period(token: str) -> str:
    """A single trailing sentence period (`` `foo.md`. `` at a sentence's
    end) is not part of the path. Only ONE trailing dot is trimmed — a
    literal `..` or more is left alone rather than guessed at."""
    if token.endswith(".") and not token.endswith(".."):
        return token[:-1]
    return token


def _is_elided(match_text: str, cleaned: str, match_end: int) -> bool:
    """True if the token is truncated by an ellipsis — a deliberate "shown
    for brevity, not a complete path" marker (`docs/reviews/2026-07-10-…`,
    found live on this repo's own baseline run), the same shape-not-claim
    signal as `path/to/thing`. Two forms, checked differently because a
    literal ASCII `...` is made of `.` characters the token regex's own
    character class already accepts — so a 3+ dot run gets SWALLOWED INTO
    the match itself, not left dangling after it (unlike a single Unicode
    `…`, which isn't in the class and so naturally stops the match right
    before it):
      - the match's own tail is a run of 3+ literal dots (ASCII `...`);
      - OR the match is immediately followed by a single Unicode `…`."""
    if match_text.endswith("..."):
        return True
    return cleaned[match_end:match_end + 1] == "…"


_PRIVATE_REPO_LABEL = re.compile(r"`*[ \t]*\(private repo\)", re.IGNORECASE)


def _is_labelled_private(cleaned: str, match_end: int) -> bool:
    """True if "(private repo)" stands straight after the token (320/170): the
    line itself says the path is in another tree. See the header, EXEMPTIONS."""
    return _PRIVATE_REPO_LABEL.match(cleaned, match_end) is not None


def _is_command_invocation(cleaned: str, m: "re.Match[str]") -> bool:
    """True if the token is a `./`-led command at the START of an inline
    backtick span, WITH AN ARGUMENT AFTER IT — `` `./nosuch/same.sh run` ``.
    That is a command run in whatever directory the reader is in, not a
    pointer into this repo, which is exactly why the same text inside a fenced
    block is already exempt (320/170: the fenced and inline spellings differed
    only in wrapper). The `./` lead, the span-start position and a trailing
    argument are all required, so a path merely quoted mid-span, a bare-prose
    `./x` mention, or a span holding ONLY the `./` path is still checked.

    The argument rule is 160/490's PX2: nothing about a lone `./path` tells a
    command from a citation, and the skip had hidden a stale citation whenever
    a span held only the path, while an argument after the token is a
    mechanical sign of a command. A bare command that is deliberately not in
    the repo takes the allow-marker, which records why."""
    if not m.group(0).startswith("./"):
        return False
    start = m.start()
    if start == 0 or cleaned[start - 1] != "`":
        return False
    # An odd number of backticks before the span start means it OPENS a span.
    if cleaned[:start].count("`") % 2 != 1:
        return False
    close = cleaned.find("`", m.end())
    return close != -1 and bool(cleaned[m.end():close].strip())


def iter_candidates(line: str, first_window: bool = True,
                    final_window: bool = True,
                    budget: "_ExpansionBudget | None" = None):
    """The candidate tokens of `iter_candidate_sources`, without the text each
    was written as. See it for the arguments."""
    for token, _written in iter_candidate_sources(line, first_window,
                                                  final_window, budget):
        yield token


def iter_candidate_sources(line: str, first_window: bool = True,
                           final_window: bool = True,
                           budget: "_ExpansionBudget | None" = None):
    """Yield `(candidate, written)` for each path token (trimmed, filtered) of
    one already-de-fenced line — bare prose AND backtick-wrapped spans alike
    (backticks are not stripped; see header on why that's deliberate here).
    `written` is the token as the author wrote it when a brace group expanded
    it, else None, so a finding for `docs/x3.md` can name the `docs/x{3}`-style
    text a reader would search for (160/490, PX5).

    `budget` is the file's expansion allowance (PX1): a brace token that would
    overspend it is skipped whole and counted on the budget.

    `first_window`/`final_window` are False only for the windows of an
    overlong line (110/120). Windows overlap by `LINE_WINDOW_OVERLAP`, so a
    token cut by a window edge is whole in a neighbour; each window therefore
    owns only the tokens that START at or before its overlap boundary and are
    not cut by its end, and a continuation window skips a token starting at
    its column 0 (it may be the tail of one the previous window owns). A
    truncated tail is otherwise a bogus finding."""
    cleaned = _strip_non_candidates(line)
    cut = len(cleaned) - LINE_WINDOW_OVERLAP
    for m in _PATH_TOKEN.finditer(cleaned):
        if not first_window and m.start() == 0:
            continue
        if not final_window and (m.start() > cut or m.end() == len(cleaned)):
            continue
        if _is_elided(m.group(0), cleaned, m.end()):
            continue
        if _is_labelled_private(cleaned, m.end()):
            continue
        if _is_command_invocation(cleaned, m):
            continue
        if m.group(0).startswith("{") and m.start() and cleaned[m.start() - 1] == "$":
            continue
        alternatives = _expand_braces(m.group(0))
        if alternatives is None:
            continue
        braced = "{" in m.group(0)
        if braced and budget is not None and not budget.take(len(alternatives)):
            continue
        for alt in alternatives:
            token = _trim_trailing_period(alt)
            if not token or "/" not in token:
                continue
            if _is_placeholder(token):
                continue
            if not _is_known_candidate(token):
                continue
            yield token, (m.group(0) if braced else None)


def _outermost_named_ancestor(p: Path, name: str) -> Path | None:
    """The ancestor directory literally named `name` CLOSEST TO THE ROOT
    (not the nearest to p) — None if p isn't under one. Deliberately
    outermost, not nearest: atelier's own `docs/build/templates/docs/` is a
    literal nested `docs/`-named directory (repo-craft scaffolding that
    mimics a CHILD repo's docs/ folder for templating purposes), so a file
    under it has TWO ancestors named `docs`. The templated file's bare-prose
    mentions (e.g. `docs/build/templates/docs/ROADMAP.md` naming
    `method/REVIEW.md`) mean the REAL atelier doctrine at
    `docs/method/REVIEW.md`, not a same-shaped file nested inside the
    template — found live on this repo's own baseline run, not a
    theoretical edge case."""
    found = None
    for parent in p.parents:
        if parent.name == name:
            found = parent
    return found


def _is_extensionless(token: str) -> bool:
    """True if the token's LAST segment carries no `.` at all — the shape
    the directory-index retry applies to. `tools/README` qualifies;
    `tools/README.md` does not (it already names its extension), and neither
    does `docs/x.md/y` — only the last segment is inspected, which is where
    an extension would sit."""
    return "." not in token.rsplit("/", 1)[-1]


def _exists_under(anchor: Path, token: str) -> bool:
    """Existence of `token` under one anchor, with the directory-index
    retry: an EXTENSIONLESS token is also tried with `.md`/`.markdown`
    appended, so a bare `tools/README` finds `tools/README.md` (GitHub's
    directory-index convention — see module docstring, STATED RESIDUAL, for
    the masking cost this buys). Monotone: the retry can only ever drop a
    finding, never invent one."""
    if (anchor / token).exists():
        return True
    if _is_extensionless(token):
        return any((anchor / (token + s)).exists() for s in _INDEX_SUFFIXES)
    return False


def _docs_anchor(root: Path, md_file: Path) -> Path:
    """The docs anchor's two forms, whichever applies — they are mutually
    exclusive by construction. A file UNDER a `docs/` ancestor gets that
    ancestor (outermost); a file with no such ancestor — a ROOT file — gets
    `<root>/docs`. See `_resolves`."""
    docs_dir = _outermost_named_ancestor(md_file, "docs")
    return docs_dir if docs_dir is not None else root / "docs"


def _under_docs(md_file: Path) -> bool:
    return _outermost_named_ancestor(md_file, "docs") is not None


def _resolves(root: Path, md_file: Path, token: str,
              declared_roots: "tuple[str, ...] | list[str]" = (),
              docs_anchor: "Path | None" = None) -> bool:
    """A candidate resolves if it exists under ANY of THREE base anchors, or
    under any repo-DECLARED extra root — widening what counts as "resolves"
    can only DROP a finding, never invent one, so stacking anchors is safe
    (see module docstring, THE CHECK steps 5 and 6):

      1. The SCAN ROOT — `docs/decisions/` written from README.md at the
         repo root.
      2. The candidate FILE's OWN DIRECTORY — matches linkscan's own
         link-relative convention.
      3. THE DOCS ANCHOR, in whichever of its two mutually exclusive forms
         applies to this file:
           (file UNDER `docs/`) the OUTERMOST ENCLOSING `docs/` DIRECTORY,
           whichever depth the referencing file sits at — running this
           scanner over atelier's own corpus found this is the DOMINANT
           bare-prose convention: a file two or three levels under docs/
           (`docs/build/REPO-STANDARD.md`, `docs/decisions/README.md`)
           still writes `method/RECORD.md` meaning `docs/method/RECORD.md`,
           not a path relative to its OWN directory. Anchor #2 alone does
           not catch this — only the outermost `docs/` ancestor, regardless
           of nesting depth, does (see `_outermost_named_ancestor` on why
           OUTERMOST, not nearest).
           (file NOT under `docs/`) `<root>/docs` — DOCS-RELATIVE SHORTHAND,
           the same convention, written from a file that has no `docs/`
           ancestor for the first form to find: a root `README.md` or
           `CHANGELOG.md` writes `method/REVIEW.md` meaning
           `docs/method/REVIEW.md`. The first form's absence, not a
           different rule — which is why the two forms are mutually
           exclusive and a single call never tries both.
      4. Any root in `declared_roots` (320/010, Class A) — a repo's own
         `.atelier-floor.json` declaration, e.g. a `src/<pkg>/` layout so
         `sub/module.py` resolves as `src/<pkg>/sub/module.py`. Empty for a
         repo that declares nothing, which is why this anchor never changes
         behaviour anywhere it is not opted into. See module docstring,
         DECLARED RESOLUTION ROOTS, and `load_declared_roots`.

    ONLY THREE OF THE FOUR NUMBERED ITEMS ABOVE ARE EVER "BASE" ANCHORS FOR
    A GIVEN CALL — item 3's two forms are mutually exclusive by construction,
    so a single resolution never tries both. An earlier version of this
    docstring (and of the module docstring's THE CHECK step 5) called the
    base anchors FOUR outright; the runtime failure message (`scan_text`)
    has only ever named three, plus however many declared roots exist. The
    message was right; the docstring was wrong, and 320/010 is what
    corrected it rather than the message being rounded up to match a
    miscount.

    The masking cost of all this widening is named in the module docstring's
    STATED RESIDUAL: existence-somewhere is not correctness.
    """
    if _exists_under(root, token):
        return True
    if _exists_under(md_file.parent, token):
        return True
    # `docs_anchor` is a pure function of (root, md_file): a caller scanning
    # many tokens from one file passes it in rather than re-deriving it (an
    # ancestor walk) per token (110/120).
    if _exists_under(docs_anchor if docs_anchor is not None
                     else _docs_anchor(root, md_file), token):
        return True
    if any(_exists_under(root / extra, token) for extra in declared_roots):
        return True
    return ".." in token and _lands_on_a_sibling(root, md_file, token,
                                                 declared_roots, docs_anchor)


def _lands_on_a_sibling(root: Path, md_file: Path, token: str,
                        declared_roots: "tuple[str, ...] | list[str]",
                        docs_anchor: "Path | None") -> bool:
    """THE LAST ANCHOR (`320/180`, `320/660`): a token that leaves the repo
    and did not resolve from where this checkout sits, read the way the main
    checkout would read it, and under each repo-holding folder when the layout
    setting names one. Same anchors, same `.md` retry; only ever drops a
    finding, and it runs only for a `..` token that failed everywhere else."""
    anchors = [root, md_file.parent,
               docs_anchor if docs_anchor is not None
               else _docs_anchor(root, md_file)]
    anchors.extend(root / extra for extra in declared_roots)
    for anchor in anchors:
        for landing in estate.landings(root, anchor / token):
            if _exists_under(landing.parent, landing.name):
                return True
    return False


# Bounds on the per-file memos below. Both hold only what one file's own
# lines name, but a 500 MB file can name millions of distinct tokens.
_MAX_RESOLVED_MEMO = 50_000
_MAX_SEEN_PER_LINE = 50_000


def _scan_content_lines(md_file: Path, root: Path, lines, tally: "Tally | None",
                        declared_roots: "tuple[str, ...] | list[str]"
                        ) -> list[Finding]:
    """The scan engine over `(lineno, line, first_window, final_window)`
    tuples already stripped of fenced code. Everything per-line is decided
    as the line streams past, in constant space:

      - the allow-marker (rule b: SUBTRACT SECOND) applies to findings of its
        own line only, so it is evaluated in place and counted via the tally;
      - the finding cap is taken AFTER that subtraction, so an exempted
        finding never uses a slot;
      - `_resolves` is memoised per file by token (the filesystem does not
        change during a run), so a token repeated across thousands of lines
        is stat'ed once.
    """
    rel = _rel(md_file, root)
    if tally is not None:
        tally.files_opened += 1
    # The docs anchor's two forms are mutually exclusive (see _resolves) —
    # name the one actually tried, so a reader of the finding can check it
    # by hand.
    docs_anchor_note = ("its outermost enclosing docs/ directory"
                       if _under_docs(md_file)
                       else "the repo's docs/ (docs-relative shorthand)")
    detail_suffix = (f", and under declared root(s) {', '.join(declared_roots)}"
                     if declared_roots else "")
    docs_anchor = _docs_anchor(root, md_file)
    findings: list[Finding] = []
    seen_on_line: set[str] = set()
    current_line = 0
    resolved: dict[str, bool] = {}
    budget = _ExpansionBudget()
    for lineno, raw_line, first, final in lines:
        if lineno != current_line:
            seen_on_line.clear()
            current_line = lineno
        elif len(seen_on_line) >= _MAX_SEEN_PER_LINE:
            seen_on_line.clear()      # overlong line: dedupe is best-effort
        scope = parse_allow(raw_line)
        if scope is not None and tally is not None:
            allowmarker.record_marker_deferment(
                tally.marker_deferments, ALLOW_SCOPE_RX, raw_line, rel, lineno)
        if _is_stub_marked(raw_line):
            continue
        for token, written in iter_candidate_sources(raw_line, first, final,
                                                     budget):
            if token in seen_on_line:
                continue
            seen_on_line.add(token)
            if tally is not None:
                tally.refs_checked += 1
            ok = resolved.get(token)
            if ok is None:
                ok = _resolves(root, md_file, token, declared_roots, docs_anchor)
                if len(resolved) < _MAX_RESOLVED_MEMO:
                    resolved[token] = ok
            if ok:
                continue
            if allowmarker.covers(scope, "missing-path", FINDING_KINDS):
                if tally is not None:
                    tally.note_marker("missing-path")
                continue
            if tally is not None and not tally.take_finding_slot():
                continue
            from_text = (f"; expanded from the written `{written}`"
                         if written is not None else "")
            findings.append(Finding(
                rel, lineno, "missing-path", token,
                f"{token} does not exist (checked repo-root-relative, "
                f"relative to {rel}'s own directory, relative to "
                f"{docs_anchor_note}{detail_suffix}){from_text}"))
    if tally is not None:
        tally.brace_tokens_over_cap += budget.skipped
    return findings


def scan_text(md_file: Path, root: Path, text: str,
              tally: "Tally | None" = None,
              declared_roots: "tuple[str, ...] | list[str]" = (),
              skip_floor: "bool | None" = None) -> list[Finding]:
    """Scan an in-memory string as if it were `md_file`'s content (direct
    tests, small callers). Real files use `scan_file`. `skip_floor=None`
    derives the floor-region skip from `root` (`floor_region_skipped`)."""
    if skip_floor is None:
        skip_floor = floor_region_skipped(root)
    return _scan_content_lines(
        md_file, root,
        ((n, line, True, True) for n, line in _content_lines(text, skip_floor)),
        tally, declared_roots)


def scan_file(md_file: Path, root: Path, tally: "Tally | None" = None,
              declared_roots: "tuple[str, ...] | list[str]" = (),
              skip_floor: "bool | None" = None) -> list[Finding]:
    """Scan `md_file` from disk, streaming — peak memory is bounded by a
    constant however large the file or its longest line (110/120).
    `skip_floor=None` derives the floor-region skip from `root`."""
    if skip_floor is None:
        skip_floor = floor_region_skipped(root)
    return _scan_content_lines(
        md_file, root, _iter_file_content_lines(md_file, skip_floor),
        tally, declared_roots)


IgnoreFileError = allowmarker.IgnoreFileError


IGNORE_FILE = ".pathscanignore"


def load_ignore_globs(root: Path) -> list[str]:
    """Globs from `.pathscanignore`, each of which MUST carry a stated reason.
    Single-sourced (115/080 part 2) in `tools/allowmarker.py`; this
    scanner supplies only its own ignore-file name."""
    return allowmarker.load_ignore_globs(root, IGNORE_FILE)


def _ignored(rel: str, globs: list[str]) -> bool:
    return allowmarker.ignored(rel, globs)


# The shared per-repo config file `tools/floor.py` owns — read here only for
# the ONE key that is this scanner's own (`roots.pathscan`). floor.py does
# not know this key exists; an unrecognised top-level key in the file passes
# through it unexamined, which is what lets this scanner stay independent of
# `floor.py` (module docstring's closing paragraph) while still reading a file another
# tool also reads.
FLOOR_CONFIG_NAME = ".atelier-floor.json"


class FloorConfigError(ValueError):
    """A `roots.pathscan` declaration in `.atelier-floor.json` is unusable —
    missing its `why`, naming a path outside the repo, or naming a directory
    that is not there. Same fail-loud contract as `IgnoreFileError`: a
    declared root nobody can state the point of, or one that resolves
    nothing, must not read as a root that works."""


def load_declared_roots(root: Path) -> list[str]:
    """Extra resolution roots this repo declares for pathscan — see module
    docstring, DECLARED RESOLUTION ROOTS (320/010, Class A).

    Absent file, or no `roots.pathscan` key, means NO declared roots: a repo
    that declares nothing keeps today's three base anchors exactly, so this
    is fully backward compatible. A declaration that IS there is held to the
    same contract `floor.py`'s `scope`/`local` blocks already carry: `paths`
    and a mandatory human `why`, every path repo-relative and not escaping
    the repo (no leading `/`, no `..`), and every path an existing directory
    — a bad declaration is a CONFIG ERROR, never a silently-ignored no-op."""
    f = root / FLOOR_CONFIG_NAME
    if not f.exists():
        return []
    try:
        raw = json.loads(f.read_text(encoding="utf-8", errors="replace"))
    except (OSError, ValueError) as e:
        raise FloorConfigError(f"{FLOOR_CONFIG_NAME} is unreadable: {e}") from e
    if not isinstance(raw, dict):
        # 160/350 SP5: `floor.py` refuses a non-object document too; read here
        # as "no roots" it made a broken file look like a repo declaring none.
        raise FloorConfigError(f"{FLOOR_CONFIG_NAME} must be a JSON object")
    roots_block = raw.get("roots")
    if roots_block is None:
        return []
    if not isinstance(roots_block, dict):
        raise FloorConfigError(
            f"{FLOOR_CONFIG_NAME}: `roots` must be an object of "
            '{"pathscan": {"paths": [...], "why": "..."}}')
    decl = roots_block.get("pathscan")
    if decl is None:
        return []
    if not isinstance(decl, dict):
        raise FloorConfigError(
            f"{FLOOR_CONFIG_NAME}: `roots.pathscan` must be an object with "
            "`paths` and `why`")
    why = str(decl.get("why", "") or "").strip()
    if not why:
        raise FloorConfigError(
            f"{FLOOR_CONFIG_NAME}: `roots.pathscan` needs a `why` — a "
            "declared root nobody can state the point of is one nobody will "
            "re-check when the layout changes")
    raw_paths = decl.get("paths")
    if isinstance(raw_paths, str):
        raw_paths = [raw_paths]
    # 160/350 SP5: a number or a bool raised a bare TypeError (exit 1, not the
    # config-error contract) and an object was read as its keys.
    if raw_paths is not None and not isinstance(raw_paths, list):
        raise FloorConfigError(
            f"{FLOOR_CONFIG_NAME}: `roots.pathscan.paths` must be a list of "
            f"repo-relative directory paths, got {type(raw_paths).__name__}")
    if not raw_paths:
        raise FloorConfigError(
            f"{FLOOR_CONFIG_NAME}: `roots.pathscan.paths` is empty — a "
            "declaration with no roots in it resolves nothing, and reads as "
            "though it did")
    unknown = sorted(set(decl) - {"paths", "why"})
    if unknown:
        raise FloorConfigError(
            f"{FLOOR_CONFIG_NAME}: `roots.pathscan` has unknown "
            f"{', '.join(repr(k) for k in unknown)} (known: 'paths', 'why')")
    paths: list[str] = []
    for p in raw_paths:
        if not isinstance(p, str):
            raise FloorConfigError(
                f"{FLOOR_CONFIG_NAME}: `roots.pathscan.paths` entries must be "
                f"strings, got {p!r}")
        pure = PurePosixPath(p)
        if not pure.parts or pure.parts == (".",):
            # `""` and `"."` name the repo root, which is already a base
            # anchor: a declaration that adds nothing reads as one that does.
            raise FloorConfigError(
                f"{FLOOR_CONFIG_NAME}: `roots.pathscan.paths` entry {p!r} is "
                "the repo root, which is already an anchor")
        if pure.is_absolute() or ".." in pure.parts:
            raise FloorConfigError(
                f"{FLOOR_CONFIG_NAME}: `roots.pathscan.paths` must be paths "
                f"INSIDE the repo, got {p!r}. A declared root naming another "
                "tree does not add a resolution anchor, it points this "
                "scanner somewhere else entirely.")
        if not (root / p).is_dir():
            raise FloorConfigError(
                f"{FLOOR_CONFIG_NAME}: `roots.pathscan.paths` declares "
                f"{p!r}, which does not exist as a directory in this repo — "
                "a declared root that isn't there must not read as a root "
                "that resolves anything.")
        # 160/350 SP6: the check above is lexical, so a repo-relative symlink
        # to an outside directory passed it. Resolved, it must stay inside.
        try:
            (root / p).resolve().relative_to(root.resolve())
        except ValueError:
            raise FloorConfigError(
                f"{FLOOR_CONFIG_NAME}: `roots.pathscan.paths` declares {p!r}, "
                "which resolves outside the repo (a symlink) — a declared root "
                "must be a directory INSIDE the repo.") from None
        paths.append(p)
    return paths


# Records name the tree as it stood when they were written and can never come
# clean without markers that would falsify the record — the registry's own
# rationale for scoping atelier's records OUT, which children's default scope
# then contradicted by pulling theirs IN (FR2, the principal's ruling
# 2026-08-23: records-excluding by default, estate-wide). Excluded only when a
# DIRECTORY is expanded; a records file named explicitly as a path argument is
# always scanned — the same contract other scanners' RECORDS_GLOBS use.
# The board's pre-split archive section (`010/220`) holds the same frozen text
# `ROADMAP-DONE.md` did, cut into item files by `tools/archivecut.py`. The
# one-file session index was retired into `docs/sessions/` on 2026-11-20
# (`010/270`); its name left this list on 2026-12-06 (`010/290`), once no repo
# that runs these tools kept one.
RECORDS_GLOBS = ["docs/sessions", "docs/ROADMAP-DONE.md",
                 "docs/roadmap/990-done-before-the-split",
                 "docs/reviews", "docs/method/census", "CHANGELOG.md"]


# A board item's state is its first line (`board.item_state`), so a closed item
# -- a `[x]` -- is a record the same as `ROADMAP-DONE.md` was: written when the
# work closed, never meant to stay true as the tree moves (the principal,
# 2026-11-20, 320/880). Read through board.py's own parser rather than a second
# regex, so a state line means the same thing here as in the index. Only an
# item file one level under a section counts (`docs/roadmap/<section>/<item>.md`);
# a section `README.md` is narrative, not an item, and the board preamble is not
# one either. Anything unreadable, empty or not a `[x]` -- open, claimed,
# review-queued, malformed -- is LIVE: the failure direction is more findings,
# never fewer. A state line is a line, so only the head of the file is read.
_STATE_HEAD_BYTES = 8192


def _closed_board_item(p: Path, rel: str) -> bool:
    parts = PurePosixPath(rel.replace("\\", "/")).parts
    base = PurePosixPath(board.BOARD_DIR).parts
    if (len(parts) != len(base) + 2 or parts[:len(base)] != base
            or not parts[-1].endswith(".md") or parts[-1] == "README.md"):
        return False
    try:
        with open(p, "r", encoding="utf-8", errors="replace") as fh:
            head = fh.read(_STATE_HEAD_BYTES)
    except OSError:
        return False
    st = board.item_state(head)
    return st is not None and st.marker == "[x]"


def _rel(p: Path, root: Path) -> str:
    try:
        return str(p.resolve().relative_to(root.resolve()))
    except ValueError:
        return str(p)


def _walk_files(base: Path):
    """Every regular file under `base`, streamed one at a time. Single-sourced
    (115/080 part 1) in `tools/filewalk.py` — see that module's docstring
    for the mechanism and the 020/160 (E9) linked-worktree skip (measured in
    `faves` 2026-08-15: 4 pathscan findings where 2 were real, from a nested
    checkout double-counting). `SKIP_DIR_NAMES` is this scanner's own
    per-guard parameter, passed in rather than shared."""
    return filewalk.walk_files(base, SKIP_DIR_NAMES)


def iter_markdown(paths: list[Path], root: Path, globs: list[str],
                  tally: "Tally | None" = None,
                  include_records: bool = False):
    for base in paths:
        expanded = base.is_dir()
        candidates = [base] if base.is_file() else _walk_files(base)
        for p in candidates:
            if p.suffix.lower() not in MARKDOWN_SUFFIXES:
                continue
            rel = _rel(p, root)
            if _ignored(rel, globs):
                if tally is not None:
                    tally.files_by_glob += 1
                continue
            if expanded and not include_records and (
                    _ignored(rel, RECORDS_GLOBS)
                    or _closed_board_item(p, rel)):
                if tally is not None:
                    tally.files_by_records += 1
                continue
            yield p


def scan_paths(paths: list[Path], root: Path,
               tally: "Tally | None" = None,
               include_records: bool = False) -> list[Finding]:
    globs = load_ignore_globs(root)
    declared_roots = load_declared_roots(root)
    findings: list[Finding] = []
    for md in iter_markdown(paths, root, globs, tally,
                            include_records=include_records):
        findings.extend(scan_file(md, root, tally, declared_roots))
    return findings


def render_human(findings: list[Finding], tally: "Tally | None" = None) -> str:
    # 110/120 — the TRUE total lives on the tally: findings past the cap were
    # counted, never built, so `len(findings)` alone under-reports exactly on
    # the runs the cap exists for.
    over_cap = tally.findings_over_cap if tally is not None else 0
    if not findings and not over_cap:
        out = report.pass_head(
            "pathscan", "every candidate repo-path reference resolves.",
            tally.accepted_parts() if tally is not None else [])
        return out + ("\n" + tally.summary() + "\n" + tally.deferment_report()
                      + "\n" + tally.coverage()
                      if tally is not None else "")
    lines = [report.findings_head("pathscan", len(findings) + over_cap)]
    for f in sorted(findings, key=lambda x: (x.path, x.line)):
        # A brace group can carry any character but braces, whitespace and
        # `/`, so a target may hold an escape or a bidi override that would
        # reach the terminal or CI log. Strip them from the human line (PX6);
        # `--json` escapes them already.
        lines.append(report.with_id(
            report.strip_controls(
                f"  {f.path}:{f.line}  [{f.kind}] {f.target} → {f.detail}"),
            "pathscan", f.kind))
    if over_cap:
        lines.append(report.over_cap_line(over_cap, MAX_MATERIALIZED_FINDINGS))
    if tally is not None:
        lines.append("")
        lines.append(tally.summary())
        lines.append(tally.deferment_report())
        lines.append(tally.coverage())
    lines.append("\n  A real stale path: fix the reference (or restore/rename the target).")
    lines.append("  A false positive or deliberate stub: append "
                 f"'<!-- {ALLOW_MARKER}: <reason> -->' to the line, or add a "
                 "path glob to .pathscanignore.")
    lines.append("  Heuristic detection, reviewed once — see this tool's module "
                 "docstring for its named false-positive/false-negative modes, "
                 "and for which surface is worth gating (records never come "
                 "clean).")
    return "\n".join(lines)


def _main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="pathscan",
        description="Check that named repo-path references (bare prose or "
                    "backtick-wrapped, not already a Markdown link) resolve. "
                    "A {a,b} group is expanded and each alternative checked "
                    "(a token past 64 alternatives, or past 1024 in one "
                    "file, is skipped and counted); a `./x run` span with an "
                    "argument is a command and skipped, a span holding only "
                    "a ./ path is a citation and checked.")
    ap.add_argument("paths", nargs="*",
                    help="files/dirs to scan (default: <root>/docs if present, "
                         "else the whole root). The default is NOT the gateable "
                         "scope: root-level *.md are scannable and clean, and "
                         "the surface worth gating is the doctrine surface plus "
                         "root Markdown — 'docs/method docs/build docs/decisions "
                         "README.md CLAUDE.md SECURITY.md'. Records "
                         "(docs/reviews, docs/sessions, CHANGELOG.md) are "
                         "point-in-time and never come clean; scan them "
                         "advisory. See the module docstring, STATED RESIDUAL.")
    ap.add_argument("--root", default=".",
                    help="repo root for path resolution and .pathscanignore")
    ap.add_argument("--warn", action="store_true",
                    help="report findings but always exit 0 (advisory / "
                         "warn-first rollout — its cold review recommended "
                         "staying advisory, and the flip to blocking is a "
                         "decision, not a default)")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--include-records", action="store_true",
                    help="also scan the records (docs/reviews, docs/sessions, "
                         "docs/ROADMAP-DONE.md or its "
                         "archive section docs/roadmap/990-done-before-the-"
                         "split, CHANGELOG.md, and any closed `[x]` board item "
                         "under docs/roadmap/<section>/), excluded by default "
                         "since 2026-08-23 "
                         "(FR2): they name the tree as it stood when written "
                         "and never come clean. A records file named "
                         "explicitly as a path argument is always scanned.")
    ap.add_argument("--selftest", action="store_true",
                    help="run built-in checks and exit")
    args = ap.parse_args(argv)

    if args.selftest:
        return report.quiet_selftest("pathscan", _selftest)

    root = Path(args.root).resolve()
    rc = report.refuse_missing_root("pathscan", root, args.root)
    if rc is not None:
        return rc

    if args.paths:
        # A RELATIVE target resolves against --root, never the caller's cwd:
        # mixing the two reads one repo's file under another repo's rules,
        # and neither half of the output says so (roadmap 010/110).
        targets = report.resolve_targets(root, args.paths)
    else:
        docs = root / "docs"
        targets = [docs] if docs.is_dir() else [root]

    rc = report.refuse_escaping_targets("pathscan", root, args.paths)
    if rc is not None:
        return rc
    rc = report.refuse_missing_paths("pathscan", targets)
    if rc is not None:
        return rc
    tally = Tally()
    try:
        findings = scan_paths(targets, root, tally,
                              include_records=args.include_records)
    except OSError as e:
        return report.cannot_read("pathscan", e)

    tally.deferments = allowmarker.read_ignore_deferments(root, IGNORE_FILE)
    total = len(findings) + tally.findings_over_cap
    if args.json:
        payload = {
            "clean": not total,
            # 020/040: beside `clean`, which keeps its meaning. Under --warn a
            # live finding is `blocked` here though the exit stays 0.
            **report.verdict_fields(total, tally.accepted_parts()),
            "warn": args.warn,
            "findings": report.finding_dicts("pathscan", findings,
                                             lambda f: f.kind),
            "findings_over_cap": tally.findings_over_cap,
            "brace_tokens_over_cap": tally.brace_tokens_over_cap,
            "suppressed": {
                "by_allow_marker": tally.marker_total,
                "by_allow_marker_rule": tally.by_marker,
                "files_by_ignore_glob": tally.files_by_glob,
            },
            "deferments": allowmarker.deferments_dict(
                tally.deferments + tally.marker_deferments),
            "coverage": report.coverage_dict(
                tally.files_opened, tally.refs_checked,
                unit_key="path_references_checked"),
        }
        print(json.dumps(payload, indent=2))
    else:
        print(render_human(findings, tally))
        if total and args.warn:
            print(report.WARN_NOTICE)

    return report.exit_code(total, warn=args.warn)


def _selftest() -> int:
    """Minimal smoke test so `pathscan --selftest` proves the engine on any
    box, even where the unittest file isn't shipped."""
    import shutil
    import tempfile

    tmp = Path(tempfile.mkdtemp(prefix="pathscan-self-"))
    (tmp / "docs").mkdir()
    (tmp / "tools").mkdir()
    (tmp / "tools" / "real.py").write_text("# real\n")
    (tmp / "docs" / "sub" / "other").mkdir(parents=True)
    (tmp / "docs" / "sub" / "other" / "thing.md").write_text("# thing\n")
    (tmp / "docs" / "sub" / "note2.md").write_text(
        "See `other/thing.md` here — resolves relative to THIS file's own "
        "directory (docs/sub/), not the repo root; proves anchor #2 (THE "
        "CHECK step 5).\n"
    )
    (tmp / "docs" / "deep" / "sub2").mkdir(parents=True)
    (tmp / "docs" / "method").mkdir()
    (tmp / "docs" / "method" / "far.md").write_text("# far\n")
    (tmp / "docs" / "deep" / "sub2" / "note3.md").write_text(
        "See `method/far.md` here — NOT relative to THIS file's own "
        "directory (docs/deep/sub2/, which has no method/ child), but to "
        "the nearest ENCLOSING docs/ two levels up; proves anchor #3 (THE "
        "CHECK step 5), the dominant real-corpus shape.\n"
    )
    (tmp / "docs" / "note.md").write_text(
        "# Note\n\n"
        "See `tools/real.py` for the implementation.\n"                    # resolves (backtick)
        "See tools/real.py in bare prose too.\n"                           # resolves (bare)
        "But `tools/ghost.py` does not exist.\n"                          # BREAK 1
        "Nor does docs/ghost/plan.md in bare prose.\n"                    # BREAK 2
        "A markdown link [here](tools/also-ghost.py) is linkscan's job.\n"  # skipped (link dest)
        "See <repo>/tools/real.py for the pattern (placeholder).\n"       # skipped (angle-bracket)
        "Try `src/**/*.go` as a glob example.\n"                          # skipped (glob)
        "Copy from `path/to/thing.md` as a placeholder.\n"                # skipped (path/to)
        "A fraction like 3/4 of the work is not a path.\n"                # skipped (no top-dir/ext)
        "See https://example.com/tools/real.py — a URL, skipped.\n"       # skipped (scheme)
        "`docs/future/plan.md` is a stub (none yet).\n"                    # skipped (stub cue)
        "`docs/other-future.md` TODO: not built yet.\n"                    # skipped (stub cue)
        "```\n`tools/fenced-ghost.py` inside a fenced example\n```\n"      # skipped (fenced)
        "`tools/allowed-ghost.py` is fine  <!-- pathscan:allow: fixture -->\n"  # skipped (allow marker)
        "A trailing mention of `tools/real.py`.\n"                         # resolves, trailing period trimmed
        "Both `tools/{ghost,real}.py` are named.\n"                       # BREAK 3: only the missing alternative
        "Run `./nosuch/same.sh go` from the child.\n"                     # skipped (a command: an argument follows)
        "Or cite `./nosuch/cited.sh` as a path.\n"                        # BREAK 4: a span holding only the path
    )
    findings = scan_paths([tmp / "docs"], tmp)
    targets = sorted(f.target for f in findings)
    expected = sorted(["tools/ghost.py", "docs/ghost/plan.md", "tools/ghost.py",
                       "./nosuch/cited.sh"])
    ok = targets == expected
    if not ok:
        print(f"FAIL: got {targets}, expected {expected}")

    # Anchor #4 (docs-relative shorthand from a file with no docs/ ancestor)
    # and the extensionless directory-index retry — both proved from a ROOT
    # file, the shape the docs-only default scope cannot reach.
    (tmp / "tools" / "README.md").write_text("# tools\n")
    (tmp / "README.md").write_text(
        "See `method/far.md` — docs-relative shorthand from a root file, "
        "resolved via <root>/docs/; proves anchor #4.\n"
        "See `tools/README` — extensionless, retried as tools/README.md.\n"
        "But `method/ghost.md` resolves under no anchor at all.\n"      # BREAK
    )
    root_findings = scan_paths([tmp / "README.md"], tmp)
    root_targets = sorted(f.target for f in root_findings)
    if root_targets != ["method/ghost.md"]:
        print(f"FAIL: root-file scan got {root_targets}, "
              "expected ['method/ghost.md']")
        ok = False

    # main() plumbing: --warn always exits 0 even with findings; without it,
    # findings exit 1 and a clean scan exits 0.
    if main(["--warn", "--root", str(tmp), str(tmp / "docs")]) != 0:
        print("FAIL: --warn should always exit 0")
        ok = False
    if main(["--root", str(tmp), str(tmp / "docs")]) != 1:
        print("FAIL: findings without --warn should exit 1")
        ok = False
    clean = tmp / "clean"
    clean.mkdir()
    (clean / "ok.md").write_text("See `tools/real.py`, which exists.\n")
    if main(["--root", str(tmp), str(clean)]) != 0:
        print("FAIL: a clean scan should exit 0")
        ok = False

    print("selftest OK" if ok else "selftest FAILED")
    shutil.rmtree(tmp, ignore_errors=True)
    return 0 if ok else 1



def main(argv: list[str] | None = None) -> int:
    """Exit 2 on an ignore file that grants an exemption with no reason, or
    on a `.atelier-floor.json` `roots.pathscan` declaration that is unusable.

    A broken scan is not a pass (the house exit-code contract), and an
    unexplained or broken exemption/declaration makes the scan's own scope
    untrustworthy."""
    return report.guarded_main("pathscan", _main, argv,
                               (IgnoreFileError, FloorConfigError))

if __name__ == "__main__":
    sys.exit(main())
