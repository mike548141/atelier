- [ ] 🔎 **Defects the enforcement census found in slice 10, in the skills, the
      man pages and the design notes.** Found 2026-12-27 UTC by `020/220` slice 10
      (`docs/method/census/2026-12-27-2212-skills-by-subject-man-pages-design-notes.md`);
      reported, not fixed in passing. Line numbers are of that day's tree. None
      settles a choice of the principal's.
      1. **`ccarchive.1` says encryption is not built, and a test keeps it saying
         so.** The page's DESIGN section (`instruments/man/ccarchive.1:113`):
         "planned, not yet built. Today the archive is readable by anyone who can
         read the destination." Encryption was built on 2026-12-14, and the same page
         has an ENCRYPTION section. `instruments/ccarchive.test.js:709` asserts the
         words "not yet built", so correcting the page alone turns the suite red.
      2. **`cctranscript.1` says the archive leaves out the `.meta.json` beside each
         subagent's log** (`instruments/man/cctranscript.1:211`), and gives that as
         the reason its count reads the logs alone. `ccarchive` captures that file
         (`instruments/man/ccarchive.1:154`; `captureClass` in `instruments/ccarchive`,
         held by a test).
      3. **The brief-writer's prompt names a variable the harness does not set**
         (`skills/fleet/brief-prompt.md:17`): `$CLAUDE_SESSION_ID`. The harness sets
         `CLAUDE_CODE_SESSION_ID`, which every tool here reads. So the prompt's
         fallback applies and the brief says "this brief-writer" with no id. The
         queue refuses a brief to its writer by that id (`CCF42`), so for such a
         brief only the `Started by` half of the refusal has something to match.
         `ccfleet` fills `{SESSION}` with the id on every launch, and the prompt does
         not use it.
      4. **The worker prompt runs a tool the child does not have**
         (`skills/fleet/worker-prompt.md:11`): "Verify: `tools/pins.py --atelier
         {ATELIER} …`", from inside a child's worktree. The adopt prompt has the
         right form, `{ATELIER}/tools/pins.py`. It fails loudly.
      5. **`fleet/plan.md` says "no instrument reads the plan's weekly meter"**
         (`skills/fleet/plan.md:113`) and asks for two readings by the principal.
         `ccfleet meter` reads it, as `skills/review/plan.md:119` says.
      6. **The onramp's list of commands leaves out three**
         (`skills/session/onramp.md:60`): `fleet plan`, `fleet briefs` and `session
         adopt`. `115/540` item 5 fixed the same list once; the routers and both
         manifests are held to the action files by a test and this list is not.
      7. **Two action files describe their tool as narrower than it is.**
         `skills/repo/hook.md:3`, and the same words in `skills/repo/SKILL.md:41`, say
         the hooks check "secret · leak · link"; the hook runs every hook-plane check
         in `tools/floor.py`. `skills/fleet/pins.md:46` says `--check` fails when a
         child is stale; it also fails on a floor copy that differs, is unstamped or
         cannot be compared (`tools/pins.py:1436`).
      8. **`ccrepo.1`'s exit codes leave out a refusal**
         (`instruments/man/ccrepo.1:804`): a malformed `--context` exits 2 and the
         list for 2 does not name it. The test called "a malformed --context exits 2"
         (`instruments/ccrepo.test.js:619`) asserts only that the command failed, so
         no test holds any of `ccrepo`'s codes.
      9. **Two design notes contradict their tools.**
         `instruments/ccclose.design.md:169` lists the scratch-folder check among the
         four that "can never fail"; the entry itself (line 218) and the table say a
         file left there fails the close, since 2026-12-13.
         `instruments/ccopen.design.md:204` sends unparked asks to `ccclose`'s
         "oldest-asks check", withdrawn on 2026-11-24, and line 235 says reads 4 and 7
         look at the session record, where the session files are now read 8.
      10. **`ccapple.1` gives a Python floor of 3.8** (`instruments/man/ccapple.1:706`,
          and the tool's header, `instruments/ccapple:96`), where the instruments' page
          says 3.9 or later (`instruments/README.md:162`). `115/580` item 10 corrected
          the same line for `ccfleet`.
