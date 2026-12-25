#!/usr/bin/env python3
"""Rekaman utuh (vo_mode "utuh") -> narasi per adegan yang nadanya sama dari awal sampai akhir.
Pakai: python3 tools/vo_utuh.py episodes/<id> <folder public>
1. Potong tiap take di pergantian adegan (jeda dicocokkan dengan tanda baca naskah).
2. Ukur nada + keras tiap adegan, pilih take paling rata. Keras disamakan; nada hanya dikoreksi kalau melenceng > 2,5 semiton
   (di bawah itu cuma derau pengukuran, koreksi malah membuat nada berubah).
3. Efek suara (nada berat, gema) dipasang SEKALI di seluruh rekaman, bukan per adegan.
Menulis public/audio/sNN.wav + public/timeline.json (waktu kata untuk subtitle)."""
import glob, json, os, re, subprocess, sys, tempfile
import numpy as np
SR = 24000; FPS = 30; LEAD, PAD, PAD_LAST = .10, .22, 1.4
syl = lambda w: max(1, len(re.findall(r'[aiueo]+', w.lower()))) + .35
def baca(p):
    b = open(p, 'rb').read(); b = b[44:] if b[:4] == b'RIFF' else b
    return np.frombuffer(b[:len(b) // 2 * 2], np.int16).astype(np.float32) / 32768
def ff(y, af, sr=SR):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(sr), '-ac', '1', '-i', '-', '-af', af, '-f', 'f32le', '-ar', str(sr), '-ac', '1', '-'], input=y.astype(np.float32).tobytes(), capture_output=True, check=True); return np.frombuffer(r.stdout, np.float32).copy()
def segmen(y, gap=.10):
    h = SR // 100; n = len(y) // h; db = 20 * np.log10(np.sqrt((y[:n * h].reshape(n, h) ** 2).mean(1)) + 1e-6); db = np.convolve(db, np.ones(5) / 5, 'same'); on = db > max(-54, np.percentile(db, 97) - 36); S = []; st = None
    for i, v in enumerate(np.append(on, False)):
        if v and st is None: st = i
        if not v and st is not None: S.append([st / 100, i / 100]); st = None
    o = []
    for s in S:
        if o and s[0] - o[-1][1] < gap: o[-1][1] = s[1]
        else: o.append(s)
    return [s for s in o if s[1] - s[0] > .05]
def cocok(kata, S, akhir):
    """kata: daftar kata; akhir: indeks kata terakhir tiap adegan. DP frasa <-> jeda; ganti adegan harus jatuh di jeda panjang. Kembalikan waktu tiap kata."""
    F, c = [], []
    for i, w in enumerate(kata):
        c.append(i)
        if re.search(r'[,.;:?!…]+["\')]*$', w) or i in akhir: F.append(c); c = []
    W = [0.]; [W.append(W[-1] + sum(syl(kata[i]) for i in f)) for f in F]; V = [0.]; [V.append(V[-1] + e - s) for s, e in S]; G = len(S); P = len(F); r = V[-1] / W[-1]; J = [0.] + [S[j][0] - S[j - 1][1] for j in range(1, G)] + [9.]; med = np.median(J[1:-1]); CJ = np.cumsum([0.] + J); dp = np.full((P + 1, G + 1), 1e18); dp[0, 0] = 0; bk = {}
    for a in range(1, P + 1):
        tk = F[a - 1][-1] in akhir; kuat = tk or not kata[F[a - 1][-1]].endswith(',')
        for b in range(1, G + 1):
            if (a == P) != (b == G): continue
            q = 6 * max(0, .45 - J[b]) if tk else 3 * max(0, .3 - J[b]) if kuat else 0
            for a2 in range(max(0, a - 3), a):
                if any(F[k][-1] in akhir for k in range(a2, a - 1)): continue
                for b2 in range(max(0, b - 9), b):
                    if dp[a2, b2] > 1e17: continue
                    x = (W[a] - W[a2]) * r; v = dp[a2, b2] + (V[b] - V[b2] - x) ** 2 / max(.4, x) * 2 + (a - a2 - 1) * .6 + 3 * (CJ[b] - CJ[b2 + 1]) + q
                    if v < dp[a, b]: dp[a, b] = v; bk[a, b] = (a2, b2)
    T = [None] * len(kata); a, b = P, G
    while a:
        a2, b2 = bk[a, b]; I = [i for f in F[a2:a] for i in f]; s = S[b2:b]; tot = sum(e - q for q, e in s); w = [syl(kata[i]) for i in I]; w = np.cumsum([0] + w) / sum(w) * tot
        def di(x, awal):
            for q, e in s:
                if x < e - q - (1e-6 if awal else -1e-6): return q + x
                x -= e - q
            return s[-1][1]
        for k, i in enumerate(I): T[i] = [di(w[k], True), di(w[k + 1], False)]
        a, b = a2, b2
    return T, dp[P, G]
def nada(y):
    import librosa
    z = librosa.resample(y, orig_sr=SR, target_sr=16000); f, *_ = librosa.pyin(z, fmin=55, fmax=300, sr=16000, frame_length=1024); r = librosa.feature.rms(y=y)[0]; k = r > r.max() * .1; return float(np.nanmedian(f)), float(20 * np.log10(np.sqrt((r[k] ** 2).mean())))
def beri_jeda(z, W, kata, sc, f):
    """Jeda dramatis: "jeda": {"gelap": 1.2} = hening (detik) setelah kata itu; "jeda_akhir": 1.5 = hening sebelum adegan berikutnya."""
    b = lambda q: re.sub(r'\W', '', q.lower()); W = [list(w) for w in W]
    for k, d in (sc.get('jeda') or {}).items():
        i = next(i for i, w in enumerate(kata[:-1]) if b(w) == b(k)); n = d - (W[i + 1][0] - W[i][1])
        if n > 0: c = int((W[i][1] + W[i + 1][0]) / 2 * SR); z = np.concatenate([z[:c], np.zeros(int(n * SR), np.float32), z[c:]]); W[i + 1:] = [[x + n, y + n] for x, y in W[i + 1:]]
    f = max(int(np.ceil(len(z) / SR * FPS - 1e-6)), int(np.ceil((W[-1][1] + sc.get('jeda_akhir', 0)) * FPS))); return np.concatenate([z, np.zeros(max(0, f * SR // FPS - len(z)), np.float32)])[:f * SR // FPS], W, f
def warna_suara(y):
    """Ciri warna suara (MFCC) di bagian bersuara: dua take terdengar sama kalau jaraknya kecil."""
    import librosa
    k = librosa.feature.rms(y=y, hop_length=512)[0]; m = librosa.feature.mfcc(y=y / np.sqrt((y ** 2).mean()), sr=SR, n_mfcc=13, hop_length=512)[1:]; return m[:, k > np.percentile(k, 97) * .15].mean(1), 20 * np.log10(np.percentile(k, 5) / np.percentile(k, 95) + 1e-6)
def f0(y):
    """Nada dasar satu take panjang (hanya bagian yang bersuara jelas)."""
    import librosa
    z = librosa.resample(y, orig_sr=SR, target_sr=16000); f, *_ = librosa.pyin(z, fmin=55, fmax=220, sr=16000, frame_length=2048); r = librosa.feature.rms(y=z, frame_length=2048, hop_length=512)[0][:len(f)]; f = f[:len(r)]; return float(np.median(f[~np.isnan(f) & (r > r.max() * .25)]))
def babak(ed, ep, N):
    """Naskah panjang direkam per babak: buang take rusak (berdengung, berderau, makin keras), lalu pilih gabungan take yang warna suara dan temponya paling mirip."""
    import itertools
    A = [0] + [i for i, s in enumerate(ep['scenes']) if s['id'] in ep['vo_bagian'] and i] + [len(N)]; C = []
    for b in range(len(A) - 1):
        n = N[A[b]:A[b + 1]]; kt = [w for q in n for w in q]; ak = set((np.cumsum([len(q) for q in n]) - 1).tolist()); aw = np.cumsum([0] + [len(q) for q in n]); c = []
        for p in sorted(glob.glob(f'{ed}/audio/babak{b + 1}_*.wav')):
            y = baca(p); S = segmen(y); w, lantai = warna_suara(y); q = [20 * np.log10(np.sqrt((y[i:i + 5 * SR] ** 2).mean()) + 1e-6) for i in range(0, max(1, len(y) - 5 * SR), 5 * SR)]; laju = sum(map(syl, kt)) / sum(e - s for s, e in S); info = '%s %.1f dtk, derau %.0f dB, naik-turun %.1f dB, laju %.1f' % (os.path.basename(p), len(y) / SR, lantai, np.ptp(q), laju)
            if lantai > -32 or np.ptp(q) > 7 or not 3.2 < laju < 7.6 or not len(ak) * 1.5 < len(S) < len(kt): print(info, 'RUSAK, dilewati'); continue
            T, ck = cocok(kt, S, ak); print(info, 'kecocokan %.1f' % ck); c.append((p, [y[max(0, int((T[aw[i]][0] - .06) * SR)):int((T[aw[i + 1] - 1][1] + .10) * SR)] for i in range(len(n))], w, laju, ck, f0(y))); print('     nada %.0f Hz' % c[-1][5])
        if not c: sys.exit(f'Babak {b + 1} tidak punya take yang layak: hapus babak{b + 1}_* di episodes lalu push ulang, atau pecah lebih pendek lewat vo_bagian.')
        C.append(c)
    nl = lambda K: sum(np.linalg.norm(a[2] - b[2]) for a, b in itertools.combinations(K, 2)) / max(1, len(K) - 1) + 60 * np.ptp([np.log(k[3]) for k in K]) + 9 * np.ptp([12 * np.log2(k[5]) for k in K]) + 2 * sum(k[4] for k in K); K = min(itertools.product(*C), key=nl); r = np.mean([k[3] for k in K]); print('dipakai:', [os.path.basename(k[0]) for k in K]); Y = [y for k in K for y in k[1]]; ep['_laju'] = [float(np.clip(r / k[3], .92, 1.08)) for k in K for _ in k[1]]
    md = np.exp(np.mean([np.log(k[5]) for k in K])); ep['_geser'] = [float(np.clip(-12 * np.log2(k[5] / md) - np.clip(.6 * 12 * np.log2(f0(z_) / k[5]), -1.3, 1.3), -2.3, 2.3)) for k in K for z_ in k[1]]; print('geser nada per babak:', [round(-12 * np.log2(k[5] / md), 1) for k in K])
    return Y, np.zeros(len(Y)), np.array([nada(y) for y in Y])
def main(ed, pub):
    ep = json.load(open(ed + '/episode.json')); N = [re.sub(r'<[^>]+>', ' ', s['narration']).split() for s in ep['scenes']]; kata = [w for n in N for w in n]; akhir = set((np.cumsum([len(n) for n in N]) - 1).tolist()); awal = np.cumsum([0] + [len(n) for n in N]); H = []
    if ep.get('vo_bagian'): return_babak = babak(ed, ep, N)
    for p in sorted(glob.glob(ed + '/audio/utuh_*.wav')) if not ep.get('vo_bagian') else []:
        y = baca(p); S = segmen(y); T, c = cocok(kata, S, akhir); Y = [y[max(0, int((T[awal[i]][0] - .06) * SR)):int((T[awal[i + 1] - 1][1] + .10) * SR)] for i in range(len(N))]; U = np.array([nada(q) for q in Y]); st = 12 * np.log2(U[:, 0] / np.median(U[:, 0])); laju = np.array([sum(map(syl, n)) / sum(e - s for s, e in segmen(q)) for n, q in zip(N, Y)])
        n = np.ptp(st) + .4 * np.ptp(U[:, 1]) + 6 * laju.std() / laju.mean(); H.append((n, p, Y, st, U)); print(os.path.basename(p), 'beda nada %.1f semiton, keras %.1f dB, tempo ±%.0f%%, kecocokan %.1f -> nilai %.1f' % (np.ptp(st), np.ptp(U[:, 1]), 100 * laju.std() / laju.mean(), c, n)); print('   nada', np.round(st, 1).tolist())
    if ep.get('vo_bagian'): Y, st, U = return_babak
    else: _, p, Y, st, U = min(H, key=lambda h: h[0]); print('dipakai:', os.path.basename(p))
    vo = float(ep.get('vo_speed', 1)); lj = ep.get('_laju') or [1] * len(Y); mp = float(ep.get('vo_max_pause', .35)); gb, tl, t = [], [], 0
    for i, y in enumerate(Y):
        g = float(np.clip(-st[i], -1.5, 1.5)) if abs(st[i]) > 2.5 else (ep.get('_geser') or [0.] * len(Y))[i]; k = 2 ** (g / 12); y = y * 10 ** ((np.median(U[:, 1]) - U[i, 1]) / 20)
        y = ff(y, (f'asetrate={int(SR * k)},aresample={SR},atempo={1 / k:.5f},' if abs(g) > .25 else '') + f'atempo={vo * lj[i]}') if abs(g) > .25 or abs(vo * lj[i] - 1) > .01 else y; S = segmen(y, .06); B = [np.zeros(int(LEAD * SR), np.float32)]
        for j, (s, e) in enumerate(S):
            jd = S[j + 1][0] - e if j < len(S) - 1 else 0; h = min(jd, mp) / 2 if jd else .08; h0 = min(S[j][0] - S[j - 1][1], mp) / 2 if j else .05; q = y[max(0, int((s - h0) * SR)):int((e + h) * SR)].copy(); m = min(len(q) // 2, 120); q[:m] *= np.linspace(0, 1, m); q[-m:] *= np.linspace(1, 0, m); B.append(q)
        z = np.concatenate(B); f = int(np.ceil((len(z) / SR + PAD + (PAD_LAST if i == len(Y) - 1 else 0)) * FPS)); z = np.concatenate([z, np.zeros(f * SR // FPS - len(z), np.float32)]); W, _ = cocok(N[i], segmen(z), {len(N[i]) - 1}); z, W, f = beri_jeda(z, W, N[i], ep['scenes'][i], f); gb.append(z); tl.append(dict(id=ep['scenes'][i]['id'], audio=f"audio/{ep['scenes'][i]['id']}.wav", start=round(t / FPS, 3), frames=f, speech=round(W[-1][1], 3), words=[dict(w=w, s=round(a, 3), e=round(b, 3)) for w, (a, b) in zip(N[i], W)])); t += f
    x = np.concatenate(gb); r = .917
    if ep.get('mood') in ('horor', 'tegang'): x = ff(x, f'asetrate={int(SR * r)},aresample={SR},atempo={1 / r:.4f},bass=g=5:f=140,treble=g=-2:f=6000,aecho=0.8:0.55:55|110:0.22|0.12')
    n = sum(map(len, gb)); x = np.pad(x, (0, max(0, n - len(x))))[:n]; k = np.abs(x) > .02; x *= .32 / np.sqrt((x[k] ** 2).mean()); x = np.tanh(x * 1.0 / .9) * .9; x = ff(x, 'acompressor=threshold=0.12:ratio=2:attack=15:release=250:makeup=1.2,alimiter=limit=0.84:level=false'); x = np.pad(x, (0, max(0, n - len(x))))[:n]; os.makedirs(pub + '/audio', exist_ok=True); a = 0; A = []
    import wave
    for z, s in zip(gb, tl):
        q = x[a:a + len(z)]; a += len(z); A.append(nada(z)); w = wave.open(f"{pub}/{s['audio']}", 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(q, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
    json.dump(dict(fps=FPS, total_frames=t, scenes=tl), open(pub + '/timeline.json', 'w'), ensure_ascii=False, indent=1); A = np.array(A); print('HASIL %.1f detik | beda nada %.1f semiton | beda keras %.1f dB' % (t / FPS, 12 * np.log2(A[:, 0].max() / A[:, 0].min()), np.ptp(A[:, 1])))
if __name__ == '__main__': main(*sys.argv[1:3])
