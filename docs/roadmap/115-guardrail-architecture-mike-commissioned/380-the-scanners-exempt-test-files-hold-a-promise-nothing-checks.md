- [x] (claimed 2026-11-06-1153, wt: atelier-qr-722a-exempt)
      🔎 **The scanners' exempted test files rest on a promise nothing
      checks: "deliberately fictional", so real key material can land there
      unseen.** `.secretscanignore` exempts `tools/test_secretscan.py`,
      `tools/test_leakscan.py` and `tools/test_signscan.py` whole, on the
      stated ground that their fixtures are fictional or example-shaped. No
      check holds them to it. Found 2026-11-06 by queue run 722ac2e2 at its
      own landing of `320/790`: the worker's fix added four real throwaway
      private keys (EC and RSA PKCS#8, SEC1, PKCS#1) to
      `tools/test_secretscan.py` as fixtures, every check passed, and only the
      orchestrator's read caught it before the push (the branch was amended
      to synthetic DER; nothing reached `main`). The keys were never in use,
      but a public repo carrying working private keys draws every third-party
      scanner, and the next one need not be throwaway.
      **A possible shape, to judge:** keep the exemption, and add a narrow
      check that does run on the exempted files, for what "fictional" is
      meant to exclude: a base64 run that decodes to a private-key DER form
      (a SEQUENCE opening with an INTEGER version, the test `320/790` added in
      reverse), or a real PEM private-key block with a body that decodes.
      Fixtures that need a private-key shape build it at test time, as
      `synthetic_private_der` in `tools/test_secretscan.py` now does.
      Taken by the finding run, advisory first (it changes what a guard
      reads inside its own exemptions, and children float at `main`).
      ✅ **DONE 2026-11-06:** `tools/secretscan.py` gives a file a
      `.secretscanignore` glob skips one check, `exempt-private-key`, in the
      advisory tier (exit code unmoved): a PEM private-key block, or a base64
      run (quoted fragments joined) of at least 100 decoded bytes, that
      decodes to a private key's DER outline (PKCS#8, PKCS#1, SEC1, encrypted
      PKCS#8, OpenSSH). Every other rule stays skipped. `--disable
      exempt-private-key` stops the file being read. Tests build every key at
      run time. Probed before landing over every child with a
      `.secretscanignore` (13): blocking results unchanged, run times within
      noise, and the rule's only hits are in one child that tracks dead TLS
      keys as recorded debt (true positives, reported, not blocking).
      Cold pass queued as `160/1040`.
      - Note 2026-12-20 (`160/1040` XK13): the "13" above has no recorded
        method and does not reproduce; the cold pass's two fleet runs counted
        11 of 21 wired children with a `.secretscanignore`. The gap is likely
        discovery (every git repo under the parent, against wired children
        only); the original count's method was not kept.
