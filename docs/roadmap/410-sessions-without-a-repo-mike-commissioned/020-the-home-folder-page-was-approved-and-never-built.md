- [ ] **The page a session reads when it has no repo was approved on 2026-11-09 and never built**

      Filed 2026-12-27 UTC by queue run 79165f65. It is `SDB10` (minor) on `160/1140`.
      `RECORD.md` § *A session with no repo* tells such a session to read a thin page in the
      person's home folder. `410/010` records the approval and says the page is the person's
      own, so it was not built there. No item or owner was left, so the rule points at
      nothing.
      **Owed:** check first whether the user-level onramp now does this job
      (`skills/session/user-onramp.md`). If not, draft the page for him and put it in his home
      folder on his word. It is personal, so none of its text enters this repo.
