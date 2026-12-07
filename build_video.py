#!/usr/bin/env python3
"""Build Astral Age Sprint: One Minute of Star Magic (video.mp4).

Generates a 58.75s vertical (1080x1920) video from 8 original keyframe
images in assets/ (AI-generated original art, made for this entry):
each image becomes one ~8s shot with a slow Ken Burns zoom, joined by
0.75s crossfades, plus an original synth-pad soundtrack synthesized
from scratch with numpy (no samples, no borrowed music).

Run on your own machine:  python3 build_video.py
Requires: ffmpeg/ffprobe, python3 with numpy.
Writes: video.mp4 in this directory.
"""
import math
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")
OUT = os.path.join(HERE, "video.mp4")

# 8 shots, in story order. Filenames sort into this order.
SHOTS = [
    "media-generation-shot1-opening-0-58062995-d260-4cbc-81ad-e184c3f1269d.webp",
    "media-generation-shot2-crystal-desert-0-d1d9b5ff-0c33-44a1-99d8-455d0e77747b.webp",
    "media-generation-shot3-sigil-portal-0-edaf7a87-6201-4b86-b706-58cdcdce9eab.webp",
    "media-generation-shot4-staff-flare-0-8f74f96a-c8ae-4a4e-94c1-c627d0ec60ca.webp",
    "media-generation-shot5-chrome-city-0-25671ac7-b6cf-49ab-98d5-7fa0242ce375.webp",
    "media-generation-shot6-face-closeup-0-1cf92276-7c48-4b8a-b85b-3a29ac883d23.webp",
    "media-generation-shot7-star-bridge-0-4512fcee-2fd9-4733-a0ab-0e436c67d0aa.webp",
    "media-generation-shot8-finale-0-80e19098-9e64-4729-9def-fb65a29eb58d.webp",
]

SEG = 8.0          # seconds per shot
XFADE = 0.75       # crossfade seconds between shots
FPS = 30
W, H = 1080, 1920
FRAMES = int(SEG * FPS)
DURATION = len(SHOTS) * SEG - (len(SHOTS) - 1) * XFADE  # 58.75s


def run(cmd):
    print("+", " ".join(cmd), flush=True)
    subprocess.run(cmd, check=True)


def build_segments(tmp):
    """One 8s Ken Burns segment per shot; alternate zoom in / out."""
    segs = []
    for i, name in enumerate(SHOTS):
        src = os.path.join(ASSETS, name)
        seg = os.path.join(tmp, f"seg{i}.mp4")
        if i % 2 == 0:  # slow zoom in
            z = f"1+0.0006*on"
        else:           # slow zoom out
            z = f"1.15-0.0006*on"
        vf = (
            f"scale=2160:3840,"
            f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
            f":d={FRAMES}:s={W}x{H}:fps={FPS},format=yuv420p"
        )
        run([
            "ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", src,
            "-vf", vf, "-t", str(SEG), "-c:v", "libx264", "-crf", "18",
            "-preset", "medium", seg,
        ])
        segs.append(seg)
    return segs


def concat_xfade(segs, tmp):
    """Chain the segments with xfade transitions; returns silent video."""
    inputs, filters = [], []
    for s in segs:
        inputs += ["-i", s]
    n = len(segs)
    # offset of xfade i (0-based): (i+1) * (SEG - XFADE)
    prev = "0:v"
    for i in range(1, n):
        off = (SEG - XFADE) * i
        out = f"x{i}" if i < n - 1 else "vout"
        filters.append(
            f"[{prev}][{i}:v]xfade=transition=fade:duration={XFADE}"
            f":offset={off:.3f}[{out}]"
        )
        prev = out
    silent = os.path.join(tmp, "silent.mp4")
    run([
        "ffmpeg", "-v", "error", "-y", *inputs,
        "-filter_complex", ";".join(filters),
        "-map", "[vout]", "-c:v", "libx264", "-crf", "18",
        "-preset", "medium", "-pix_fmt", "yuv420p", silent,
    ])
    return silent


def synth_pad(path, duration):
    """Original synth pad: detuned saw-ish chords + sub + bell sparkle."""
    sr = 44100
    t = np.arange(int(sr * duration)) / sr
    # Chord progression, one chord per 15s: Am, F, C, G (frequencies Hz)
    chords = [
        [110.00, 261.63, 329.63],   # A2 C4 E4 (Am)
        [87.31, 220.00, 261.63],   # F2 A3 C4 (F)
        [130.81, 164.81, 196.00],   # C3 E3 G3 (C)
        [98.00, 246.94, 293.66],    # G2 B3 D4 (G)
    ]
    chord_len = duration / 4
    sig = np.zeros_like(t)
    for ci, freqs in enumerate(chords):
        start = int(ci * chord_len * sr)
        end = int(min((ci + 1) * chord_len, duration) * sr)
        tt = t[start:end]
        # smooth crossfade envelope per chord (2s in/out)
        env = np.ones_like(tt)
        fade = int(2.0 * sr)
        env[:fade] *= 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, fade))
        env[-fade:] *= 0.5 + 0.5 * np.cos(np.linspace(0, np.pi, fade))
        chord = np.zeros_like(tt)
        for f in freqs:
            for det in (-0.15, 0.0, 0.15):  # detuned trio
                ff = f * (1 + det / 100.0)
                # saw-ish: fundamental + harmonics, slowly breathing
                breathe = 0.75 + 0.25 * np.sin(2 * np.pi * 0.07 * tt + f)
                chord += (
                    np.sin(2 * np.pi * ff * tt)
                    + 0.4 * np.sin(2 * np.pi * 2 * ff * tt)
                    + 0.15 * np.sin(2 * np.pi * 3 * ff * tt)
                ) * breathe
            chord += 0.8 * np.sin(2 * np.pi * (f / 2) * tt)  # sub octave
        sig[start:end] += chord * env * 0.10
    # Bell sparkle: pentatonic notes, sine with exponential decay
    pent = [440.00, 523.25, 587.33, 659.25, 783.99, 880.00, 1046.50]
    rng = np.random.default_rng(7)
    note_times = np.arange(2.0, duration - 2.0, 1.5)
    for nt in note_times:
        f = pent[rng.integers(0, len(pent))] * (2 if rng.random() < 0.3 else 1)
        idx = int(nt * sr)
        ln = int(2.2 * sr)
        tt = np.arange(ln) / sr
        bell = np.sin(2 * np.pi * f * tt) * np.exp(-tt * 2.2)
        bell += 0.3 * np.sin(2 * np.pi * f * 2.76 * tt) * np.exp(-tt * 4.0)
        sig[idx:idx + ln] += bell * 0.12
    # master fade in/out + normalize
    fade = int(2.0 * sr)
    sig[:fade] *= np.linspace(0, 1, fade)
    sig[-fade:] *= np.linspace(1, 0, fade)
    sig /= np.max(np.abs(sig)) * 1.15  # peak ~ -1.2 dB
    pcm = (np.clip(sig, -1, 1) * 32767).astype(np.int16)
    import wave
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(pcm.tobytes())
    print("wrote", path, f"{duration:.2f}s")


def main():
    tmp = os.path.join(HERE, ".build-tmp")
    os.makedirs(tmp, exist_ok=True)
    for name in SHOTS:
        assert os.path.exists(os.path.join(ASSETS, name)), f"missing {name}"
    segs = build_segments(tmp)
    silent = concat_xfade(segs, tmp)
    wav = os.path.join(tmp, "pad.wav")
    synth_pad(wav, DURATION)
    run([
        "ffmpeg", "-v", "error", "-y", "-i", silent, "-i", wav,
        "-c:v", "copy", "-c:a", "aac", "-b:a", "128k",
        "-movflags", "+faststart", "-shortest", OUT,
    ])
    print("wrote", OUT)
    run(["ffprobe", "-v", "error", "-show_entries",
         "format=duration,size:stream=codec_name,width,height",
         "-of", "default=noprint_wrappers=1", OUT])


if __name__ == "__main__":
    main()
