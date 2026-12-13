- [x] 🔎 **`secretguard` splits a command at a `|`, `;` or `&` inside quotes, so `grep -E 'A|B' <secret file>` passes** `[S][tool]`.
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

      ✅ **Done 2026-12-13 (queue run 7191800f, an Opus 5.5 worker, Opus 5.5
      orchestrating):** a separator inside quotes no longer ends a stage.
      Commands are judged on the plain split and on a quote-aware one, and
      refused if either refuses, so nothing got looser. Replay of 55,174 real
      calls: 7 more refused (6 real reads of secret-shaped files, 1 test of the
      hook itself), none newly allowed. A read that would print key names only,
      such as `grep -vE 'KEY|TOKEN' x.env`, is refused, as its plain form is.
      **Added by the run, from the census (`490/010`):** a heredoc a shell reads
      (`bash <<EOF`, `cat <<EOF | sh`) is judged as commands; it was dropped as
      data, so a plain read sent that way passed. A second replay of 55,072
      calls changed no verdict. The review of this and `320/1130` is
      `160/2090`.
