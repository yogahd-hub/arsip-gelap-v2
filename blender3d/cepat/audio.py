"""Campur narasi + musik + efek jadi satu file (jalankan di chat sebelum push): python3 audio.py video/<id>/public [folder sfx cadangan]"""
import sys, os, json, re, subprocess, numpy as np
V = sys.argv[1]; SR = 48000; VOL = dict(stinger=.5, hit=.55, detak=.6, derit=.32, bisikan=.4, angin=.35, rumble=.45, whoosh=.45, pop=.5, ting=.4, jangkrik=.42, bel=.5)
ep = json.load(open(V + '/episode.json')); tl = json.load(open(V + '/timeline.json'))['scenes']; cv = round(ep.get('cover_seconds', .8) * 30) if ep.get('cover') else 0; pil = ep.get('pilihan'); hit, kar = (pil.get('hitung', 5), pil.get('kartu', 5)) if pil else (0, 0); N = (cv + sum(t['frames'] for t in tl) + round((hit + kar) * 30)) * SR // 30; out = np.zeros((N, 2), np.float32)
def baca(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
def taruh(x, f, v=1, maks=None):
    a = f * SR // 30; x = x[:min(len(x), N - a, *( [maks * SR // 30] if maks else []))]; out[a:a + len(x)] += x * (v if np.ndim(v) == 0 else v[:len(x), None])
b = .2 if ep.get('mood') in ('horor', 'tegang') else .13; lv = {'hening': 0, 'redup': b * .35}; g = np.zeros(N, np.float32); a = cv; pr = None; bersih = lambda s: re.sub(r'[^a-z0-9\u00c0-\u024f-]', '', s.lower())
for s, t in zip(ep['scenes'], tl):
    l = lv.get(s.get('music', 'normal'), b); i, j = a * SR // 30, (a + t['frames']) * SR // 30; g[i:j] = l; r = 8 * SR // 30
    if pr is not None and pr != l: g[i:i + r] = np.linspace(pr, l, r)
    pr = l; taruh(baca(f"{V}/{t['audio']}"), a, 1, t['frames']); k = 0
    if s.get('sfx_at'): w = next((x for x in t['words'] if bersih(s['sfx_at']) in bersih(x['w'])), None); k = max(0, round(w['s'] * 30) - 3) + 3 if w else 3
    for x in (s.get('sfx') or 'none').split('+'):
        if x == 'none' or not x: continue
        q = baca(f'{V}/audio/sfx_{x}.wav')
        if x == 'jangkrik': e = max(6, k or t['frames']); f = np.arange(e * SR // 30) * 30 / SR; taruh(q, a, VOL[x] * np.minimum(1, np.minimum(f / 8, (e - f) / 2)).astype(np.float32), e)
        else: taruh(q, a + k, VOL.get(x, .55), t['frames'] - k)
    for x, kt, v in s.get('sfx2') or []:   # efek tambahan: [nama, kata pemicu, keras]
        w = next(w for w in t['words'] if bersih(kt) in bersih(w['w'])); k = max(0, round(w['s'] * 30)); taruh(baca(f'{V}/audio/sfx_{x}.wav'), a + k, v, t['frames'] - k)
    a += t['frames']
if pil:   # hitung mundur: detak jam tiap detik, makin keras; musik tetap pelan sampai kartu ajakan
    g[a * SR // 30:] = b * .5; x = np.arange(int(.09 * SR)) / SR; tik = (np.sin(2 * np.pi * 1150 * x) * .6 + np.sin(2 * np.pi * 2300 * x) * .25) * np.exp(-x * 60); [taruh(np.repeat(tik[:, None], 2, 1).astype(np.float32), a + 30 * i, .22 + .06 * i) for i in range(int(hit))]; f = SR; g[-f:] *= np.linspace(1, 0, f)
m = baca(V + '/audio/bgm.wav'); i = cv * SR // 30; m = m[:N - i]; out[i:i + len(m)] += m * g[i:i + len(m), None]; pk = np.abs(out).max(); out = np.clip(out, -.99, .99)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', '-', '-c:a', 'aac', '-b:a', '256k', V + '/audio.m4a'], input=out.astype(np.float32).tobytes(), check=True); print('AUDIO', round(N / SR, 2), 'detik, puncak', round(float(pk), 2))
