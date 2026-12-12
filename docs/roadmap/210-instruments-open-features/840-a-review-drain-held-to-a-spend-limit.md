- [x] **A review drain can be held to a spend limit, not only to the weekly reset**
      `[M][tool]`. Commissioned by the principal, 2026-12-12 (session f19ce704), verbatim:

      > To date our main use for limiting review drains has been managing local
      > hardware and software constraints to maintain a stable and performant
      > system and using all of the weekly budget before it expires 12PM NZT Mon
      > each week. The latter is mainly a scheduled target.
      > We should be able to target other limits as well. For example,
      > * Say I tell you I want to use up to 20% of the weekly budget but no
      > more, or up to 20% and then finish the work in flight but dont start
      > anymore. Its no longer about meeting a schedule
      > * Similar to that would be a dollary limit of API credits to use instead
      > of a % of weekly budget

      ✅ **Built 2026-12-12 (session f19ce704, `atelier-4e`, Opus 5.5):** `ccfleet
      drain --limit weekly=20%`, `weekly-to=85%` or `usd=50`, with `--at-limit
      within` (the default: a pass starts only if it fits) or `finish` (start until
      the limit, then finish what runs). Neither stops a running pass. The weekly
      meter is read by `claude -p /usage`, which calls no model and cost US$0 when
      run on 2026-12-12; `ccfleet meter` prints it. `man ccfleet`, *Spend limits*;
      `skills/review/run.md` maps the principal's words to the flags.
      **The builder's calls, not his words:**
      - a limit never kills a pass, after his 2026-11-23 words to the drain ("Once a
        review is started we will finish that review"), so "no more" is kept by not
        starting one that may not fit;
      - the weekly share is the whole account's rise since the drain began, since the
        meter does not split it by session;
      - a restarted drain counts on from the first start that budget week;
      - `weekly-to` was added beside his two, from his 2026-12-06 order to keep 15%
        back until a set hour, which a session then held by hand.

      **Not covered, and open elsewhere:** the API-credit route is not one of
      `ccfleet`'s; the adopter's own lane carries a dollar cap already, and its home
      here is `350`. The load, heat and taper governor, and any limit on a fleet
      sweep (`drive`), stay with `320/980`.

      Commitment: a drain left unwatched stops at the amount the principal named.
      Worst failure: the limit silently never bites, and a drain meant to take 20%
      takes the week. (The build's own tests caught one such: with one pass at a time
      the meter was never read again.)
      Why the floor misses it: the tests fake the meter's text and each pass's cost;
      the real text is the CLI's and can change. review: queued, `160/2070`.
