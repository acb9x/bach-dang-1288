#!/usr/bin/env python3
"""
Bạch Đằng · 1288 — Complete Cinema Soundtrack & -14 LUFS Master Builder
Builds all 3 stems + final broadcast master (120.00 s, 48 kHz stereo):
  1. audio/sfx-bed.wav     : 'under-pressure' SFX (river bed -> 1.8s silence @ 74.7-76.5s ->
                             war drum @ 76.5s -> 3 timber hull impacts @ S17 -> fire-raft roar @ S18)
  2. audio/music-score.wav : Kevin MacLeod "The Reveal" (CC-BY 3.0), smoothly arranged to 120s,
                             honoring the 1.8s silence @ 74.5-76.7s before the climax turn
  3. audio/vo-final.flac   : 23 shot-synced Vietnamese Charon (close/room) narration lines
  4. audio/mix-master.wav  : Sidechain-ducked 3-stem mix mastered via tools/master_audio.py (-14 LUFS / -1 dBTP)
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SND = ROOT / "assets" / "sound"
MUS = ROOT / "assets" / "music" / "wikimedia-64757090-the-reveal-isrc-usuan1100047-mp3.mp3"
OUT_SFX = ROOT / "audio" / "sfx-bed.wav"
OUT_MUS = ROOT / "audio" / "music-score.wav"
OUT_MIX = ROOT / "audio" / "mix-raw.wav"
OUT_MASTER = ROOT / "audio" / "mix-master.wav"


def run(cmd):
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print("CMD FAILED:", " ".join(str(c) for c in cmd), file=sys.stderr)
        print(res.stdout, file=sys.stderr)
        print(res.stderr, file=sys.stderr)
        sys.exit(res.returncode)
    return res


def build_sfx_bed():
    underwater = SND / "openverse-00f4549f-7eff-4ff5-9975-516491615a34-underwater-small-river-mp3.mp3"
    stream = SND / "openverse-2f3841b4-a0a0-4b5d-8a6b-04f4050d6db6-stream-wav.mp3"
    taiko = SND / "openverse-13be9211-558f-4e86-9401-1cb809e0dfe8-taiko-drum-001-wav.mp3"
    fire_crackle = SND / "openverse-914bb44e-4396-42e3-b369-b8d5ac5b793c-fire-crackles.mp3"
    fire_swoosh = SND / "openverse-4d666aac-98a1-4a74-b098-848b296c3d2c-fire-effects-swooshes-bursts-evolving.mp3"
    wood0 = SND / "impact-impactWood_heavy_000.wav"
    wood1 = SND / "impact-impactWood_heavy_001.wav"
    wood2 = SND / "impact-impactWood_heavy_002.wav"

    for p in (underwater, stream, taiko, fire_crackle, fire_swoosh, wood0, wood1, wood2):
        if not p.exists():
            raise FileNotFoundError(f"Missing sound asset: {p}")

    fc = (
        # [0] Underwater heavy pressure bed: 0..74.65s (low-passed 420Hz, drops cleanly into 1.8s silence)
        "[0:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:74.65,asetpts=PTS-STARTPTS,"
        "highpass=f=45,lowpass=f=420,"
        "afade=t=in:st=0:d=1.0,afade=t=out:st=74.2:d=0.45,volume=0.68,apad=whole_dur=120[uwater];"

        # [1] Surface stream pre-turn (soft hook + riverbed undertone, silent during 74.65..76.5s)
        "[1:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:74.60,asetpts=PTS-STARTPTS,"
        "highpass=f=180,lowpass=f=1400,"
        "afade=t=in:st=0:d=0.8,afade=t=out:st=74.15:d=0.45,"
        "volume='if(lt(t,6),0.44,if(between(t,46,54),0.32,0.22))':eval=frame,apad=whole_dur=120[stream_pre];"

        # [1] Surface stream post-turn (76.55..120s: rushes unfiltered during battle S16-S18, calms to dawn)
        "[1:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:43.45,asetpts=PTS-STARTPTS,"
        "highpass=f=120,lowpass=f=4200,"
        "afade=t=in:st=0:d=0.35,afade=t=out:st=41.2:d=2.2,"
        "volume='if(lt(t,17),0.54,if(lt(t,31),0.34,0.26))':eval=frame,"
        "adelay=76550|76550,apad=whole_dur=120[stream_post];"

        # [2] HERO WAR DRUM HIT at exact 76.50s (frame 1836 = S16 turn right after 1.8s silence!)
        "[2:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:4.0,asetpts=PTS-STARTPTS,"
        "lowshelf=g=3:f=95,volume=0.72,adelay=76500|76500,apad=whole_dur=120[drum];"

        # [3] Fire crackles (78.0..98.0s: rises in S16, crests in S18 fire-raft, fades out in S19-S20)
        "[3:a]aresample=48000,aformat=channel_layouts=stereo,atrim=2:22.0,asetpts=PTS-STARTPTS,"
        "highpass=f=220,afade=t=in:st=0:d=2.4,afade=t=out:st=15.0:d=5.0,"
        "volume='if(between(t,7.5,14.5),0.58,0.30)':eval=frame,"
        "adelay=78000|78000,apad=whole_dur=120[fire];"

        # [4] Fire-raft ignition swoosh burst at 86.10s (S18 climax entry)
        "[4:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:5.5,asetpts=PTS-STARTPTS,"
        "highpass=f=85,afade=t=in:st=0:d=0.15,afade=t=out:st=4.2:d=1.2,"
        "volume=0.45,adelay=86100|86100,apad=whole_dur=120[swoosh];"

        # [5] Muffled submerged stake knock at 47.8s (S10 riverbed planting)
        "[5:a]aresample=48000,aformat=channel_layouts=stereo,lowpass=f=450,volume=0.38,"
        "adelay=47800|47800,apad=whole_dur=120[wood_sub];"

        # [5,6,7] Heavy wooden hull impacts on lim-wood stakes during S17 (82.2s, 83.3s, 84.6s)
        "[5:a]aresample=48000,aformat=channel_layouts=stereo,asetrate=48000*0.86,aresample=48000,volume=0.58,"
        "adelay=82200|82200,apad=whole_dur=120[w1];"
        "[6:a]aresample=48000,aformat=channel_layouts=stereo,asetrate=48000*0.92,aresample=48000,volume=0.52,"
        "adelay=83300|83300,apad=whole_dur=120[w2];"
        "[7:a]aresample=48000,aformat=channel_layouts=stereo,asetrate=48000*0.78,aresample=48000,volume=0.62,"
        "adelay=84600|84600,apad=whole_dur=120[w3];"

        "[uwater][stream_pre][stream_post][drum][fire][swoosh][wood_sub][w1][w2][w3]"
        "amix=inputs=10:duration=first:normalize=0,"
        "atrim=0:120.0,alimiter=limit=0.72:attack=4:release=70[out]"
    )

    OUT_SFX.parent.mkdir(parents=True, exist_ok=True)
    run([
        "ffmpeg", "-y", "-loglevel", "error",
        "-stream_loop", "-1", "-i", str(underwater),
        "-stream_loop", "-1", "-i", str(stream),
        "-i", str(taiko),
        "-i", str(fire_crackle),
        "-i", str(fire_swoosh),
        "-i", str(wood0),
        "-i", str(wood1),
        "-i", str(wood2),
        "-filter_complex", fc,
        "-map", "[out]",
        "-ar", "48000", "-ac", "2", "-c:a", "pcm_s24le",
        str(OUT_SFX),
    ])
    print(f"Built {OUT_SFX} ({OUT_SFX.stat().st_size / 1e6:.2f} MB)")


def build_music_score():
    if not MUS.exists():
        print("No music asset found; skipping music score.")
        return None
    # Arrange 54.7s active Kevin MacLeod "The Reveal" cleanly across 120s using separate inputs:
    # - Part 1A (0.0..48.0s): 0.65..48.65s fading in smoothly & fading out 44.0..48.0s
    # - Part 1B (44.0..74.5s): 16.0..46.5s fading in 44.0..48.0s (4s overlap!) and dropping cleanly at 73.6..74.5s
    # - Silence (74.5..76.8s): 100% silent to honor the 1.8s breathless stillness + crisp war drum transient!
    # - Part 2  (76.8..119.5s): 12.6..55.3s entering warmly after drum hit, cresting in climax, fading at 116.8..119.5s
    fc = (
        "[0:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0.65:48.65,asetpts=PTS-STARTPTS,"
        "afade=t=in:st=0:d=1.0,afade=t=out:st=44.0:d=4.0,apad=whole_dur=120[p1a];"
        "[1:a]aresample=48000,aformat=channel_layouts=stereo,atrim=16.0:46.5,asetpts=PTS-STARTPTS,"
        "afade=t=in:st=0:d=4.0,afade=t=out:st=29.6:d=0.9,adelay=44000|44000,apad=whole_dur=120[p1b];"
        "[2:a]aresample=48000,aformat=channel_layouts=stereo,atrim=12.6:55.3,asetpts=PTS-STARTPTS,"
        "afade=t=in:st=0:d=0.8,afade=t=out:st=39.8:d=2.9,"
        "volume='if(lt(t,17),1.15,if(lt(t,28),0.95,0.82))':eval=frame,"
        "adelay=76800|76800,apad=whole_dur=120[act3];"
        "[p1a][p1b][act3]amix=inputs=3:duration=first:normalize=0,"
        "highpass=f=35,equalizer=f=2400:t=q:w=0.9:g=-2.5,atrim=0:120.0[out]"
    )
    run([
        "ffmpeg", "-y", "-loglevel", "error",
        "-i", str(MUS),
        "-i", str(MUS),
        "-i", str(MUS),
        "-filter_complex", fc,
        "-map", "[out]",
        "-ar", "48000", "-ac", "2", "-c:a", "pcm_s24le",
        str(OUT_MUS),
    ])
    print(f"Built {OUT_MUS} ({OUT_MUS.stat().st_size / 1e6:.2f} MB)")
    return OUT_MUS


def mix_and_master():
    vo_candidates = [ROOT / "audio" / "vo-final.flac", ROOT / "audio" / "vo-final.wav"]
    vo = next((p for p in vo_candidates if p.exists()), None)
    mus = OUT_MUS if OUT_MUS.exists() else None

    if not vo and not mus:
        run([
            "python3", str(ROOT / "tools" / "master_audio.py"),
            str(OUT_SFX), str(OUT_MASTER),
            "--I", "-14", "--TP", "-1.0", "--LRA", "18", "--limit"
        ])
        print(f"Mastered standalone SFX preview -> {OUT_MASTER}")
        return

    inputs = ["-i", str(OUT_SFX)]
    idx_sfx = 0
    idx_mus = None
    idx_vo = None
    next_idx = 1

    if mus:
        inputs += ["-i", str(mus)]
        idx_mus = next_idx
        next_idx += 1
    if vo:
        inputs += ["-i", str(vo)]
        idx_vo = next_idx
        next_idx += 1

    if vo and mus:
        # Broadcast documentary 3-stem mix:
        # Voice leads clearly (+8 to +12 dB above bed), music & SFX duck smoothly underneath via sidechain!
        fc = (
            f"[{idx_vo}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:120,apad=whole_dur=120,"
            "highpass=f=80,equalizer=f=2900:t=q:w=1.0:g=1.8,volume=1.55,asplit=3[vo_out][vk_m][vk_s];"
            f"[{idx_mus}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:120,apad=whole_dur=120,"
            "volume=0.34[mus_pre];"
            "[mus_pre][vk_m]sidechaincompress=threshold=0.015:ratio=4.5:attack=35:release=580:makeup=1[mus_duck];"
            f"[{idx_sfx}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:120,apad=whole_dur=120,"
            "volume=0.58[sfx_pre];"
            "[sfx_pre][vk_s]sidechaincompress=threshold=0.025:ratio=2.4:attack=30:release=450:makeup=1[sfx_duck];"
            "[vo_out][mus_duck][sfx_duck]amix=inputs=3:duration=first:normalize=0,"
            "atrim=0:120.0,alimiter=limit=0.84:attack=4:release=60[out]"
        )
    elif vo:
        fc = (
            f"[{idx_vo}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:120,apad=whole_dur=120,"
            "highpass=f=80,volume=1.55,asplit=2[vo_out][vk_s];"
            f"[{idx_sfx}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:120,apad=whole_dur=120,"
            "volume=0.58[sfx_pre];"
            "[sfx_pre][vk_s]sidechaincompress=threshold=0.025:ratio=2.5:attack=30:release=450:makeup=1[sfx_duck];"
            "[vo_out][sfx_duck]amix=inputs=2:duration=first:normalize=0,atrim=0:120.0,alimiter=limit=0.84[out]"
        )
    else:
        fc = (
            f"[{idx_sfx}:a]volume=0.65[sfx];[{idx_mus}:a]volume=0.40[mus];"
            "[sfx][mus]amix=inputs=2:duration=first:normalize=0,atrim=0:120.0,alimiter=limit=0.84[out]"
        )

    run([
        "ffmpeg", "-y", "-loglevel", "error",
        *inputs,
        "-filter_complex", fc,
        "-map", "[out]",
        "-ar", "48000", "-ac", "2", "-c:a", "pcm_s24le",
        str(OUT_MIX),
    ])
    run([
        "python3", str(ROOT / "tools" / "master_audio.py"),
        str(OUT_MIX), str(OUT_MASTER),
        "--I", "-14", "--TP", "-1.0", "--LRA", "16", "--limit"
    ])
    print(f"Built & mastered full cinema mix -> {OUT_MASTER}")


if __name__ == "__main__":
    build_sfx_bed()
    build_music_score()
    mix_and_master()
