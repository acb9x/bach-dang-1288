# State: Đêm Bạch Đằng 1288

Read this first in every new session, after loading the cinecode skill (Claude Code: the Skill tool, never a plain read of SKILL.md), then `python3 KIT/scripts/init_film.py . --update-tools` silently; update "Now" before ending every turn. Keep it short.
Kit: /home/antigravity/sarpstar/cinecode
Method: this chat coordinates and builds what it holds the context for; a fresh helper takes only an independent part beside it (sound, narration takes, research, the independent viewer) or a long film's chapter, briefed from files (`/home/antigravity/sarpstar/cinecode/references/context-protocol.md`).

## Resume here
<!-- Updated at every gate and before every handoff. A new chat starts with "STATE.md'den devam et" / "Continue from STATE.md". -->
- **Phase:** 3 Script (STOP — waiting for user OK on SCRIPT.md + Thesis line + Pace)
- **Pace:** pending (asked right now with Step 3 script gate)
- **Approved gates:** Step 1 Interview, Step 2 Roadmap
- **Open notes:** none (notes/round-N.md)
- **Next action:** Wait for user approval of SCRIPT.md (v2, 160/160 words, cold-read fixed), thesis wording pick, and Pace (through vs steps); then generate validated shots.json and start Step 4 Style frame.
- **Budget so far:** ~0.18 of the Balanced ceiling (~7%)

## Now
- **Step:** 3 Script
- **Gate:** waiting for user OK on SCRIPT.md + thesis wording + Pace
- **Next step:** Lock SCRIPT.md, write & validate shots.json, proceed to Step 4 Style Frame
- **Waiting for:** user
- **Profile:** balanced
- **Purpose:** cinematic (`/home/antigravity/sarpstar/cinecode/references/purpose-cinematic.md`)
- **Format:** 120 s (2 min), 16:9 (1920x1080), 24 fps
- **Medium:** 3D `three.js` + Dark Cartography + Regraded Archive Plates (Colab T4 GPU via `acb9x/bach-dang-1288`)
- **Look:** Bản D — Dark maritime documentary (`@sarpstar` / LEMMiNO style; measured `research/direction/direction.json`)
- **Finishing:** none <!-- off by default; chosen at the style frame -->
- **Music:** own: user will provide track later (user)
- **Type:** pending step 4b (base candidate: EB Garamond + IBM Plex Mono + Be Vietnam Pro)
- **Subtitles:** off
- **Last output:** SCRIPT.md (v2, 160/160 words, cold-read audited in review/script-cold.md)
- **Disk free at last check:** 85 GB, 2026-12-20

## Running jobs
| Job | Command (short) | PID | Status file | Log | Started |
|---|---|---|---|---|---|

## Gates
| Step | Gate | Result | Date | Note |
|---|---|---|---|---|
| 1 | interview answered / defaults accepted | PASS | 2026-12-20 | Bản D (@sarpstar), 2 min 16:9, VN VO, under-pressure, Colab T4 via GitHub |
| 2 | roadmap approved | PASS | 2026-12-20 | Approved by user; 16 shots, 4 chapters, verified research/facts.md |
| 3 | script and text approved | waiting | 2026-12-20 | v2 160/160 words, 0 dashes/tells, cold-read gaps fixed |
| 4 | style frame approved, finishing chosen | | | |
| 4b | type pairing picked | | | |
| 5 | animatic approved | | | |
| 6a | draft cut approved | | | |
| 6 | final delivered | | | |

## Decisions
| Date | Decision | Why | Who |
|---|---|---|---|
| 2026-12-20 | Film mode + Cinematic + Own music later | Long/multi-chapter historical documentary with archive research | user |
| 2026-12-20 | Idea: Đêm Bạch Đằng 1288 (~2 min, 16:9) | Hot YouTube Vietnam history keyword + strong tide countdown arc | user (★) |
| 2026-12-20 | Style: Bản D (@sarpstar dark documentary) + Colab T4 GPU | Matches creator's LEMMiNO-style dark maritime documentary + GPU unlocks three.js | user (★) |
| 2026-12-20 | Voice: VN documentary narration · Sound: under-pressure | Muffled river pressure broken by one crisp war drum at tide drop | user (★) |
| 2026-12-20 | Sync via GitHub `acb9x/bach-dang-1288` -> Colab T4 notebook | 1-click Colab git clone + T4 render | user (★) |

## Notes rounds
Verbatim notes and the per-shot split live in `notes/round-N.md`.

| Round | File | Shots touched | Unchanged | Status |
|---|---|---|---|---|

## Agent tasks
| Task | Calls | Brief (files read) | Output file | Result |
|---|---|---|---|---|

## Budget meter
Ceiling: <Economy / Balanced / Quality> (internal caps: `references/context-protocol.md` §6). Stop and ask at 80%.

| Phase | Share of ceiling | Estimate so far | % of share | Note |
|---|---|---|---|---|
| 1-2 Interview + roadmap | 10% | | | |
| 3 Script | 10% | | | |
| 4 Style frame | 20% | | | |
| 5 Animatic | 15% | | | |
| 6 Render, sound, final | 35% | | | |
| Notes rounds | 10% | | | |
| **Total** | 100% | | | |

## Versions
| Version | File | What changed | Snapshot |
|---|---|---|---|
