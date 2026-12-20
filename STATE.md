# State: Bạch Đằng · 1288

Read this first in every new session, after loading the cinecode skill (Claude Code: the Skill tool, never a plain read of SKILL.md), then `python3 KIT/scripts/init_film.py . --update-tools` silently; update "Now" before ending every turn. Keep it short.
Kit: /home/antigravity/sarpstar/cinecode
Method: this chat coordinates and builds what it holds the context for; a fresh helper takes only an independent part beside it (sound, narration takes, research, the independent viewer) or a long film's chapter, briefed from files (`/home/antigravity/sarpstar/cinecode/references/context-protocol.md`).

## Resume here
<!-- Updated at every gate and before every handoff. A new chat starts with "STATE.md'den devam et" / "Continue from STATE.md". -->
- **Phase:** 6 Render & Final Delivery (Audio master `-14 LUFS` & 23-shot deterministic WebGL2 engine synced to GitHub `acb9x/bach-dang-1288` for 1-click Google Colab NVIDIA T4 1080p render!)
- **Pace:** through (all gates passed; voice & music chosen by user by ear)
- **Approved gates:** Step 1 Interview, Step 2 Roadmap, Step 3 Script & `shots.json`, Step 4 Style Frame (`style-v3.png`), Step 4b Type, Step 5 Animatic + Voice (`Charon`, `close/room`) + Music (`The Reveal` — Kevin MacLeod, CC-BY 3.0)
- **Open notes:** none
- **Next action:** User listens to full 120s soundtrack master on headphones + phone speaker and clicks 1-click Google Colab T4 notebook (`render_colab_t4.ipynb`) to render `Bach-Dang-1288.mp4` (`1920x1080`, 24 fps, `-14 LUFS`, 256k AAC). Apply any user notes round on specific shots or audio tweaks if requested.
- **Budget so far:** ~0.58 of the Balanced ceiling

## Now
- **Step:** 6 Final Render (Colab T4 ready)
- **Gate:** User listening check & 1-click Colab T4 GPU render (`Bach-Dang-1288.mp4`)
- **Next step:** Run `render_colab_t4.ipynb` on Colab T4 GPU (or adjust any shot/sound note from user)
- **Waiting for:** user (listen check & Colab render)
- **Profile:** balanced
- **Purpose:** cinematic (`/home/antigravity/sarpstar/cinecode/references/purpose-cinematic.md`)
- **Format:** 120 s (2 min), 16:9 (1920x1080), 24 fps, 2880 frames, 23 shots
- **Medium:** Hybrid WebGL2 3D Nocturnal River Shader + Dark Nautical Cartography + Regraded Public Archives (`engine/film.html`, bit-exact deterministic)
- **Look:** Bản D — Dark maritime documentary (`bach-dang-night`, 5/5 `direction.py compare` MATCH)
- **Finishing:** none (default off; toggleable in Colab notebook: `PRINT_TONE`, `GATE_WEAVE_PX`, `SUBTITLES`)
- **Voice:** Gemini TTS `Charon` (23 lines, `close/room` via `voice_treat.py`, lossless `audio/vo-final.flac`)
- **Music:** Kevin MacLeod — *The Reveal* (CC-BY 3.0, Wikimedia Commons, sidechain-ducked, silent at `74.5–76.8 s`)
- **Sound Identity:** *Dưới áp lực con nước* (`under-pressure`, 1.8 s silence at `74.7–76.5 s`, crisp war drum at `76.5 s`, wood impacts at `S17`, fire-raft roar at `S18`)
- **Type:** EB Garamond + IBM Plex Mono + Be Vietnam Pro (local OFL-1.1 Vietnamese subsets)
- **Subtitles:** off by default (`SUBTITLES = False` in Colab; 1-click toggleable)
- **Last output:** `audio/vo-final.flac`, `audio/mix-master.wav` (`-14 LUFS`), `renders/animatic-v2.mp4`, `Bach-Dang-1288-credits.txt`, synced `render_colab_t4.ipynb` on `acb9x/bach-dang-1288`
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
| 4b | type pairing picked | PASS (★ through) | 2026-12-20 | `EB Garamond` + `IBM Plex Mono` + `Be Vietnam Pro` (local OFL-1.1) |
| 5 | animatic, voice & music approved | PASS | 2026-12-20 | User picked Voice 1 (`Charon` + `close/room`) & Music 1 (`The Reveal`, Kevin MacLeod CC-BY 3.0); `-14 LUFS` master verified |
| 6a | draft / animatic v2 with full audio | PASS | 2026-12-20 | `renders/animatic-v2.mp4` + full `-14 LUFS` soundtrack preview delivered |
| 6 | final 1080p GPU render | ready on Colab T4 | 2026-12-20 | 1-click `render_colab_t4.ipynb` synced on `acb9x/bach-dang-1288` |

## Decisions
| Date | Decision | Why | Who |
|---|---|---|---|
| 2026-12-20 | Film mode + Cinematic + Bản D (@sarpstar dark documentary) | Prestige YouTube Vietnamese historical documentary | user (★) |
| 2026-12-20 | Title: `BẠCH ĐẰNG · 1288`, Thesis A ★ (`Gỗ lim vót nhọn, chờ con nước.`) | Resolved night/day contradiction; matches Yên Giang archaeology | user (★) |
| 2026-12-20 | `Pace: through` | Auto-select ★ for visual gates; human-ear pick on voice & music | user |
| 2026-12-20 | Voice 1 (`Charon` · `close/room`) + Music 1 (`The Reveal` · Kevin MacLeod) | Auditioned by ear in chat; matches `@sarpstar` dark documentary tone | user (★) |
| 2026-12-20 | Sync lossless `audio/vo-final.flac` + `assets/music/*` + `assets/sound/*` -> Colab T4 | 1-click Google Colab T4 1080p render + `-14 LUFS` master mux | user (★) |
