- [x] 🔎 **`board.py` counts `[x] ⏳` as a queued review, but `pointerscan`'s
      state check skips every `[x]` item, so a verdict that flips the marker
      and leaves the glyph is miscounted and never flagged (found 2026-12-11).**
      This class recurred after the `130/020` fix. Found by a fleet health sweep
      (orchestrator session `e2724741`) while it counted the queue for its report.
      - **Evidence:** `f7119cd0` landed the RK verdict and flipped `160/1450` and
        `160/1740` from `[~] ⏳`/`[ ] ⏳` to `[x] ⏳`. Both items record the pass as
        run (`✅ **PASS RAN 2026-11-25 UTC**`, `✅ **Closed 2026-11-25 UTC by
        the RK verdict**`). From then until this sweep the index's `⏳ Review`
        total counted both, and `pointerscan` on the two files printed
        "clean". The cause is in `tools/pointerscan.py` `queued_state`: a
        glyph in the marker counts, and one in the state prefix counts only
        when `marker.strip() != "[x]"`. So `landed_findings` never sees an
        `[x] ⏳` item. `board.py` treats a `⏳` on the state line as unfinished
        whatever the marker (`docs/roadmap/README.md`: "a marker other than
        `[x]`, or a `⏳` on the state line").
      - **Done in passing, so the count is honest now:** the health sweep took
        the `⏳` off both state lines, as the legend says the verdict's commit
        should have. No other word changed. The tool gap is left for this item.
      - **Also seen, same family:** `320/1070`'s title carries `⏳` in prose
        ("carry 🎯, not ⏳"), outside a code span, so the index counts that
        hand-up as one queued review. It queues no pass.
      - **The work:** make the two tools agree on what a queued state line is.
        Either `pointerscan` reads `[x] ⏳` as queued and fires `landed`, or
        `board.py` stops counting it. Then decide whether a glyph in title prose
        should count. A test should cover each shape.
      - ✅ **Done 2026-12-13 (queue run 7191800f, a Sonnet 5.5 worker, Opus 5.5
        orchestrating):** one reading, `pointerscan.state_flags`, now serves
        both tools. A glyph counts only in the state position: the marker, or the
        run of flags between the checkbox (and any claim) and the title's first
        word; a glyph in title prose or a code span does not. `[x]` carrying the
        queued glyph is reported by a new `state` finding
        (`done_queued_findings`, advisory like the rest, the archive section
        exempt through one shared `ARCHIVE_SECTION`), and `board.py` still
        counts it as queued. Measured on this board before the change: three
        open items and three archived done items would change; the index's
        `🎯` total goes 125 to 124 and `⏳` 28 to 26. The two `⏳` drops are the
        two hand-ups whose titles say the word; the `🎯` drop is one item whose
        title says "(🎯 Mike)" after its decision was answered.
        A dated grace covers children floating at floor@main: until
        2027-01-31 (UTC, `BOARD_GLYPH_WARN_UNTIL`) a `board.py --check` index that
        is stale only under the new reading passes with one advisory line, on
        both planes, and blocks from that date; the old reading is one parameter
        and is deleted with the date.
      `review: not warranted`: a miscount shows in the index and the worst case,
      a real marker read as prose, was surveyed across 26 boards and found in
      none.
