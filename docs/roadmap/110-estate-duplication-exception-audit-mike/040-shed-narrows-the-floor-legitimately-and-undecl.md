- [x] **`shed` narrows the floor legitimately and undeclarably.** It omits the
      **Estate resources** bullet — correctly, since `shed` *is* the estate root
      and cannot point up to itself — and appends a *How other repos refer to
      THIS one* bullet in its place. That is exactly the `narrow=<reason>` case
      the doctrine defines, and it cannot be declared while the block is
      unstamped. Resolves with the retrofit above.
      ✅ **Closed 2026-12-27** (queue run 79165f65). Nothing is left to declare. Read
      2026-12-27, the estate root's floor block is stamped and carries the Estate
      resources bullet like every other child's, so it narrows nothing.
