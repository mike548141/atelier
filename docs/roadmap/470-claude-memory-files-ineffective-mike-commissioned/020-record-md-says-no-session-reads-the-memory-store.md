- [ ] 🔎 **`RECORD.md` says no future session reads the memory store; the
      index line is read almost every session** `[S][doctrine]`. Found
      2026-11-30 by the `470/010` measurement
      ([`../../method/census/2026-11-30-1136-memory-store-use-and-drift.md`](../../method/census/2026-11-30-1136-memory-store-use-and-drift.md)).
      `RECORD.md` § *Record and close* describes the person's memory store as
      one *"which no future session of the repo will read."* Measured: each
      memory's one-line index entry loaded in 3,993 of 3,996 later sessions
      of its repo, and in subagents too. What is true is narrower: the body
      is rarely opened (8% to about 30%), and the store reaches no other
      repo, machine or cloud session. The wrong premise makes a memory look
      harmless because unread, when its one-line paraphrase is in fact read
      every time. **Owed:** correct the sentence to what was measured. Wait
      for the principal's ruling on `470/010` first, since that ruling may
      rewrite the same passage.
