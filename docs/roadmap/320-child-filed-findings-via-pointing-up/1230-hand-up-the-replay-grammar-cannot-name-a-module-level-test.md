- [x] **Hand-up: a check declaration's replay grammar (`path::Class.test_name`) cannot name a module-level pytest function, so a child's replays that are plain functions read as unmet unless the tests are restructured.** Reported 2026-12-20 by a private child's headless work run, class only <!-- wrapscan:allow: a state line carries the whole state in one line so the index reads true -->

      A hand-up from a private child, under `PROPAGATION.md` § *Pointing up*.
      It is a finding about a tool, with evidence; nothing in it is the
      principal's to rule.

      **What happened.** The child declared its three `local` checks in the
      `115/120` slot (`.atelier-floor.json`, `local.<name>.declares`). The
      regression tests that replay one check's incidents were module-level
      functions, pytest's usual form (`def test_x(repo):`), and the
      declaration could not name them: `tools/floor.py`'s `_REPLAY_RX`
      requires `<path>::<Class>.<test>`, and `_replay_problem` collects test
      names only from the bodies of top-level `ClassDef`s. The field read
      `unmet`. The child moved three tests into two classes, unchanged
      otherwise, so the field reads `met`. That restructure is the
      workaround this hand-up makes visible.

      **Evidence.** At `6f54f296`: `floor.py` line 3973 (`_REPLAY_RX =
      re.compile(r"^(?P<path>[^:]+\.py)::(?P<cls>\w+)\.(?P<test>\w+)$")`)
      and `_replay_problem` (it builds `{class: {methods}}` from `tree.body`
      and looks the test up under the class). `floor.py --root <child>
      --declarations` read the check `decl 3/5` with the replay given as a
      `{"unmet": …}` object naming the two functions, and `decl 4/5` after
      the move.

      **Why it is worth a look.** The design note
      (`docs/decisions/2026-11-09-1334-check-declaration-standard.md`) gives
      the grammar as `path::Class.test_name`, which fits atelier's own
      `unittest`-style suites. A child whose suite is plain pytest functions
      meets the field only by restructuring its tests, or not at all, and a
      replay the grammar cannot name pushes toward marking a real replay
      unmet.

      **A possible answer (the house's to choose):** also accept
      `path::test_name` for a module-level function (`ast.FunctionDef` in
      `tree.body`), and say in the design note which forms resolve. Pytest's
      own node id is `path::test_name` for a function and
      `path::Class::test_name` for a method, so either spelling could be
      matched; the reader stays `ast`-only, with no import and no run.

      review: not warranted — a filed finding; the remedy, if built, is a
      small change to a reviewed reader and atelier decides its review.

      ✅ **Done 2026-12-27 UTC (queue run 79165f65).** The answer the item offers:
      `tools/floor.py`'s replay reader also accepts `path::test_name` for a test
      function at the top level of a module. The name must start with `test`, so
      a helper is not taken for one, and a method named without its class, or a
      function nested in another, still reads as unmet. The design note, the
      README and the tests say so. It only widens what resolves, so nothing that
      read `met` changes, and the reader still never imports or runs a test.
