- [x] **`ccgrab` — a web-media capture instrument (Mike commissioned 2026-09-09;
  placement RULED 2026-09-09 — `instruments/`; idea recorded, build NOT started)**

  **What grounded it.** A session captured a public vendor webinar end to end —
  the recording, three transcript formats, the presenters' slide deck, and a
  sampled frame set — without screen capture, HLS reassembly or a login. The
  whole asset manifest was embedded in the page's server-rendered HTML, so a
  plain `curl` plus a grep found `contentUrl`, the chapter list, the transcript
  paths and the slide deck sitting beside each other. The one non-obvious step
  was that the transcript files answered from a different host than the video,
  and the obvious host returned 403 for them.

  **Why it is worth a tool rather than a note.** The method generalises past the
  one platform: *read the raw page before reaching for a screen recorder* is the
  reusable part, and it is the step a session skips. It currently survives only
  as a machine-local note outside this repo, so each future session rediscovers
  it by hand.

  ## ✅ Placement: `instruments/` — ruled 2026-09-09, and the objection was wrong

  This item was filed arguing that `instruments/` is scoped to what observes or
  extends the human+Claude collaboration, that all four existing instruments
  read the collaboration's **own artefacts**, and that a downloader reading
  someone else's website would therefore widen the layer by precedent. Mike
  pushed back — `ccmail` had landed that same morning doing exactly that.

  **He is right, and ADR 0006 had already answered it twice.** The 2026-07-12
  addendum admitted `browser-fetch`, which drives Chrome to fetch other people's
  websites, and stated in terms that the earlier sub-norms are *"descriptive of
  the first two instruments, not constitutive of the layer"*. The 2026-09-09
  addendum then admitted `ccmail`, which authenticates to a third-party service
  and pulls down other people's data. "Reads the collaboration's own artefacts"
  was retired as a membership test two months before this item invoked it. The
  objection was not a finding; it was a stale reading of a live ADR.

  ## 🤔 The real test, which is not the one that was raised

  ADR 0006's rule is **purpose**: value must *be* the teammateship, and it draws
  the boundary explicitly — *"a general browser-automation utility Claude merely
  uses would be estate/infra, not an instrument."* That test bites here in a way
  the ownership question never did. `ccmail` passes it squarely because the
  operator has no use for it at all; they open their own mail in a mail client.
  **A downloader does not pass on those terms** — a human can want a video file
  for themselves, and a tool that just fetches one is a general utility that
  belongs with the estate.

  What makes `ccgrab` an instrument is narrower, and it should be built to it:
  **a recording is opaque to a session, and this makes it legible.** A session
  cannot watch 100 minutes of video, but it can read a transcript, chapter
  offsets and a slide deck. That is `browser-fetch`'s exact shape — reach what
  the teammate otherwise cannot — rather than a convenience download.

  **This scoping is the membership test, so it is also the design:** the
  transcript, chapters, slides and sampled frames are the **primary output**;
  the video file is a by-product for the human. Built the other way round — video
  first, text incidental — it is estate/infra by ADR 0006's own boundary and
  should be moved out. Whoever builds it should re-run that test before starting,
  not inherit it.

  ⚠️ **Dependency cost, reduced by the scoping.** The legibility core — scrape
  the manifest, fetch transcript and slide assets, report what it could not
  identify — is **zero-dependency**, which keeps it beside `ccarchive`,
  `ccrepo` and `cctranscript` rather than in `browser-fetch`'s dep-carrying
  category. Only frame extraction needs `ffmpeg`, and only the fallback path
  needs `yt-dlp`; neither is house-managed and there is no package manager on
  the machine. Make both **optional edges that degrade loudly**, not
  preconditions.

  **Scope, still open.** One proven platform or a general scraper? A general
  scraper is a maintenance treadmill against pages that change without notice,
  and its failures are silent — it returns something plausible rather than
  nothing. The honest shape is a small set of named handlers plus a generic
  manifest grep that reports what it found *and what it could not identify*,
  never a confident guess. `EVIDENCE.md`'s honest-instrument doctrine applies
  directly: "unknown" must be reachable output.

  🚩 **Posture, fixed at the item rather than at the build.** Public, ungated
  content only: no credential use, no login replay, no DRM circumvention, no
  bypassing a registration wall. Stated here so a later session extending it
  argues against a written line rather than filling a gap. Note this is a
  *narrower* posture than `ccmail`'s, which deliberately does hold a credential —
  the difference is that `ccmail` authenticates as the operator to the
  operator's own mailbox, where `ccgrab` would be authenticating to someone
  else's service to reach someone else's content. Output paths stay outside any
  git work tree, the same guard `ccarchive` and `ccmail` carry.

  📋 **Owed at build, not now:** an ADR 0006 addendum, per the layer's own
  practice of recording each admission with what it stretches. Nothing to add
  while the item is unbuilt — the addendum records a landing, and this has not
  landed.
      💬 **Answered 2026-11-20 UTC: build it.** Asked through the device at
      queue run 08cd3b95's close whether the item was an idea to keep or work
      to build, his pick verbatim: *"Build it, one site first (Recommended)"*
      (option text: *"A future run builds the no-dependency core: find the
      page's video listing, then fetch the transcript and slides. It reports
      anything it can't identify rather than guessing. Starts with one proven
      site."*). So this is no longer idea-only: it is selectable, one proven
      platform first, under the posture and scoping above.

      🔧 **Built 2026-12-14 UTC (queue run 4817): the first slice.**
      `instruments/ccgrab` with its man page, tests, README section and the ADR 0006
      addendum. The membership test was re-run before building and shaped it: the
      transcript, chapters and slides are the output, and the video needs `--video`.

      **What the build found.** The method in this item gets past a registration
      gate by accident. Of two public pages of the first platform, one had its
      owner's gate switched on and still carried every file address in its HTML. So
      the gate is judged before anything is looked for, a gated page stops the run
      (exit 3), and a gate setting that cannot be found stops it too.

      **Measured live, class-level only.** Four requests in all: two pages, one
      slide list read for its shape alone, and one `--list` run. The ungated page
      gave a transcript in three formats, eleven chapters, one deck with pictures and
      one video, with nothing unidentified. The gated page was judged from its saved
      copy, not by a live run. **Unproven live:** a full fetch of any file; the
      fetching is tested only against a stub server with invented pages.

      **The guard is one module now.** `ccarchive` and `ccmail` each had a copy;
      both load `instruments/ccfiles.js`, and `tools/test_one_module.py` holds it.

      **Left, not built:** still frames (`ffmpeg`), a `yt-dlp` fallback, putting a
      stream together, a second named platform, and any clean-up of the cache.
      `instruments/install` has not been run, so the command is not on `PATH` yet.

      Closed 2026-12-14: his pick was one site first, and that is built. What is left is
      optional and waits for a page that needs it. Its cold pass is queued as `160/2200`.

      Commitment: a session trusts its "found", "none", "unknown" and "not gated", and
      opens addresses a stranger's page supplies; `ccmail` and `ccarchive` now rest on the
      shared guard that keeps mail and transcripts out of a repo.

      Worst failure: a gated page is read as open and its owner's restricted content is
      taken, or the shared guard lets private data into a public repo.

      Why the floor misses it: the gate rule rests on two real pages and the stub pages share
      the build's idea of the layout, so a different kind of gate looks like a success.
