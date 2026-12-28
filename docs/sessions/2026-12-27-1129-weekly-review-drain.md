# 2026-12-27 11:29 UTC — the weekly review drain: 18 cold passes in this repo

**Brief:** the principal's drain order of Mon 2026-12-28 NZDT (`/atelier:review run`, no
further words, for the budget ending that day at 12:00 NZDT). Written by drain
session `6c31d9bd`, which ran no pass itself, wrote no brief and built none of
the work. Every reviewer ran on Fable 5.2 and its effort read back as high. Counted from
the result files.

## Verdicts

| Item | Subject | Findings | Session | Commits |
|---|---|---|---|---|
| `160/2190` | the one review checklist | 0 MAJOR, 8 minor, 4 nit | be3e8749 | `62f39f31`, `40da4004`, `a1300898` |
| `430/010` | a paused pass, the rule | **1 MAJOR**, 6 minor, 5 note | 98e20585 | `173554d4`, `f6b99c53`, `f0d6b96c` |
| `160/2170` | `secretscan`'s vouched values | **1 MAJOR**, 2 minor, 9 nit | d89dbf99 | `74044467`, `833f5d2e`, `6bb51746` |
| `160/2150` | `leakscan`'s whole digest and trust pin | 0 MAJOR, 2 moderate, 10 minor, 1 note | 8e113ca2 | `021a6f6c`, `e0082429`, `7a89c0cd` |
| `160/1860` | the scanners' pruned-directory count | **1 MAJOR**, 6 minor, 2 nit | 415900f1 | `8ddc6730`, `c87851f0`, `5aa32b14` |
| `160/1890` | `signscan`'s accepted exceptions | 0 MAJOR, 5 moderate, 4 minor, 5 note | 971bc7a4 | `ae1bed15`, `65b6f5e0`, `7d4247af` |
| `160/1600` | the Office and PDF metadata reader | **3 MAJOR**, 5 moderate, 5 minor, 4 note | 406637a6 | `7271d7ca`, `d13f8575`, `0d0fa709` |
| `160/2240` | `ccarchive` encryption at rest | **2 MAJOR**, 3 moderate, 9 minor, 3 nit | f96556b5 | `180f133b`, `2cfcc7c9`, `10ef1a6a` |
| `160/2160` | `sessionguard`, kill by name | **1 MAJOR**, 10 minor, 3 note | 1066c7fc | `b3758409`, `d51937b5`, `7cbf5f7b` |
| `160/2120` | `ccmail`'s own cache and install, re-check | 0 MAJOR, 11 minor, 5 nit | da4d2a69 | `4325e1c0`, `206821b3`, `33f44b46` |
| `160/1640` | the ipv4 skip and the grace removal | **2 MAJOR**, 4 moderate, 6 minor, 1 note | 8c897f6a | `0ed32947`, `b701cd24`, `7da4be31`, `751151b9` |
| `160/2020` | `ccapple whatsapp` and the port | **1 MAJOR**, 8 moderate, 8 minor, 4 note | 304587b2 | `163704c7`, `5f552508`, `04725ffa` |
| `160/1760` | slice 6 corrections and template permissions | 0 MAJOR, 1 moderate, 4 minor, 6 note | 3bdba71e | `706d66c2`, `d586c6d8`, `7b47afde` |
| `160/1510` | the guard convention and standardise cases, re-check | 0 MAJOR, 3 medium, 5 low | 1b788f2c | `3e6b7550`, `7bbd3ef3`, `272fffa8` |
| `160/1930` | a fixed bound, briefed by file, re-check | **1 MAJOR**, 6 minor, 2 low | cf92519a | `68fc70d4`, `afed45eb`, `a5244322` |
| `160/2110` | effective first, then efficient | 0 MAJOR, 11 minor, 3 note | 5c35de00 | `e5850279`, `872e6697`, `163852e3` |
| `160/2140` | `attribscan`'s claim and evidence precision | **1 MAJOR**, 3 moderate, 7 minor, 2 note | 12143eed | `101e38b4`, `e4df227e`, `f38e43d5` |
| `160/1710` | `ccclose`'s launched-work check | **3 MAJOR**, 8 moderate, 7 minor | d9f1ef83 | `c80bdbde`, `c014241c`, `84073794` |

The pass queued as `160/1930` is recorded on `160/2130`, and `160/1510` on
`160/2100`: each brief's own open pointer.

## The MAJORs

- `160/1710`: `ccclose` runs git in folders a transcript names (`LW1`; its trigger
  is withheld on purpose); it misses commands the harness moved to the background
  (`LW2`); it takes any piece of a command's text as proof a launch ended (`LW7b`).
- `160/1600`: some PDFs never reach the metadata reader (`DR1`), a name removed by a
  later save is missed (`DR2`), and some zip parts unpack without limit (`DR3`).
- `160/1640`: the ipv4 skip lets real addresses pass in silence (`UA1`), and twelve
  gate tests never run (`UA4`).
- `160/2240`: an older `ccarchive` writes the store back in plain text (`EAR1`), and a
  run deletes a plain copy beside a damaged encrypted one (`EAR2`).
- `160/2160`: `sessionguard` can let through a command it had refused (`KN1`).
- `160/2170`: a password-named key in JSON can be vouched for (`VV1`).
- `160/1860`: a zero count does not mean the tree was read (`WP1`).
- `160/2020`: WhatsApp group senders are merged (`WZ1`).
- `160/2140`: `attribscan` clears a claim on nearby text about something else (`AQ1`).
- `160/1930`: a delta with a start and no end still passes (`FQ1`).
- `430/010`: the paused line the rule promises is never written (`RPA1`).

## Owed

- The principal's rulings on each item. He has since answered atelier queue run
  `79165f65` directly that the plain faults may all be fixed, serious first.
- `320/1250`: several passes pushed security findings before he could rule on where
  they go.
