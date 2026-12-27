- [x] **Aggravating factor worth keeping:** both failing sessions were making
      multi-repo state changes, where reality moves underneath the session. A
      long session doing pure analysis would not show this — which is testable,
      and is why the simpler story ("long sessions are worse") should be
      resisted.
      ✅ **Closed 2026-12-27** (queue run 79165f65). This is an observation kept
      beside `020/190`, and it names no work of its own. It stays readable here for
      whoever tests session length against failure. Nothing was re-measured.
