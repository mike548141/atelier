- [ ] **`ccarchive` protects every Claude channel, not only Claude Code's transcripts on this machine** `[L][tool]`. Commissioned by the principal, 2027-01-02 (session a0e1d75f), verbatim:

      > Add an item on the board ccarchive should protect not only claude code
      > session transcripts but all the other channel endpoints like claude code
      > cloud, claude chat desktop and web, duet, design and whtaever else there is

      **The gap.** `ccarchive` reads one place, `~/.claude/projects` (plus the prompt history
      beside it). A conversation held anywhere else has no copy in the archive, so deleting it, or
      losing the account, loses it.

      **The channels, as first looked at 2027-01-02.** "Read" means read that day on one Mac or on
      the vendor's own page; the rest is a question for the build, not a finding.

      | Channel | Where it lives | A way to get it | Known so far |
      |---|---|---|---|
      | Claude Code, local (terminal, editor) | `~/.claude/projects` | `ccarchive` today | Covered |
      | Claude Code, desktop app | The app keeps small session records in its own folder | Not checked | Whether its transcripts all land in `~/.claude/projects` |
      | Cowork (desktop app) | `~/Library/Application Support/Claude/local-agent-mode-sessions/` | Files on disk | Read: transcripts, subagent logs and an `audit.jsonl`, in Claude Code's own layout, outside what `ccarchive` reads. The cheapest gap to close |
      | Claude Code, cloud | The vendor's servers | `claude --teleport` brings one session down at a time, from a clean checkout of its repo | Read: deleting one is permanent. Not stated whether the account export includes them |
      | Claude chat (web, desktop, phone) | The vendor's servers | Account export | Read: included, without the original uploaded files; long tool results may be shortened in some newer chats |
      | Claude Duet | The vendor's servers | Account export | Read: chats, working notes and scheduled tasks included; files are not |
      | Artifacts | The vendor's servers | Each one's own download | Read: the export lists links only, not their text, files, comments or versions |
      | Claude Design | The vendor's servers | Not found | Not named on the export page |
      | Anything else (projects and their files, memory, Claude in Chrome, Slack, Office) | Not checked | Not checked | The build starts by completing this list |

      **The account export, read 2027-01-02**
      ([the vendor's page](https://support.claude.com/en/articles/9450526-export-your-claude-data)):
      asked for by hand in Settings > Privacy on the web or desktop app; the link arrives by email,
      lasts 24 hours and may work only once; a large one comes as several ZIP files whose names can
      collide, so each needs its own folder. The page names no way to schedule it.

      **Do, in this order:**
      1. Complete the channel list, and for each say what is kept, what is lost and how it was checked.
      2. Cowork: archive its local files as a second source, with the same signing, compression and
         restore as today.
      3. The export: a command that takes the downloaded ZIPs, checks them, and files them in the
         archive, keeping each earlier export so a chat deleted since is still held.
      4. Cloud sessions, artifacts and Design: a supported route for each, or a plain line saying
         there is none.
      5. Every run reports each channel with the date it was last saved, and says so when one is
         stale or not covered. Silence must never read as "protected".

      **Settle in the design:**
      - **Encryption comes first for the new channels.** Chats can hold more personal matter than
        code sessions. The archive is plain text until `210/020` is switched on, and that waits on
        the two serious faults of `160/2240`.
      - **Getting data off the servers.** Supported routes only. A signed-in browser session or an
        undocumented interface is a choice for the principal, with its risks put to him.
      - **No background, login or scheduled item is added without his word** (`210/670`).
      - **One archive tool.** Extend `ccarchive`; a second archiver is a defect (section `490`).
        `cctranscript` should be able to read what is saved (`490/030`).

      **Done means:** every channel on the completed list is either archived, with a restore or
      read-back proved on real data, or named in `ccarchive`'s own report and man page as not
      covered, with the reason.
