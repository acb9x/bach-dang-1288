#!/usr/bin/env python3
"""
Bạch Đằng · 1288 — Deterministic Soundscape & Mix Builder ('under-pressure')
Builds audio/sfx-bed.wav (120.00 s, 48 kHz stereo) from CC0/CC-BY assets/sound/*:
  - 00:00.0–01:14.7 : Muffled submerged river pressure + soft current + wooden stake knocks
  - 01:14.7–01:16.5 : 1.8 s SCRIPTED SILENCE right before the tide drops onto the stakes
  - 01:16.5 (S16)   : Single crisp war drum hit (TAIKO DRUM 001) breaking the silence
  - 01:21.5 (S17)   : Heavy wooden hull impacts on lim-wood stakes (3 staggered timber cracks)
  - 01:26.0 (S18)   : Blazing fire-raft swoosh burst + roaring fire crackle
  - 01:32.0–02:00.0 : Receding flames -> calm dawn estuary -> fade to silence

If audio/vo-final.wav and/or audio/music-final.wav exist, mixes them with
voice-priority ducking and runs tools/master_audio.py to -14 LUFS -> audio/mix-master.wav.
"""
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SND = ROOT / "assets" / "sound"
OUT_SFX = ROOT / "audio" / "sfx-bed.wav"
OUT_MIX = ROOT / "audio" / "mix-raw.wav"
OUT_MASTER = ROOT / "audio" / "mix-master.wav"
DUR = 120.0


def run(cmd):
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print("CMD FAILED:", " ".join(str(c) for c in cmd), file=sys.stderr)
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

    # Filter graph: exact 120.00s, 48kHz stereo, scripted 1.8s silence at 74.7..76.5s, drum hit at 76.5s!
    fc = (
        # [0] Underwater heavy pressure bed: 0..74.7s (low-passed 420Hz, fades out cleanly at 74.3..74.7s)
        "[0:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:74.7,asetpts=PTS-STARTPTS,"
        "highpass=f=45,lowpass=f=420,"
        "afade=t=in:st=0:d=1.0,afade=t=out:st=74.25:d=0.45,volume=0.72,apad=whole_dur=120[uwater];"

        # [1] Surface stream pre-turn (soft hook + riverbed undertone, muted cleanly during 74.7..76.5s silence)
        "[1:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:74.65,asetpts=PTS-STARTPTS,"
        "highpass=f=180,lowpass=f=1400,"
        "afade=t=in:st=0:d=0.8,afade=t=out:st=74.2:d=0.45,"
        "volume='if(lt(t,6),0.48,if(between(t,46,54),0.36,0.26))':eval=frame,apad=whole_dur=120[stream_pre];"

        # [1] Surface stream post-turn (76.55..120s: rushes unfiltered during battle S16-S18, calms gently to dawn S21-S23)
        "[1:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:43.45,asetpts=PTS-STARTPTS,"
        "highpass=f=120,lowpass=f=4200,"
        "afade=t=in:st=0:d=0.4,afade=t=out:st=41.2:d=2.2,"
        "volume='if(lt(t,17),0.56,if(lt(t,31),0.38,0.32))':eval=frame,"
        "adelay=76550|76550,apad=whole_dur=120[stream_post];"

        # [2] HERO WAR DRUM HIT at exact 76.50s (frame 1836 = S16 turn right after 1.8s silence!)
        "[2:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:4.0,asetpts=PTS-STARTPTS,"
        "lowshelf=g=3:f=95,volume=0.58,adelay=76500|76500,apad=whole_dur=120[drum];"

        # [3] Fire crackles (78.0..98.0s: rises in S16, roars in S18 fire-raft, fades out in S19-S20)
        "[3:a]aresample=48000,aformat=channel_layouts=stereo,atrim=2:22.0,asetpts=PTS-STARTPTS,"
        "highpass=f=220,afade=t=in:st=0:d=2.4,afade=t=out:st=15.0:d=5.0,"
        "volume='if(between(t,7.5,14.5),0.58,0.32)':eval=frame,"
        "adelay=78000|78000,apad=whole_dur=120[fire];"

        # [4] Fire-raft ignition swoosh burst at 86.10s (S18 climax entry)
        "[4:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:5.5,asetpts=PTS-STARTPTS,"
        "highpass=f=85,afade=t=in:st=0:d=0.15,afade=t=out:st=4.2:d=1.2,"
        "volume=0.42,adelay=86100|86100,apad=whole_dur=120[swoosh];"

        # [5] Muffled submerged stake knock at 47.8s (S10 riverbed planting)
        "[5:a]aresample=48000,aformat=channel_layouts=stereo,lowpass=f=450,volume=0.38,"
        "adelay=47800|47800,apad=whole_dur=120[wood_sub];"

        # [5,6,7] Heavy wooden hull impacts on lim-wood stakes during S17 (82.2s, 83.3s, 84.6s)
        "[5:a]aresample=48000,aformat=channel_layouts=stereo,asetrate=48000*0.86,aresample=48000,volume=0.52,"
        "adelay=82200|82200,apad=whole_dur=120[w1];"
        "[6:a]aresample=48000,aformat=channel_layouts=stereo,asetrate=48000*0.92,aresample=48000,volume=0.48,"
        "adelay=83300|83300,apad=whole_dur=120[w2];"
        "[7:a]aresample=48000,aformat=channel_layouts=stereo,asetrate=48000*0.78,aresample=48000,volume=0.55,"
        "adelay=84600|84600,apad=whole_dur=120[w3];"

        # Mix all 10 stems without automatic attenuation (normalize=0), trim exact 120.00s, smooth peak control
        "[uwater][stream_pre][stream_post][drum][fire][swoosh][wood_sub][w1][w2][w3]"
        "amix=inputs=10:duration=first:normalize=0,"
        "atrim=0:120.0,alimiter=limit=0.62:attack=4:release=70[out]"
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


def maybe_master_full_mix():
    vo = ROOT / "audio" / "vo-final.wav"
    music = ROOT / "audio" / "music-final.wav"
    if not vo.exists() and not music.exists():
        # Master standalone SFX bed for animatic / preview readiness
        run([
            "python3", str(ROOT / "tools" / "master_audio.py"),
            str(OUT_SFX), str(OUT_MASTER),
            "--I", "-14", "--TP", "-1.0", "--LRA", "18", "--limit"
        ])
        print(f"Mastered standalone SFX preview -> {OUT_MASTER}")
        return

    inputs = ["-i", str(OUT_SFX)]
    parts = ["[0:a]volume=0.72[sfx]"]
    mix_tags = ["[sfx]"]
    idx = 1
    if music.exists():
        inputs += ["-i", str(music)]
        # Respect the 1.8s silence at 74.7..76.5s on music too!
        parts.append(
            f"[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:120,apad=whole_dur=120,"
            "volume='if(between(t,74.7,76.5),0,0.28)':eval=frame[mus]"
        )
        mix_tags.append("[mus]")
        idx += 1
    if vo.exists():
        inputs += ["-i", str(vo)]
        parts.append(f"[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:120,apad=whole_dur=120,volume=1.0[vo]")
        mix_tags.append("[vo]")
        idx += 1

    fc = ";".join(parts) + ";" + "".join(mix_tags) + f"amix=inputs={len(mix_tags)}:duration=first:normalize=0,atrim=0:120.0[out]"
    run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", fc, "-map", "[out]", "-ar", "48000", "-ac", "2", "-c:a", "pcm_s24le", str(OUT_MIX)])
    run([
        "python3", str(ROOT / "tools" / "master_audio.py"),
        str(OUT_MIX), str(OUT_MASTER),
        "--I", "-14", "--TP", "-1.0"
    ])
    print(f"Built & mastered full mix -> {OUT_MASTER}")


if __name__ == "__main__":
    build_sfx_bed()
    maybe_master_full_mix()
