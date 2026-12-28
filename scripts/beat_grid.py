"""Tempo, phase and per-bar energy of a track in 4/4.
usage: python3 beat_grid.py TRACK [min_bpm max_bpm]   (default 70 160; needs ffmpeg, numpy)
prints: bpm, phase (s of the first beat), then start_beat@second:low/mid/high dB for each bar"""
import subprocess
import sys

import numpy as np

if len(sys.argv) < 2:
    sys.exit(__doc__)
lo, hi = (float(sys.argv[2]), float(sys.argv[3])) if len(sys.argv) > 3 else (70, 160)
SR, HOP, N = 22050, 128, 1024
a = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", sys.argv[1], "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                 capture_output=True, check=True).stdout, np.float32)
n = (len(a) - N) // HOP
win = np.hanning(N)
S = np.abs(np.fft.rfft(np.stack([a[i * HOP:i * HOP + N] * win for i in range(n)]), axis=1))
f = np.fft.rfftfreq(N, 1 / SR)
band = lambda l, h: S[:, (f >= l) & (f < h)].sum(1)
onset = lambda x: np.maximum(np.diff(np.log1p(x), prepend=0), 0)
o = onset(band(30, 140)) + 0.5 * onset(band(1500, 9000))
o -= o.mean()
t = np.arange(n) * HOP / SR + N / 2 / SR
proj = lambda b: (o * np.exp(-2j * np.pi * t * b / 60)).sum()
bpm = max(np.arange(lo, hi, 0.01), key=lambda b: abs(proj(b)))
beat = 60 / bpm
phase = (-np.angle(proj(bpm)) / (2 * np.pi) * beat) % beat
print(f"bpm {bpm:.2f}  phase {phase:.3f}s  length {len(a) / SR:.1f}s  (check half and double tempo by ear)")
db = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-6)
for j in range(int((len(a) / SR - phase) / beat / 4)):
    s = slice(int((phase + 4 * j * beat) * SR / HOP), int((phase + 4 * (j + 1) * beat) * SR / HOP))
    print(f"{4 * j}@{phase + 4 * j * beat:.1f}:{db(band(30, 140)[s]):.0f}/{db(band(200, 2000)[s]):.0f}/{db(band(4000, 10000)[s]):.0f}", end="  ")
print()
