- [ ] **The review drain's reviewer prompt leaves out one rule on reading live data: a kept field whose value is not a single value is not safe to print**

      Filed 2026-12-27 UTC by queue run 79165f65, because the repair had no owner. It is `DC4`
      (middling) on `160/999`, covered by his 2026-12-15 answer on `420/060`.
      `skills/review/orchestrator-prompt.md` tells a reviewer to allowlist fields before
      printing. It does not say that a kept field can hold an object or a list with a secret
      inside, which is the case `SECRETS.md` § *Exposure* was widened for (`320/090`).
      **Owed:** one clause there, pointing at that section: a value that is not a single value,
      under a kept field, is dropped or never printed whole. It was held on 2026-12-27 because
      a running drain was using the file; land it when no drain is running.
