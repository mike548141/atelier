- [~] (claimed 2026-12-27-1845, session 79165f65, wt: atelier-qr-7916-tools) **Hand-up: once a tree passes 50,000 findings, `secretscan` counts lines that carry a valid allow-marker as blocking, and lists none of them.** Filed 2026-12-15 <!-- wrapscan:allow: a state line carries the whole state in one line so the index reads true -->

      A hand-up from a private child, under `PROPAGATION.md` § *Pointing up*.

      **What happens.** `_record` takes a slot, or adds to `blocking_over_cap`,
      as each finding is made. Allow-markers, the listed values and the
      same-span dedupe are applied afterwards. So past
      `MAX_MATERIALIZED_FINDINGS` every later line that is properly excused
      still adds to the blocking count and the exit code. The report gives a
      count and no path or line, so nobody can read the findings down. The
      50,000 slots are shared, so advisories alone can use them all.

      **Reproduced 2026-12-15 on invented data, at `bcdab12b`.** File `a`
      holds 50,001 lines, each with one SHA-256 hex digest (advisory). File
      `b` holds one 44-character random token with a high-entropy allow-marker
      and a reason. `b` alone exits 0. `a` and `b` together exit 1: "1 more
      blocking finding(s), counted but not listed". In the child, the same
      tool run over the tree in parts passed on every part.

      **What it costs.** A whole-tree scan of a large repo stays red with
      nothing to fix, which teaches a reader to ignore it. A real secret past
      the cap would look the same as the excused lines.

      **Suggested.** Apply the exemptions and the dedupe before a finding
      takes a slot. Give blocking findings their own budget. Always print a
      blocking finding's path and line, whatever was kept of the rest.

      **A second defect, in the same file.** `_scan_file` dedupes the later
      windows of a line over 4 MiB by (rule, excerpt), and an entropy excerpt
      holds only a length and a rounded entropy. Reproduced the same day: two
      different 40-character tokens, both after the first 4 MiB of one 5 MB
      line, are reported as one finding. Fixing the first then reveals the
      second. Suggested: dedupe on the position in the line, or on a digest of
      the value.
