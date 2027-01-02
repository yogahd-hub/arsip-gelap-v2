"""Suara detik jam untuk layar pilihan A/B: ditempel di ekor audio.m4a (dipanggil otomatis oleh audio.py dan sfx.py).
Manual: python3 blender3d/cepat/detik.py video/<id>/public"""
import json, subprocess, sys, numpy as np
SR = 48000
def tik(nada, keras):
    n = int(.12 * SR); x = np.arange(n) / SR; r = np.random.default_rng(7).standard_normal(n); y = (np.sin(2 * np.pi * nada * x) * .55 + np.sin(2 * np.pi * nada * 2.7 * x) * .25) * np.exp(-x * 75) + r * np.exp(-x * 420) * .5 + np.sin(2 * np.pi * 170 * x) * np.exp(-x * 38) * .35; return y / np.abs(y).max() * keras
def tambah(V):
    e = json.load(open(V + '/episode.json')); p = e.get('pilihan')
    if not p: return
    T = json.load(open(V + '/timeline.json')); cv = round(e.get('cover_seconds', .8) * 30) if e.get('cover') else 0; hit, kar = p.get('hitung', 5), p.get('kartu', 4); dasar = (cv + T['total_frames']) * SR // 30; N = dasar + round((hit + kar) * 30) * SR // 30; f = V + '/audio.m4a'
    o = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
    if len(o) > dasar + SR: print('detik: sudah terpasang'); return
    x = np.zeros((N, 2)); m = min(len(o), dasar); x[:m] = o[:m]; k = int(.05 * SR); x[m - k:m] *= np.linspace(1, 0, k)[:, None]
    def taruh(y, a): y = y[:N - a]; x[a:a + len(y)] += y[:, None]
    a = dasar - T['scenes'][-1]['frames'] * SR // 30; i = 0
    while a + i * SR < dasar - SR // 2: taruh(tik(1500 if i % 2 else 1150, .10), a + i * SR); i += 1     # pelan di bawah narasi
    t = np.arange(hit * SR) / SR; taruh((np.sin(2 * np.pi * 55 * t) + .5 * np.sin(2 * np.pi * 82.5 * t)) * np.linspace(.03, .11, len(t)) * (1 + .3 * np.sin(2 * np.pi * t)), dasar)     # dengung naik
    for i in range(int(hit)): taruh(tik(1500 if i % 2 else 1150, .34 + .05 * i), dasar + i * SR); (i >= hit - 2) and taruh(tik(1500, .30), dasar + i * SR + SR // 2)     # dua detik terakhir dobel
    t = np.arange(int(2.5 * SR)) / SR; taruh((np.sin(2 * np.pi * 62 * t) * np.exp(-t * 2.2) + .4 * np.sin(2 * np.pi * 124 * t) * np.exp(-t * 4)) * .5, dasar + int(hit * SR))     # dentum waktu habis
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', '-', '-af', 'alimiter=limit=0.89:level=false', '-c:a', 'aac', '-b:a', '256k', f], input=x.astype(np.float32).tobytes(), check=True); print('detik: +%.0f dtk, total %.2f dtk' % (hit + kar, N / SR))
if __name__ == '__main__': tambah(sys.argv[1])
