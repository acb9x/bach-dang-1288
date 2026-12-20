# State: Bạch Đằng · 1288

Read this first in every new session, after loading the cinecode skill (Claude Code: the Skill tool, never a plain read of SKILL.md), then `python3 KIT/scripts/init_film.py . --update-tools` silently; update "Now" before ending every turn. Keep it short.
Kit: /home/antigravity/sarpstar/cinecode
Method: this chat coordinates and builds what it holds the context for; a fresh helper takes only an independent part beside it (sound, narration takes, research, the independent viewer) or a long film's chapter, briefed from files (`/home/antigravity/sarpstar/cinecode/references/context-protocol.md`).

## Resume here
<!-- Updated at every gate and before every handoff. A new chat starts with "STATE.md'den devam et" / "Continue from STATE.md". -->
- **Phase:** 5 Animatic & Sound (STOPPED under `Pace: through` ONLY for mandatory human-ear picks: Voice + Music)
- **Pace:** through (auto-selected ★ for Step 4 Style Frame, Step 4b Type, Step 5 Animatic; pausing only for voice & music picks before final Colab T4 render)
- **Approved gates:** Step 1 Interview, Step 2 Roadmap, Step 3 Script & `shots.json` (locked), Step 4 Style Frame (`review/style-v3.png`, auto-★), Step 4b Type (`EB Garamond + IBM Plex Mono + Be Vietnam Pro`, auto-★)
- **Open notes:** none
- **Next action:** Get user's mandatory human-ear choices on (1) Vietnamese Voice (connect `GEMINI_API_KEY` for 2–3 audition takes, upload own recording, or render draft with subtitles first), (2) Music (upload own track or audition CC tracks), and (3) optional Finishing toggles (currently `off` default). Then lock audio mix (`-14 LUFS`), push to GitHub, and render 1080p MP4 on Google Colab T4!
- **Budget so far:** ~0.40 of the Balanced ceiling

## Now
- **Step:** 5 Animatic & Sound (waiting for mandatory Voice & Music picks)
- **Gate:** Voice & Music human-ear picks before Step 6 Colab T4 render
- **Next step:** Audition/ingest Voice + Music -> rebuild `audio/mix-master.wav` (`-14 LUFS`) -> sync to GitHub -> render on Google Colab T4 -> QC & deliver
- **Waiting for:** user (voice & music pick)
- **Profile:** balanced
- **Purpose:** cinematic (`/home/antigravity/sarpstar/cinecode/references/purpose-cinematic.md`)
- **Format:** 120 s (2 min), 16:9 (1920x1080), 24 fps, 2880 frames, 23 shots
- **Medium:** Hybrid WebGL2 3D Nocturnal River Shader + Dark Nautical Cartography + Regraded Public Archives (`engine/film.html`, bit-exact deterministic; Google Colab T4 GPU via `acb9x/bach-dang-1288`)
- **Look:** Bản D — Dark maritime documentary (`bach-dang-night` in `engine/looks.mjs`, 5/5 `direction.py compare` MATCH)
- **Finishing:** none (default off; user can enable `print tone`, `gate weave` before final Colab render)
- **Music:** own: user will provide track later (or request CC audition)
- **Type:** EB Garamond (display/quotes) + IBM Plex Mono (telemetry/labels) + Be Vietnam Pro (optional subs), local OFL-1.1 woff2
- **Subtitles:** optional (`?subs=1` toggle in `engine/film.html` and `render_colab_t4.ipynb`)
- **Last output:** `engine/film.html` (deterministic PASS), `review/style-v3.png` (1080p, 5/5 MATCH), `review/key-stills.jpg` (23 shots), `audio/build_sfx.py` (`audio/sfx-bed.wav` with 1.8 s silence at `74.7–76.5 s` + war drum at `76.5 s`), `renders/animatic-v1.mp4`, updated `render_colab_t4.ipynb`
- **Disk free at last check:** 85 GB, 2026-12-20

## Running jobs
| Job | Command (short) | PID | Status file | Log | Started |
|---|---|---|---|---|---|

## Gates
| Step | Gate | Result | Date | Note |
|---|---|---|---|---|
| 1 | interview answered / defaults accepted | PASS | 2026-12-20 | Bản D (@sarpstar), 2 min 16:9, VN VO, under-pressure, Colab T4 via GitHub |
| 2 | roadmap approved | PASS | 2026-12-20 | Approved by user; verified `research/facts.md` + museum archives |
| 3 | script and text approved | PASS | 2026-12-20 | Locked v2 `SCRIPT.md` (160/160 words), Thesis A ★, `Pace: through`; 23-shot `shots.json` 0 errors/0 warnings |
| 4 | style frame approved, finishing chosen | PASS (★ through) | 2026-12-20 | `review/style-v3.png` (S16 climax) 5/5 `direction.py` MATCH, deterministic PASS, finishing default off |
| 4b | type pairing picked | PASS (★ through) | 2026-12-20 | `EB Garamond` + `IBM Plex Mono` + `Be Vietnam Pro` (local OFL-1.1 Vietnamese subsets) |
| 5 | animatic & sound | waiting (voice/music) | 2026-12-20 | 23 key stills, `animatic-v1.mp4`, & `sfx-bed.wav` ready; paused for mandatory human-ear Voice & Music picks |
| 6a | draft cut approved | | | Ready for 1-click Colab T4 GPU render |
| 6 | final delivered | | | |

## Decisions
| Date | Decision | Why | Who |
|---|---|---|---|
| 2026-12-20 | Film mode + Cinematic + Own music later | Long/multi-chapter historical documentary with archive research | user |
| 2026-12-20 | Title: `BẠCH ĐẰNG · 1288`, Thesis A ★ (`Gỗ lim vót nhọn, chờ con nước.`) | Resolved night/day contradiction; matches Yên Giang archaeology | user (★) |
| 2026-12-20 | `Pace: through` | Auto-select ★ for style frame, type, animatic; pause only for mandatory human-ear voice & music picks | user |
| 2026-12-20 | Hybrid WebGL2 + Canvas2D engine (`engine/film.html`) | Bit-exact deterministic, works fast on Colab T4 GPU with zero external CDN dependencies | agent (★) |
| 2026-12-20 | Sync via GitHub `acb9x/bach-dang-1288` -> `render_colab_t4.ipynb` | 1-click Colab git clone + T4 render + `-14 LUFS` audio mux | user (★) |

## Notes rounds
Verbatim notes and the per-shot split live in `notes/round-N.md`.

| Round | File | Shots touched | Unchanged | Status |
|---|---|---|---|---|

## Agent tasks
| Task | Calls | Brief (files read) | Output file | Result |
|---|---|---|---|---|
| Cold Script Reviewer | 1 | `SCRIPT.md`, `ROADMAP.md`, `research/facts.md` | `review/script-cold.md` | Caught 4 red items -> all fixed in v2 |

## Versions
| Version | File | What changed | Snapshot |
|---|---|---|---|
| style-v1 | `review/style-v1.png` | First 23-shot build | local |
| style-v2 | `review/style-v2.png` | Organic karst ridges, feathered museum photos, unified S15 panel, fixed S21 seam, bit-exact font preload determinism | local |
| style-v3 | `review/style-v3.png` | Waterline clipping & submerged reflections on all stakes, deeper nocturnal contrast (5/5 `direction.py` MATCH) | pending git push |
