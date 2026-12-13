- [~] (claimed 2026-12-13-1152, wt: atelier-qr-7191-secret) 🔎 **`secretguard` splits a command at a `|`, `;` or `&` inside quotes, so `grep -E 'A|B' <secret file>` passes** `[S][tool]`.
      Found 2026-12-13 by the worker on `320/1130` (queue run 7191800f), reading
      its replay of 14 days of real commands.

      **The gap.** `SEGMENT` splits on the bare characters and does not know
      about quotes. The stage it judges for `grep -E 'A|B' /x/a.env` is
      `grep -E 'A`, which names no path; the path lands in a stage that starts
      with `B'`, which is no printing verb. So the read is allowed, with the
      path written out or held in a variable. It was so before `320/1130`. The
      replay held a real loop of this shape over two `*.env` files.

      **Done means:** a separator inside quotes does not split a stage; the same
      replay shows no ordinary command newly refused; the cases are in
      `tools/test_secretguard.py`. Text inside `bash -c "…"` and `ssh h '…'` is
      still judged as it is today, where the separators inside the quotes are
      the remote shell's own.
