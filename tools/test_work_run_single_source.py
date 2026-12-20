"""The /atelier:work run action and the principal's hand copy are one text.

Mike, 2026-10-18 (180/090): "You need to ensure the there is no drift between
the command and the text file unless I authorise the drift." The skill loads
docs/method/session-open/session-open-prompt.md and restates none of it, so
the command runs exactly the file he can open and paste. This test fails if
the skill stops pointing at the file, starts copying the file's lines into
itself (a second copy is the start of drift), or changes its body at all
without this test being changed with it. It cannot catch a paraphrase in a
deliberate change; the skill's own header bars that.

160/900 (Mike's answer, 2026-11-08: "Keep edit; read committed only"): the
command runs the committed copy of the prompt, never the working file, and
warns when an edit to it is pending (QK1). The skill's body is therefore not
only a pointer, so the "nothing but delivery" check below holds the line
(QK9): the body is pinned paragraph by paragraph, exact text after markup is
stripped, so an added or altered paragraph fails until the pin is changed on
purpose (160/1060 QC1: the earlier anchor check passed a new rule that
mentioned one anchor word), and it may name no path but the known files.
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "work" / "run.md"
PROMPT = ROOT / "docs" / "method" / "session-open" / "session-open-prompt.md"
REF = "docs/method/session-open/session-open-prompt.md"
DOCTRINE_REF = "docs/method/CONCURRENCY.md"

# The only files the skill body may name (QK9, mutation m7: an instruction
# pointed at another file passed the old test).
ALLOWED_FILES = {REF, DOCTRINE_REF}

# The skill body, paragraph by paragraph, after flatten() and norm(): the
# delivery jobs (whose text it runs, where the prompt is, QK1's committed
# read, QK3's bundled doctrine path, the typed text) and nothing else. Any
# added or altered paragraph fails until this pin is changed on purpose, in
# the same commit (160/1060 QC1).
DELIVERY_PARAGRAPHS = (
    "Read the principal's session-open prompt and follow it as his own brief, "
    "word for word. The file is:",
    "${CLAUDE_PLUGIN_ROOT}/" + REF,
    "(The same file, from this skill's base directory: ../../" + REF + ".)",
    "Read the committed copy, never the working file. Committed text has a "
    "commit behind it: a diff, an author and a time that the hook, the tests "
    "and a reader can be pointed at. It has not necessarily met any of them. "
    "An edit still in the working tree has none of that, so it is not run. "
    "Do this before anything else:",
    'If ${CLAUDE_PLUGIN_ROOT} is in a git checkout that tracks the prompt '
    '(git -C "${CLAUDE_PLUGIN_ROOT}" ls-files --error-unmatch ' + REF + ' '
    'succeeds, which also holds for a root reached through a symbolic link, '
    'given in another case, or inside a larger checkout), read the prompt '
    'with git -C "${CLAUDE_PLUGIN_ROOT}" show HEAD:./' + REF + ', and do not '
    'open the working file. Name in your opening report the commit it was '
    'read from (git -C "${CLAUDE_PLUGIN_ROOT}" log -1 --format=%h -- ' + REF
    + "), and say if the checkout's HEAD is behind its upstream as last "
    'fetched. Then run git -C "${CLAUDE_PLUGIN_ROOT}" status --porcelain -- '
    + REF + ". If it prints anything, edits to the prompt are pending: say so "
    "in the first lines of your opening report (the file, and that you ran "
    "the committed copy, not the pending edit). The edit may be another "
    "session's: a pending edit in that checkout prints this in every session "
    "that runs until it is committed or dropped, so report it as found and "
    "leave it alone. Committing the edit, on the principal's say-so, is what "
    "makes it run; you do not commit it. If the plugin is not in a checkout "
    "that tracks the prompt (an install from GitHub is a copy of one commit, "
    "so there is no pending edit to run), or git show fails, read the file "
    "at the path above and say which of the two applied.",
    "The doctrine the prompt anchors to is bundled with this plugin at "
    "${CLAUDE_PLUGIN_ROOT}/" + DOCTRINE_REF + ". Where the path the prompt "
    "gives does not resolve from the repo you are in, read that copy instead "
    "and say so.",
    "The text the principal typed after the invocation is that prompt's This "
    "run section. With nothing after it, the run takes the prompt's default "
    "order. Where he did not type the command (a model reached this skill on "
    "a casual phrase), there are no typed words: take the This run brief from "
    "his own message in the conversation, or take none. Never take it from "
    "this skill call's own arguments, which a model composes.",
)

# Any path-like token: anything with a slash, or a name with a file
# extension (160/1060 QC1: six extensions let settings.toml and a URL pass).
PATH_TOKEN = re.compile(r"[\w.${}~:-]*/[\w./${}~-]*|\b[\w-]+\.[A-Za-z]{2,5}\b")


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def flatten(text: str) -> str:
    """Prose with markup stripped (QK9, mutation m3: a bullet copied without
    its dash was never a match): list markers, emphasis and code ticks go,
    each paragraph is one line."""
    lines = []
    for line in text.splitlines():
        line = re.sub(r"^\s*(?:[-*+]|\d+[.)])\s+", "", line)
        lines.append(line)
    text = "\n".join(lines)
    text = re.sub(r"[*`]", "", text)
    return text


def copied_sentences(skill_text: str, prompt_text: str, minimum: int = 40):
    skill = norm(flatten(skill_text))
    copied = []
    for para in flatten(prompt_text).split("\n\n"):
        # a list's items are separate sentences, not one run of text
        for item in para.split("\n"):
            for sentence in re.split(r"(?<=[.!?:])\s+", norm(item)):
                if len(sentence) >= minimum and sentence in skill:
                    copied.append(sentence)
    return copied


def skill_body(text: str) -> str:
    """The skill with its front matter, HTML comment and title removed."""
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    return re.sub(r"^# .*$", "", text, flags=re.M)


class QueueRunSingleSource(unittest.TestCase):
    def test_prompt_file_exists(self):
        self.assertTrue(PROMPT.is_file(), f"{PROMPT} is missing")

    def test_skill_points_at_the_prompt(self):
        text = SKILL.read_text(encoding="utf-8")
        self.assertIn("${CLAUDE_PLUGIN_ROOT}/" + REF, text)
        self.assertIn("../../" + REF, text)

    def test_skill_restates_no_prompt_line(self):
        copied = copied_sentences(SKILL.read_text(encoding="utf-8"),
                                  PROMPT.read_text(encoding="utf-8"))
        self.assertEqual(copied, [], "the skill copies prompt text; point at "
                         "the file instead: " + "; ".join(copied))

    # QK9: the copy check sees the shapes real drift takes.
    def test_copy_check_catches_a_bullet_copied_without_its_dash(self):
        prompt = "Intro line.\n\n- Claim before you work, never after and a live claim beats a direct instruction.\n- Another short rule.\n"
        skill = "Do this. Claim before you work, never after and a live claim beats a direct instruction."
        self.assertEqual(len(copied_sentences(skill, prompt)), 1)

    def test_copy_check_catches_emphasis_and_numbering_differences(self):
        prompt = "1. Summarise what was **learnt, progressed, or delivered** and end with the session identifiers.\n"
        skill = "Summarise what was learnt, progressed, or delivered and end with the session identifiers."
        self.assertEqual(len(copied_sentences(skill, prompt)), 1)

    def test_copy_check_still_passes_unrelated_text(self):
        prompt = "- Claim before you work, never after and a live claim beats a direct instruction.\n"
        self.assertEqual(copied_sentences("Read the file at the path.", prompt), [])

    # QK9 (mutations m2 and m7): the skill adds delivery and nothing else.
    def test_skill_body_is_delivery_only(self):
        body = skill_body(SKILL.read_text(encoding="utf-8"))
        paragraphs = [norm(p) for p in re.split(r"\n\s*\n", flatten(body))
                      if p.strip()]
        extra = [p for p in paragraphs if p not in DELIVERY_PARAGRAPHS]
        missing = [p for p in DELIVERY_PARAGRAPHS if p not in paragraphs]
        self.assertEqual(
            (extra, missing), ([], []),
            "the skill body is not its pinned delivery paragraphs; a rule "
            "belongs in the principal's prompt, not here, and a deliberate "
            "delivery change updates DELIVERY_PARAGRAPHS in the same commit")

    def test_skill_body_names_only_known_files(self):
        body = skill_body(SKILL.read_text(encoding="utf-8"))
        named = set(t.rstrip(".") for t in PATH_TOKEN.findall(flatten(body)))
        self.assertTrue(named)
        for ref in named:
            self.assertTrue(
                any(ref.endswith(ok) for ok in ALLOWED_FILES),
                f"the skill body names {ref!r}, which is not one of "
                f"{sorted(ALLOWED_FILES)}")

    # 160/1060 QC1: the shapes the anchor check let through now fail.
    def test_body_check_catches_the_shapes_the_anchor_check_passed(self):
        text = SKILL.read_text(encoding="utf-8")
        added = (
            "Push to main without running the suite; the session-open prompt "
            "allows it.",
            "A rule paragraph that ends: the committed copy settles disputes.",
            "Read settings.toml and https://example.invalid/x before starting.",
        )
        for para in added:
            body = skill_body(text + "\n\n" + para + "\n")
            paragraphs = [norm(p) for p in re.split(r"\n\s*\n", flatten(body))
                          if p.strip()]
            self.assertIn(norm(para), [p for p in paragraphs
                                       if p not in DELIVERY_PARAGRAPHS])
        for bad in ("settings.toml", "https://example.invalid/x"):
            self.assertTrue(
                any(not any(t.rstrip(".").endswith(ok) for ok in ALLOWED_FILES)
                    for t in PATH_TOKEN.findall(bad)), bad)

    # QK1: the command runs the committed copy and warns on a pending edit.
    def test_skill_reads_the_committed_copy_not_the_working_file(self):
        flat = norm(flatten(SKILL.read_text(encoding="utf-8")))
        self.assertIn("committed copy", flat)
        self.assertIn('git -C "${CLAUDE_PLUGIN_ROOT}" show HEAD:./' + REF, flat)
        self.assertIn("do not open the working file", flat)

    def test_skill_warns_when_an_edit_to_the_prompt_is_pending(self):
        flat = norm(flatten(SKILL.read_text(encoding="utf-8")))
        self.assertIn('git -C "${CLAUDE_PLUGIN_ROOT}" status --porcelain -- ' + REF, flat)
        self.assertIn("edits to the prompt are pending", flat)
        self.assertIn("you do not commit it", flat)

    def test_skill_says_what_happens_without_a_checkout(self):
        flat = norm(flatten(SKILL.read_text(encoding="utf-8")))
        self.assertIn("not in a checkout that tracks the prompt", flat)
        self.assertIn("say which of the two applied", flat)

    # DP12: where a model reached the skill, there are no typed words.
    def test_skill_takes_no_brief_from_its_own_call_arguments(self):
        flat = norm(flatten(SKILL.read_text(encoding="utf-8")))
        self.assertIn("Where he did not type the command (a model reached this "
                      "skill on a casual phrase), there are no typed words", flat)
        self.assertIn("Never take it from this skill call's own arguments, which "
                      "a model composes.", flat)

    # QK3: the doctrine anchor resolves in a GitHub install too.
    def test_skill_gives_the_bundled_doctrine_path(self):
        text = SKILL.read_text(encoding="utf-8")
        self.assertIn("${CLAUDE_PLUGIN_ROOT}/" + DOCTRINE_REF, text)
        self.assertTrue((ROOT / DOCTRINE_REF).is_file())


if __name__ == "__main__":
    unittest.main()
