"""Tests for commandwords.py's walker: which simple commands a command line is
read as running. The first layer (heredocs, scan, tokens, wrappers) is held by
tools/test_modelguard.py, whose tables it was moved out from under unchanged.
Every host, path and program name is fictional."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import commandwords as cw  # noqa: E402


def runs(text):
    """The commands that run nothing further, as 'name arg arg'."""
    return [" ".join(c.words) for c in cw.commands(text)[0] if c.name and not c.opened]


class Walker(unittest.TestCase):
    def test_what_each_wrapper_runs(self):
        for text, want in [
            ("cd x && act a; act b", ["cd x", "act a", "act b"]),
            ("A=1 sudo -u me nice -n 5 act a", ["act a"]),
            ("env -i A=1 act a", ["act a"]),
            ("timeout 60 act a", ["act a"]),
            ("bash -lc 'act a; act b'", ["act a", "act b"]),
            ("eval 'act a'", ["act a"]),
            ("trap 'act a' EXIT", ["act a"]),
            ("ssh -p 22 -o X=y host 'sudo act a'", ["act a"]),
            ('ssh "${OPTS[@]}" "$HOST" "act a"', ["act a"]),
            ("docker exec -it -u root box act a", ["act a"]),
            ("docker run --rm --pid=host -v /a:/b img nsenter -t 1 -a -- act a", ["act a"]),
            ("docker compose -f x.yml exec web act a", ["act a"]),
            ("kubectl exec -n ns pod -- act a", ["act a"]),
            ("find . -name x -exec act {} ;", ["act {}"]),
            ("ls | xargs -n 1 act a", ["ls", "act a"]),
            ("if act a; then act b; fi", ["act a", "act b", "fi"]),
            ("K='act a'; $K b", ["act a b"]),
            ("command -v act", ["command -v act"]),
            ("f() { act a; }", ["f", "act a"]),
        ]:
            with self.subTest(text):
                self.assertEqual(runs(text), want)

    def test_text_a_shell_reads_is_commands_and_other_text_is_not(self):
        body = "<<'EOF'\nact a\nEOF"
        for text in ("bash " + body, "ssh host 'bash -s' " + body, "ssh host " + body,
                     "cat %s\n" % body.replace("EOF'\n", "EOF' | sudo sh\n", 1),
                     "echo act a | sh", "sh <<< 'act a'",
                     "cat > /x/run.sh %s\nbash /x/run.sh" % body,
                     "cat > /x/run.sh %s\nssh host 'bash -s' < /x/run.sh" % body):
            with self.subTest(text):
                self.assertIn("act a", runs(text))
        for text in ("cat " + body, "git commit -F - " + body, "python3 - " + body,
                     "cat > /x/run.sh " + body, "bash other.sh " + body,
                     "git commit -m 'x; act a'", "echo hi # act a", "echo act a"):
            with self.subTest(text):
                self.assertNotIn("act a", runs(text))

    def test_a_substitution_is_read_and_stays_in_its_word(self):
        cmds, _ = cw.commands("n=$(find_it x | head -1); act $(find_it y) 7")
        by = {c.words[0]: c for c in cmds if c.words}
        setter = next(c for c in cmds if c.sets)
        self.assertEqual([c.name for c in setter.made_by(setter.sets[0][1])], ["find_it", "head"])
        self.assertEqual(len(by["act"].words), 3)
        self.assertEqual([c.words for c in by["act"].made_by(by["act"].words[1])],
                         [["find_it", "y"]])

    def test_pipelines_reach_across_lines_and_wrappers(self):
        for text in ("find_it x |\n  grep y |\n  act a", "find_it x | sudo act a",
                     "find_it x | bash -c 'act a'", "ssh h 'find_it x' | act a"):
            with self.subTest(text):
                act = [c for c in cw.commands(text)[0] if c.name == "act"][0]
                self.assertIn("find_it", [c.name for c in act.feeds])
        act = [c for c in cw.commands("find_it x; act a")[0] if c.name == "act"][0]
        self.assertEqual(act.feeds, [])

    def test_redirections_and_arrays_are_not_words(self):
        c = cw.commands("act 12 2>/dev/null >&2")[0][0]
        self.assertEqual((c.words, c.redirs), (["act", "12"], [(">", "/dev/null"), (">&", "2")]))
        self.assertEqual(runs("a=(act one); go ${a[@]}"), ["go ${a[@]}"])

    def test_text_it_cannot_read_or_nests_too_deep_is_not_silence(self):
        self.assertIn("act a", runs("echo it's\nact a\n"))
        text = "act a"
        for _ in range(9):
            text = "eval " + cw.shlex.quote(text)
        self.assertTrue(cw.commands(text)[1].unread)

    def test_an_unfinished_heredoc_hides_nothing(self):
        self.assertIn("act a", runs("echo '<<EOF'\nact a"))


if __name__ == "__main__":
    unittest.main()
