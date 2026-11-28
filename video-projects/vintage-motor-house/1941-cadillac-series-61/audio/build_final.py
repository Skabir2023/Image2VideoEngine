#!/usr/bin/env python3
"""Mix one film's sound: start + ducked bed + roar, then the voice, to audio/final.wav.

Slots come from sound/kit.json (measured there); this file only names the slice and the
level, as the kit asks. The duck is built from the film's own transcript: the bed sits
lower for every word that is actually spoken, with short ramps so it never pumps.

Run from the film folder (or anywhere):  python3 audio/build_final.py
"""
from __future__ import annotations

import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np

SR = 48000
FILM = Path(__file__).resolve().parent.parent
ENGINE = FILM.parents[2]
SOUND = ENGINE / "sound"

VO_FILE = FILM / "audio" / "paragraph" / "line-01-v120.wav"
OUT = FILM / "audio" / "final.wav"
INFO = FILM / "audio" / "final.json"
TRANSCRIPT = FILM / "audio" / "paragraph" / "transcript.json"

DURATION = 121.0
TAIL = 0.030                 # written after the last sample, as every film here does
LEAD = 0.600                 # voice starts here; the engine catches underneath
TARGET_LUFS = -14.2

# ---- the four slots, from sound/kit.json ----
START_FILE = SOUND / "engines" / "engine-start-idle-rev_nhumphrey_pixabay-33510.mp3"
START_SLICE = (0.10, 2.60)
START_RMS_DB = -20.0

BED_FILE = SOUND / "engines" / "hot-rod-idle-573183.mp3"
BED_SLICE = (0.60, 6.60)
BED_RMS_DB = -29.0
LOOP_XFADE = 0.30
DUCK_DB = -5.0               # further under every spoken word
DUCK_RAMP = 0.18

ROAR_FILE = SOUND / "engines" / "car-engine-roaring-376881.mp3"
ROAR_SLICE = (0.20, 2.20)
ROAR_RMS_DB = -20.0
ROAR_TAIL = 2.00             # placed after the last word


def decode(path: Path, channels: int = 1) -> np.ndarray:
    out = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(path), "-ac", str(channels),
         "-ar", str(SR), "-f", "f32le", "-"],
        capture_output=True, check=True)
    x = np.frombuffer(out.stdout, dtype="<f4").astype(np.float64)
    if channels == 2:
        x = x.reshape(-1, 2)
    return x


def rms_db(x: np.ndarray) -> float:
    return 20 * math.log10(max(math.sqrt(float(np.mean(np.square(x)))), 1e-9))


def level(x: np.ndarray, target_db: float) -> np.ndarray:
    g = 10 ** ((target_db - rms_db(x)) / 20)
    return x * g


def cut(path: Path, a: float, b: float, target_db: float) -> np.ndarray:
    x = decode(path)[int(a * SR):int(b * SR)]
    return level(x, target_db)


def loop_to(x: np.ndarray, seconds: float) -> np.ndarray:
    n = int(seconds * SR)
    if len(x) >= n:
        return x[:n].copy()
    out = np.zeros(n)
    fade = int(LOOP_XFADE * SR)
    win = np.linspace(0, 1, fade)
    pos = 0
    while pos < n:
        seg = x[: min(len(x), n - pos)]
        if pos == 0:
            out[pos: pos + len(seg)] += seg
        else:
            head = seg[:fade]
            out[pos: pos + len(head)] *= (1 - win[:len(head)])
            out[pos: pos + len(head)] += head * win[:len(head)]
            out[pos + len(head): pos + len(seg)] += seg[len(head):]
        pos += len(x) - fade
        if len(x) <= fade:
            break
    return out


def make_duck(words: list[dict], n: int) -> np.ndarray:
    """1.0 where the bed is open, 10^(DUCK_DB/20) under speech, ramped."""
    env = np.ones(n)
    masked = np.ones(n, dtype=bool)
    for w in words:
        a = max(0, int((w["start"] + LEAD - 0.08) * SR))
        b = min(n, int((w["end"] + LEAD + 0.10) * SR))
        masked[a:b] = False
    ramp = max(1, int(DUCK_RAMP * SR))
    # build with a moving average over the mask, so a single word's gap does not open
    k = np.ones(ramp) / ramp
    open_ = np.convolve(masked.astype(float), k, mode="same")
    env = 10 ** ((DUCK_DB * (1.0 - open_)) / 20)
    return env


def main() -> None:
    if not VO_FILE.exists():
        sys.exit(f"no take at {VO_FILE}")

    n = int(DURATION * SR)
    mix = np.zeros(n)
    words = json.loads(TRANSCRIPT.read_text()) if TRANSCRIPT.exists() else []

    # voice
    voice = decode(VO_FILE)
    start = int(LEAD * SR)
    end = min(n, start + len(voice))
    mix[start:end] += voice[: end - start]
    voice_end = start / SR + len(voice) / SR

    # start: the engine catching, alone, before the first word
    st = cut(START_FILE, *START_SLICE, START_RMS_DB)
    st_end = min(n, len(st))
    st = st[:st_end].copy()
    fo = int(0.35 * SR)
    if len(st) > fo:
        st[-fo:] *= np.linspace(1, 0, fo)
    mix[:st_end] += st

    # bed: the running idle, looped, ducked under every word
    bed = loop_to(cut(BED_FILE, *BED_SLICE, BED_RMS_DB), DURATION)
    bed *= make_duck(words, n)
    # the bed opens at 1.5 s and closes over the last 2 s
    fi = int(1.5 * SR)
    bed[:fi] *= np.linspace(0, 1, fi)
    fo = int(2.0 * SR)
    bed[-fo:] *= np.linspace(1, 0, fo)
    mix += bed

    # roar: the closing accent, after the last word
    roar_at = max(voice_end + 0.02, DURATION - ROAR_TAIL - (ROAR_SLICE[1] - ROAR_SLICE[0]))
    roar = cut(ROAR_FILE, *ROAR_SLICE, ROAR_RMS_DB)
    a = int(roar_at * SR)
    b = min(n, a + len(roar))
    seg = roar[: b - a].copy()
    fi = int(0.02 * SR)
    seg[:fi] *= np.linspace(0, 1, fi)
    fo = min(len(seg), int(0.30 * SR))
    seg[-fo:] *= np.linspace(1, 0, fo)
    mix[a:b] += seg

    peak = float(np.max(np.abs(mix)))
    if peak > 0.999:
        mix *= 0.999 / peak

    # two-pass loudnorm: measure the assembled mix, then normalise to the film target.
    # The mix is dynamic (a roar over a quiet idle), so the second pass is the dynamic
    # one; a final trim lands on -14.2 LUFS exactly without breaking the -1 dBTP ceiling.
    prov = FILM / "audio" / "_mix_probe.wav"
    write_stereo(mix, prov)
    m = loudnorm_measure(prov)
    norm = FILM / "audio" / "_mix_norm.wav"
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", str(prov), "-af",
         f"loudnorm=I={TARGET_LUFS}:TP=-1:LRA=11:"
         f"measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
         f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:"
         f"offset={m['target_offset']}:linear=false",
         "-ar", str(SR), "-c:a", "pcm_s16le", str(norm)],
        capture_output=True, check=True)
    final_i = measure_lufs(norm)
    delta = TARGET_LUFS - final_i
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", str(norm), "-af",
         f"volume={delta:.2f}dB,alimiter=limit=0.891:level=disabled",
         "-ar", str(SR), "-c:a", "pcm_s16le", str(OUT)],
        capture_output=True, check=True)
    prov.unlink(missing_ok=True)
    norm.unlink(missing_ok=True)

    info = {
        "file": "audio/final.wav",
        "duration": round(n / SR + TAIL, 3),
        "sample_rate": SR,
        "channels": 2,
        "integrated_lufs": round(measure_lufs(OUT), 2),
        "true_peak_dbtp": round(measure_true_peak(OUT), 2),
        "voice_source": "audio/paragraph/line-01-v120.wav",
        "voice_start": LEAD,
        "voice_end": round(voice_end, 3),
        "roar_start": round(a / SR, 3),
        "slots": {"start": START_FILE.name, "bed": BED_FILE.name, "roar": ROAR_FILE.name},
        "music": False,
        "hit": False,
    }
    INFO.write_text(json.dumps(info, indent=2) + "\n")
    print(f"{OUT.relative_to(ENGINE)}: {info['duration']} s  {info['integrated_lufs']} LUFS  "
          f"{info['true_peak_dbtp']} dBTP  voice ends {voice_end:.2f} s")


def write_stereo(x: np.ndarray, path: Path) -> None:
    stereo = np.repeat(x, 2)
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
         "-c:a", "pcm_s16le", str(path)],
        input=stereo.astype("<f4").tobytes(), check=True)


def loudnorm_measure(path: Path) -> dict:
    out = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", str(path),
         "-af", "loudnorm=I=-14.2:TP=-1:LRA=11:print_format=json", "-f", "null", "-"],
        capture_output=True, text=True, check=True)
    tail = out.stderr[out.stderr.rfind("{"):]
    return json.loads(tail)


def measure_lufs(path: Path) -> float:
    out = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", str(path),
         "-af", "loudnorm=I=-14.2:TP=-1:LRA=11:print_format=json", "-f", "null", "-"],
        capture_output=True, text=True, check=True)
    tail = out.stderr[out.stderr.rfind("{"):]
    return float(json.loads(tail)["input_i"])


def measure_true_peak(path: Path) -> float:
    out = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", str(path),
         "-af", "loudnorm=I=-14.2:TP=-1:LRA=11:print_format=json", "-f", "null", "-"],
        capture_output=True, text=True, check=True)
    tail = out.stderr[out.stderr.rfind("{"):]
    return float(json.loads(tail)["input_tp"])


if __name__ == "__main__":
    main()
