- [ ] **2 repos still owe the declaration — blocked by their own reds.** Their
      hooks refused the commit on pre-existing findings (broken internal links,
      decision records with no review line). **Deliberately not forced:** those
      two were already bootstrapped past their gate once with `--no-verify`, and
      once is the honest resolution while twice is a habit. They get the licence
      gate when they clear their existing findings — which is the forcing
      function working exactly as designed, not a rollout failure.
      **2026-12-27** (queue run 79165f65): half done, so this stays open. Both repos
      cleared their findings and their floors are green. One has since declared its
      licence and runs the check. **Left:** the other holds a `LICENSE` file but
      declares no `licence` in `.atelier-floor.json`, so `licenscan` does not run
      there; two children scaffolded later are in the same state. It is one line in
      each, in that repo's own session, and no board of theirs was found carrying
      it.
