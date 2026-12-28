"""One module per need, held (board `490/040`).

The principal, 2026-12-05: "We must not reinvent code like that each time, that
particualr need must have one module of code that all the other tool re-use."
The rule is in `docs/build/REPO-STANDARD.md` § *Repo-craft conventions*. This is
the check for the needs whose code has a shape a search can find. Each entry in
NEEDS names the need, the shape, the one file that meets it, and every other file
allowed to hold the shape, with the reason. So it fails when

  * a tool outside that list meets the need itself: call the module, or, if the
    copy is right (a hook must not import a shared file), add it with its reason;
  * an allowed file no longer holds the shape: take its entry out, so the list
    only ever says what is true.

WHAT IT CANNOT SEE: a copy written in another shape, and needs not listed. The
census (`docs/method/census/2026-12-13-1155-repeated-code.md`) is the wider look.
A new shared module adds its own entry here.
"""

import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CODE_DIRS = ("tools", "instruments", ".githooks")
HOOK = "a hook: it must run when any other file is broken, so it imports nothing"
PY_HALF = "the Python half of the same module, held to the same fixtures as the Node one (`fixtures/store/`)"
OWN_FENCE = ("reads its lines by its own rule, which a census found different on purpose "
             "(`115/220`); new code loads `tools/fence.py`")

NEEDS = (
    {"need": "start a Claude session",
     "shape": r"""(?:\bclaude|claude_bin["']\])\s*,\s*["'](?:-p|--print)["']""",
     "home": "instruments/claudecall.py", "allowed": {}},
    {"need": "find Claude Code's session logs",
     "shape": r"""["']projects["']""",
     "home": "instruments/ccstore.js",
     "allowed": {"instruments/ccstore.py": PY_HALF}},
    {"need": "read Claude Code's registry of running sessions",
     "shape": r"""["']sessions["']\s*(?:,\s*["']\*\.json["']|\)\s*;\s*\})""",
     "home": "instruments/ccstore.js",
     "allowed": {"tools/idhook.py": HOOK, "tools/titlehook.py": HOOK}},
    {"need": "find a session's subagent logs",
     "shape": r"""["']subagents["'](?:\)|,\s*["']\*\*)""",
     "home": "instruments/ccstore.js",
     "allowed": {"instruments/ccstore.py": PY_HALF,
                 "instruments/ccarchive": "it copies files by class and names the folder to know a sidecar there; "
                                          "it never reads a log's records"}},
    {"need": "read the first record of a log for its working directory",
     "shape": r"""includes\('"cwd"'\)""",
     "home": "instruments/ccstore.js",
     "allowed": {"instruments/cclive": "its tail read wants the LAST directory and title a live session reported, "
                                       "which the first-record read does not give"}},
    {"need": "count one message once, though a log writes it on several lines",
     "shape": r"""\.requestId\b""",
     "home": "instruments/ccstore.js", "allowed": {}},
    {"need": "name the archive's own folders (history, set aside, kept copies)",
     "shape": r"""["']_untrusted["']""",
     "home": "instruments/ccstore.js", "allowed": {}},
    {"need": "tell a file iCloud has taken off this disk",
     "shape": r"0x40000000",
     "home": "instruments/ccstore.js", "allowed": {}},
    {"need": "refuse a destination inside a git work tree",
     "shape": r"""['"]\.git['"]\)\)\) return (?:d|true)\b""",
     "home": "instruments/ccfiles.js", "allowed": {}},
    {"need": "read the words of an Office file",
     "shape": r"word/document\.xml",
     "home": "instruments/ccfiles.js", "allowed": {}},
    {"need": "open an age-encrypted file, or call the age program to make one",
     "shape": r"""chacha20-poly1305|["']age-keygen["']""",
     "home": "instruments/ccage.js", "allowed": {}},
    {"need": "read what a repo declares its credentials open",
     "shape": r"""\bKEY = ["']impact["']|\.get\(["']impact["']""",
     "home": "tools/impact.py", "allowed": {}},
    {"need": "know whether a line is inside a code fence",
     "shape": r"`\{3,\}\|~\{3,\}",
     "home": "tools/fence.py",
     "allowed": {**{f"tools/{n}.py": OWN_FENCE for n in (
                     "attribscan", "blockscan", "datescan", "indexscan", "pathscan", "spellscan", "stampscan",
                     "wrapscan")},
                 "instruments/ccfleet": "one import rule, as Claude Code reads it, in a tool that loads no `tools/` file",
                 "instruments/ccclose": "Node: a Python module cannot be loaded; a test holds it to the same cases"}},
)


def code_files(root: Path) -> list:
    """Tracked code under CODE_DIRS: no tests, pages, design notes or fixtures."""
    out = subprocess.run(["git", "-C", str(root), "ls-files", "-z", *CODE_DIRS], capture_output=True, check=True)
    files = []
    for rel in out.stdout.decode("utf-8").split("\0"):
        name = rel.rsplit("/", 1)[-1]
        if not rel or name.startswith("test_") or ".test." in name or "/fixtures/" in rel \
                or re.search(r"\.(?:md|1|json|example|txt)$", name):
            continue
        files.append(rel)
    return files


def holders(shape: str, texts: dict) -> set:
    """The files with the shape on a line that is not a whole-line comment."""
    rx = re.compile(shape)
    return {rel for rel, text in texts.items()
            if any(rx.search(line) and not re.match(r"\s*(?:#|//|\*|/\*)", line) for line in text.splitlines())}


def judge(need: dict, texts: dict) -> list:
    held, allowed = holders(need["shape"], texts), need["allowed"]
    out = [f"{f}: meets a need that has a home ({need['need']}). Use {need['home']}, or add this file to NEEDS in "
           f"tools/test_one_module.py with the reason its copy is right"
           for f in sorted(held - {need["home"]} - set(allowed))]
    out += [f"{f}: named in NEEDS for '{need['need']}' and no longer holds it: take the entry out"
            for f in sorted(set(allowed) - held)]
    if need["home"] not in held:
        out.append(f"{need['home']}: the home of '{need['need']}' does not hold it: the shape or the home is out of date")
    return out


class OneModulePerNeed(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.texts = {f: (ROOT / f).read_text(encoding="utf-8", errors="replace") for f in code_files(ROOT)}

    def test_every_need_is_met_in_its_home_or_a_named_exception(self):
        for need in NEEDS:
            with self.subTest(need=need["need"]):
                self.assertEqual(judge(need, self.texts), [])

    def test_every_exception_says_why(self):
        for need in NEEDS:
            for f, why in need["allowed"].items():
                self.assertGreater(len(why.split()), 5, f"{need['need']}: {f}")

    def test_a_planted_copy_is_named_for_each_need(self):
        planted = {
            "start a Claude session": 'subprocess.run([claude, "-p", prompt])',
            "find Claude Code's session logs": "const d = path.join(home, '.claude', 'projects');",
            "read Claude Code's registry of running sessions": 'glob.glob(os.path.join(cfg, "sessions", "*.json"))',
            "find a session's subagent logs": "const d = path.join(dir, session, 'subagents');",
            "read the first record of a log for its working directory": "if (!l.includes('\"cwd\"')) continue;",
            "count one message once, though a log writes it on several lines": "const k = o.message.id + o.requestId;",
            "name the archive's own folders (history, set aside, kept copies)": "if (d === '_untrusted') continue;",
            "tell a file iCloud has taken off this disk": "if (flags & 0x40000000) skip();",
            "refuse a destination inside a git work tree": "if (fs.existsSync(path.join(d, '.git'))) return true;",
            "read the words of an Office file": "const xml = unzipEntry(file, 'word/document.xml');",
            "open an age-encrypted file, or call the age program to make one":
                "const d = crypto.createDecipheriv('chacha20-poly1305', key, nonce);",
            "read what a repo declares its credentials open": 'block = doc.get("impact")',
            "know whether a line is inside a code fence": 'FENCE = re.compile(r"^(`{3,}|~{3,})")',
        }
        self.assertEqual(sorted(planted), sorted(n["need"] for n in NEEDS))
        for need in NEEDS:
            with self.subTest(need=need["need"]):
                got = judge(need, {**self.texts, "tools/newtool.py": planted[need["need"]] + "\n"})
                self.assertEqual(len(got), 1, got)
                self.assertIn("tools/newtool.py", got[0])
                self.assertIn(need["home"], got[0])

    def test_a_comment_is_not_a_copy_and_a_stale_entry_is_named(self):
        need = NEEDS[1]
        self.assertEqual(judge(need, {**self.texts, "tools/x.py": "# the folder is 'projects'\n"}), [])
        got = judge(need, {**self.texts, "instruments/ccstore.py": "pass\n"})
        self.assertEqual(len(got), 1, got)
        self.assertIn("take the entry out", got[0])


if __name__ == "__main__":
    unittest.main()
