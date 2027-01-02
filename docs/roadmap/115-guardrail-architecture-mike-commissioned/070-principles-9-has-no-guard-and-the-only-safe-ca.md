- [x] **`PRINCIPLES.md` §9 has no guard, and the only safe candidate is scoped
      to structured data.** §9 says data carries the time dimension its domain
      implies; nothing checks it, in any repo. `datescan` is not that guard and
      was never trying to be — it enforces `EVIDENCE.md` §7 over written prose,
      and a record with no dates at all passes it clean. §9's own closing
      paragraph already separates the two questions: this principle says the
      dimension must *exist*, `CONVENTIONS.md` says how a stamp is *written*
      once it does.
      **Why structured data only.** The case-file's second clean pattern is that
      guards over machine-shaped input — link resolution, licence headers,
      signatures, tracked-path globs, floor config — barely drift, while guards
      over prose drift constantly. A schema, a JSON document or a YAML document
      carries its own licensing context: the fields are there or they are not.
      A prose guard for the same concern would be the definite-description
      rule's failure repeated, and that one was built, measured at a 90.6%
      firing rate over 6,764 replies, and deleted the same day on its own
      numbers.
      **What it would check, at minimum:** two timestamps rather than one —
      world time and record time — which is the accepted floor in every
      temporal-modelling tradition, and the pair §9 already names as two clocks
      kept apart. Beyond that, acquisition method where a stored value is a
      conclusion rather than an observation.
      **Blocked on:** the confidence decision above, which changes the field set.
      **Owned by:** the repo that owns the data, per §9's scope clause — atelier
      builds the check and the propagation pointer, never the retrofit.
      **Measured and designed, 2026-12-27 UTC:**
      [the design note](../../decisions/2026-12-27-2212-time-dimension-check-design.md),
      a draft that recommends **building nothing now**. Of 2,486 tracked data
      files in 25 repos, 282 are records about the world. A rule that guesses
      from field names is wrong about 72% of the time, or 87% with raw
      snapshots counted. The owners' own validators already require a date on at
      least 217 of the 282. Ten files have a real gap, and those are their
      owners' to fix. If a check is wanted anyway, the note gives its shape: a
      list declared in the repo's own floor config, warnings only. **Open:** the
      note's two questions for the principal.

      **2027-01-02** (queue run 79165f65): not built, as the measurement recommends. Nothing is asked of
      the principal; *What would reopen this* in the design note says when to look again.
