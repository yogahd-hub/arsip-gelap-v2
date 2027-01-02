"""Bunyi khas seri: angin lewat mulut botol, nada rendah dan pelan. python3 blender3d/jlp1/buat_siulan.py -> siulan.wav (6 detik). Part lain memakai berkas yang sama."""
import numpy as np, os, wave
from scipy.signal import butter, sosfilt
SR = 48000; n = SR * 6; g = np.random.default_rng(11); t = np.arange(n) / SR; x = g.standard_normal(n)
lfo = 1 + .010 * np.sin(2 * np.pi * .31 * t + 1) + .006 * np.sin(2 * np.pi * .83 * t); f0 = 196 * lfo; ph = 2 * np.pi * np.cumsum(f0) / SR
bp = lambda a, lo, hi, o=2: sosfilt(butter(o, (lo, hi), 'band', fs=SR, output='sos'), a)
j = sosfilt(butter(2, 9, 'low', fs=SR, output='sos'), g.standard_normal(n)); j /= j.std(); nada = (np.sin(ph) + .16 * np.sin(2 * ph + .4) + .07 * np.sin(3 * ph)) * (1 + .22 * j); des = bp(x, 170, 230, 2); des /= des.std(); udara = bp(x, 380, 2600, 1); udara /= udara.std()
napas = .55 + .45 * np.sin(2 * np.pi * t / 3.0 - np.pi / 2) ; napas = np.clip(napas, .08, 1) ** 1.2; y = (nada * .60 + des * .45 + udara * .085) * napas; e = np.minimum(1, np.minimum(t / .35, (6 - t) / .6)); y = y * e; y = y / np.abs(y).max() * .7
w = wave.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'siulan.wav'), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y * 32767).astype(np.int16).tobytes()); w.close()
