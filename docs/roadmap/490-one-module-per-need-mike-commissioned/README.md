# One module per need: code is never repeated (Mike commissioned, 2026-12-05)

His words, recorded verbatim:

> Its important to me that code does not get repeated. For example lots of
> tools have a need to start a claude session in another repo so the work get
> associated to that repo and not the one that launched it. We must not
> reinvent code like that each time, that particualr need must have one module
> of code that all the other tool re-use. Then that module can be re-used,
> strengthened, and we get a maximum return from it.
> Put work on the board to make sure this is the case with all the atelier
> tools/skills/whatever. Code must be efficient, effective, and sustainable

He said it after asking whether the fleet commands share one finder and one
pin reader (they do: `/atelier:review plan` step 1 and `tools/pins.py`). Then
the same session found one copy of finder logic it had just written itself
(folded back, `210/820`).

**Measured at filing, 2026-12-05, by grep (a floor, not the census `010`
owes):**

- **Starting a Claude session:** `ccfleet` (headless sessions in a worktree
  named for the repo, so usage bills that repo), `cclimitwatch` (a probe and a
  relay, each its own `claude -p` call) and `tools/modelguard.py` each build
  their own call. The estate's private repos hold more copies, some retired,
  some live (listed user-local, never here).
- **Reading session transcripts:** eight instruments read
  `~/.claude/projects` on their own: `ccfleet`, `cclimitwatch`, `cclive`,
  `ccarchive`, `ccclose`, `ccopen`, `ccrepo`, `cctranscript`.
- **No shared library exists:** neither `instruments/` nor `tools/` has one.
  The instruments are split across Python and Node, so a shared module has
  to choose a language or serve both. That is a design call for `010`.

Related, not the same: `450` homes the collaboration's tools in atelier (one
home per *tool*); this section asks for one module per *need* inside them.
Under `450`'s rule, every move of code from another repo into atelier is told
to Mike first, item by item.
