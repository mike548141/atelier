- [x] 🔎 **Three doctrine defects the enforcement census found in slice 3.**
      Found 2026-11-16 UTC by `020/220` slice 3
      (`docs/method/census/2026-11-16-1220-evidence-economics-communication-data.md`);
      reported, not fixed in passing. (A fourth, `EVIDENCE.md` §19 calling its
      `REVIEW.md` pointer "still owed" after it had landed, was this run's own
      stale sentence and was corrected the same hour; §17's is `115/410`.)
      1. `EVIDENCE.md` §7 bans relative-time words such as "currently" and
         "recently", `datescan` deliberately does not flag those two, and
         `ECONOMICS.md` uses "currently" with no date. Either the ban or the
         scanner's exemption is wrong.
      2. `ECONOMICS.md` says the model list stays out of the doc, then names
         models.
      3. `DATA-PROTECTION.md`'s rule to write a new file and rename it over the
         old one has no home of its own in any doctrine file.
      **Owed:** a decision per defect on which side moves; doctrine edits get
      their cold pass.
      ✅ **All three done 2026-12-27** (queue run 79165f65), text only. 1: the doc moved,
      and the ban and the scanner both stand. The three "currently"s in `ECONOMICS.md` are
      dated or dropped, and `EVIDENCE.md` §7 now says `datescan` leaves those two words to a
      reader. Other `docs/method/` files still use "currently" in a few places, some beside
      a date; they were not swept. 2: the foot of `ECONOMICS.md` keeps the full roster out and
      says the text names a model only where a dated ruling or a measured run does. 3: already
      fixed when read: `DATA-PROTECTION.md` says it is that rule's home (landed 2026-12-27
      under `160/1150`). review: not warranted — no rule asks for anything new.
