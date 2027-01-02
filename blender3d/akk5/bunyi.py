"""Bunyi buatan kode: python3 blender3d/akk5/bunyi.py <folder wav> -> genset.wav, sandal.wav, pintu_besi.wav (48 kHz mono)."""
import sys, numpy as np, scipy.signal as sg, scipy.io.wavfile as wf
O = sys.argv[1]; sr = 48000; rg = np.random.default_rng(4); bp = lambda x, a, b: sg.lfilter(*sg.butter(2, [a / (sr / 2), b / (sr / 2)], 'band'), x)
def tulis(nm, y): wf.write(f'{O}/{nm}.wav', sr, (y / abs(y).max() * .8 * 32767).astype(np.int16))
T = 8; n = sr * T; t = np.arange(n) / sr; y = np.zeros(n); f0 = np.minimum(1, .35 + t / 1.6) * 24; ph = np.cumsum(f0) / sr; m = int(.06 * sr); tt = np.arange(m) / sr
for i, k in enumerate(np.where(np.diff(np.floor(ph)) > 0)[0]):
    if k + m < n: y[k:k + m] += (np.sin(2 * np.pi * (72 + 6 * (i % 4)) * tt) * np.exp(-tt * 60) + .35 * rg.normal(size=m) * np.exp(-tt * 140)) * (.8 + .2 * rg.random()) * (1.15 if i % 4 == 0 else .9)
y += .10 * np.sin(2 * np.pi * np.cumsum(f0 * 4) / sr) + .06 * np.sin(2 * np.pi * np.cumsum(f0 * 6) / sr); tulis('genset', bp(y, 45, 2600) * np.minimum(1, t / .25) * np.minimum(1, (T - t) / .8))
n = int(.34 * sr); t = np.arange(n) / sr; y = bp(rg.normal(size=n), 120, 900) * np.exp(-t * 55) * 2; d = int(.135 * sr); y[d:] += (bp(rg.normal(size=n), 700, 3400) * np.exp(-t * 85))[:n - d] * 1.3; tulis('sandal', y)
n = int(1.5 * sr); t = np.arange(n) / sr; y = sum(a * np.sin(2 * np.pi * f * t + f) * np.exp(-t * d) for f, a, d in ((88, 1, 9), (147, .8, 8), (231, .55, 7), (389, .35, 7.5), (613, .22, 9), (1040, .12, 13))); tulis('pintu_besi', y + sg.lfilter(*sg.butter(2, 1800 / (sr / 2)), rg.normal(size=n)) * np.exp(-t * 30) * 2)
