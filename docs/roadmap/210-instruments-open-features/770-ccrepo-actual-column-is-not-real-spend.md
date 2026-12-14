- [ ] 🔎 **`ccrepo`'s Actual column does not show real spend** `[M][tool]`. Found
      2026-12-01 by the principal on a whole-range run (session 3ab245fa). His words,
      verbatim: *"We need to find a way that the real costs (Actual (NZD) column)
      reported in ccrepo represents reality"*, then *"Put that on the board"*.
      **Measured on the operator's logs, 2026-12-01, seven months in range:** the
      Actual column's TOTAL equals exactly one month's plan fee. The spend footnote
      under it reports invoiced figures for two of the seven months and a ⚠ that the
      other five have none. So the column understates the range's outlay several
      times over, and the per-repo figures inherit the error. Amounts stay in the
      operator's private receipts ledger, not here.
      **Causes, read from the code:**
      1. `actualFor` splits ONE month's fee (`plan.monthlyCost`) across every
         covered token in scope, whatever the range. The footnote says *"Plan fee
         shown is one month"*, but the header says Actual.
      2. The fee is one constant. A plan change mid-range (an upgrade with a
         prorated credit) is priced at today's fee for every month.
      3. `spend.periods` is fed by hand from a receipts ledger last collected in the
         range's second month. Nothing refreshes it, and only the footnote shows
         the gap.
      4. Money spent outside the plan reads as $0. `plan.covers` matches by model,
         not by how a session was paid for, so a headless pass billed to API credit
         (the Agent SDK lane, the batch lane, the drain's API passes) is counted as
         plan-covered. Extra-usage charges and console credit purchases appear
         nowhere.
      5. Open question: is token count the right basis for splitting the fee? About
         97% of tokens are cache reads, priced at a tenth of input, so a split by
         raw tokens weights cache-heavy repos well above their API-equivalent cost.
         Splitting by the Est share may fit how plan limits are used up. How the
         limits are actually metered is unverified; decide on evidence, not by guess.
      **Shape:** compute Actual month by month: each month's real outlay (the
      invoiced figure where there is one, else that month's plan fee, flagged as
      assumed) split by that month's usage, then summed over the range. Add
      per-token spend for sessions billed to API credit. That needs a per-session
      record of how each session was paid for: check whether transcripts record the
      auth route; if not, have `ccfleet` and the drain tooling write a lane ledger.
      Feed `spend.periods` from the receipt emails (`ccmail` already reads Gmail)
      and the console's cost report, not by hand. Warn in the table, not only the
      footnote, when a month has no figure.
      **Done when:** a closed range's Actual total matches the receipts plus console
      spend for that range within a stated tolerance, with fixture tests for a
      mid-range plan change, a month with no invoice and an API-credit session.
      **Feeds:** `440/010` (real spend counted). Builds on the actual-spend work in
      `990/1190`. GitHub Actions minutes, also real spend under `440`, are outside
      this tool's reach and stay there.
      **Built 2026-12-14 (worker `qr-4817-actual`), in the tool only; the item stays open
      for the data it cannot make.** `instruments/ccrepo`: (1) Actual is computed month by
      month: each month's outlay is the `spend.periods` invoice, else that month's plan
      fee marked assumed, split by that month's usage in scope, summed up the tree. A
      month `--since`/`--until` cut is counted pro rata by calendar day; a month short
      only because the logs start or stop inside it counts whole (the fee was for the
      whole month and the tool cannot see the logs are short). (2) `plan.feeHistory`
      dates a plan change; `plan.monthlyCost` stays the standing fee and reads as before
      for a config without history. (3) The table shows it: a `*` on a figure resting on
      an assumed month, the months and their share of the total on the line under it,
      and an always-printed basis line; JSON rows gain `actualAssumed` and
      `apiCreditCost` (always present, zeros included), meta gains `actualBasis`. (4)
      API credit: **the transcripts do carry a route record** (`api-request-route`:
      provider and credential; `session-owner`: `via`), but only from about Claude Code
      2.1.34x, and on the operator's machine 27 of about 2,100 sessions have one, all
      `login` (117 records `unrecorded`); the Agent SDK lane's sessions have none. The
      value an API-key session would write has never been seen, so ccrepo reads and
      keeps the record (rollup schema `/3`) but moves a session off the plan only where
      the new `apiCredit` block names it: `credentials` (a recorded value), `sessions`
      (id prefixes) or `periods` (UTC days, optional model and entrypoint filters),
      priced at list price per token. (5) The fee-split basis is unchanged. **Evidence
      on the basis:** the logs hold 44 hourly `usageReport` readings (whole-percent
      weekly meters, from 2026-12-06), no per-message meter, and a limit shared with
      other surfaces, so they cannot separate a raw-token weighting from a cost
      weighting; wanted: paired meter readings and per-message usage over a quiet
      period, or the limit's published formula.
      **Measured on the operator's real store (range to 2026-12-13, percentages only):**
      Est, token and message columns, and every existing JSON field other than `actual`,
      identical old against new, with billing and with `--no-billing`; `spendReconciliation`
      keeps its old values and gains `invoicedMonths`, `assumedMonths`, `proratedMonths`.
      Actual's invoiced part, less uncovered spend, equals the footnote's billed figure
      to 0.000% (usage mode, 2 of 7 months invoiced); 76% of the new Actual total rests on
      assumed months; the old column was 17% of the new total; rows sum to the total to
      0.001%.
      **Still missing, and who writes it:** (a) invoices for the five assumed months in
      `spend.periods`, from the receipts ledger or `ccmail`, which the operator or a
      session with the mail grant feeds (not this tool's reach); (b) a per-session ledger
      of sessions billed to API credit (session id, start, end, lane), written by
      `ccfleet` and the drain tooling's owner when a session is started on the credit
      lane, so `apiCredit.sessions` can be fed from it; until then `apiCredit.periods`
      with `entrypoints: ["sdk-py"]` is the operator's stand-in and covers the SDK
      lane only; (c) console credit purchases and extra-usage charges appear in no log:
      they are invoice-side figures for `spend.periods`; (d) one real API-key session's
      route record, to learn the string `credentials` should name; (e) the "done when"
      tolerance against receipts plus console spend can only be measured once (a) and (c)
      are in.
      review: not warranted — a report figure only: it gates nothing and deletes
      nothing, every assumed month is marked in the table itself, and the old and new
      columns were compared on the real store before landing.
