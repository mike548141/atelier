- [~] (claimed 2026-12-14-1211, wt: atelier-qr-4817-actual) 🔎 **`ccrepo`'s Actual column does not show real spend** `[M][tool]`. Found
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
