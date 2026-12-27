#!/usr/bin/env python3
"""Rekaman utuh (vo_mode "utuh") -> narasi per adegan yang nadanya sama dari awal sampai akhir.
Pakai: python3 tools/vo_utuh.py episodes/<id> <folder public>
1. Potong tiap take di pergantian adegan (jeda dicocokkan dengan tanda baca naskah).
2. Ukur nada + keras tiap adegan, pilih take paling rata. Keras disamakan; nada hanya dikoreksi kalau melenceng > 2,5 semiton
   (di bawah itu cuma derau pengukuran, koreksi malah membuat nada berubah).
3. Efek suara (nada berat, gema) dipasang SEKALI di seluruh rekaman, bukan per adegan.
4. Dialog berlabel [TOKOH] "..." diambil dari audio/dialog_<tokoh>_<n>.wav lalu disisipkan di tempatnya (efek: telepon, corong, jauh).
Menulis public/audio/sNN.wav + public/timeline.json (waktu kata untuk subtitle)."""
import librosa, glob, json, os, re, subprocess, sys, tempfile
import numpy as np
from gh_tts import bagi, dialog, nama_file, pecah
EFEK = dict(telepon='highpass=f=380,highpass=f=380,lowpass=f=3000,acrusher=bits=10:mix=0.25', corong='highpass=f=480,lowpass=f=2600,lowpass=f=3200,acrusher=bits=9:mix=0.3,aecho=0.8:0.6:90|180:0.35|0.2', jauh='highpass=f=250,lowpass=f=2400,aecho=0.8:0.7:120|240:0.4|0.25')
SELA = .35   # hening antara narator dan tokoh (tambah lewat "jeda" di kata terakhir sebelum dialog)
WANITA = False   # episode.json "vo_wanita": true = narator wanita, batas ukur nada dinaikkan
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
def cocok_kunci(kata, S, akhir, awal, kunci):
    """"vo_kunci": {"1": 5.44} = paragraf ke-1 (mulai dari 0) PASTI mulai di detik 5.44 rekaman; dipakai kalau jeda di rekaman menipu cocok()."""
    if not kunci: return cocok(kata, S, akhir)
    for v in kunci.values():      # [3.5, 4.36] = paragraf sebelumnya selesai di 3.5, yang ini mulai di 4.36 (napas di sela membuat keduanya menyatu)
        if isinstance(v, list): S = [q for z in S for q in ([[z[0], v[0]], [v[1], z[1]]] if z[0] < v[0] and z[1] > v[1] else [z])]
    B = [(0, 0.)] + sorted((int(k), float(v[1] if isinstance(v, list) else v)) for k, v in kunci.items()) + [(len(awal) - 1, 1e9)]; T = []; c = 0
    for (a, t0), (b, t1) in zip(B, B[1:]): i, j = int(awal[a]), int(awal[b]); X, q = cocok(kata[i:j], [z for z in S if t0 - .05 <= z[0] < t1 - .05], {k - i for k in akhir if i <= k < j}); T += X; c += q
    return T, c
def nada(y):
    import librosa
    z = librosa.resample(y, orig_sr=SR, target_sr=16000); f, *_ = librosa.pyin(z, fmin=120 if WANITA else 55, fmax=420 if WANITA else 300, sr=16000, frame_length=1024); r = librosa.feature.rms(y=y)[0]; k = r > r.max() * .1; return float(np.nanmedian(f)), float(20 * np.log10(np.sqrt((r[k] ** 2).mean())))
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
    z = librosa.resample(y, orig_sr=SR, target_sr=16000); f, *_ = librosa.pyin(z, fmin=120 if WANITA else 55, fmax=420 if WANITA else 220, sr=16000, frame_length=2048); r = librosa.feature.rms(y=z, frame_length=2048, hop_length=512)[0][:len(f)]; f = f[:len(r)]; return float(np.median(f[~np.isnan(f) & (r > r.max() * .25)]))
def keras(y):
    import librosa
    r = librosa.feature.rms(y=y)[0]; k = r > r.max() * .1; return float(20 * np.log10(np.sqrt((r[k] ** 2).mean()) + 1e-6))
def suara_tokoh(ed, ep):
    """Potong rekaman dialog tiap tokoh per kalimat; ambil take yang paling cocok dengan naskah."""
    O = {}
    for t, L in dialog(ep).items():
        n = [q[3].split() for q in L]; kt = [w for q in n for w in q]; ak = set((np.cumsum([len(q) for q in n]) - 1).tolist()); aw = np.cumsum([0] + [len(q) for q in n]); c = []
        for p in sorted(glob.glob(f"{ed}/audio/{nama_file(t)}_{(ep.get('vo_pilih_tokoh') or {}).get(t, '[0-9]*')}.wav")):   # "vo_pilih_tokoh": {"SARI": 3} = pakai rekaman ke-3
            y = baca(p); S = bicara(y); laju = sum(map(syl, kt)) / sum(e - s for s, e in S); info = '%s %.1f dtk, laju %.1f' % (os.path.basename(p), len(y) / SR, laju)
            if len(S) < len(L) or not 2 < laju < 9: print(info, 'RUSAK, dilewati'); continue
            T, ck = cocok(kt, S, ak); print(info, 'kecocokan %.1f' % ck); c.append((ck, p, [y[max(0, int((T[aw[i]][0] - .05) * SR)):int((T[aw[i + 1] - 1][1] + .10) * SR)] for i in range(len(n))]))
        if not c: sys.exit(f'Dialog {t} tidak punya take yang layak: hapus {nama_file(t)}_* di episodes lalu push ulang.')
        _, p, Y = min(c, key=lambda q: q[0]); print('dipakai:', os.path.basename(p)); O.update({(q[0], q[1]): (y, t, q[2]) for q, y in zip(L, Y)})
    return O
def potong(y, mp, awal):
    """Rapikan jeda di dalam satu potongan suara."""
    S = segmen(y, .06); B = [awal]
    for j, (s, e) in enumerate(S):
        jd = S[j + 1][0] - e if j < len(S) - 1 else 0; h = min(jd, mp) / 2 if jd else .08; h0 = min(S[j][0] - S[j - 1][1], mp) / 2 if j else .05; q = y[max(0, int((s - h0) * SR)):int((e + h) * SR)].copy(); m = min(len(q) // 2, 120); q[:m] *= np.linspace(0, 1, m); q[-m:] *= np.linspace(1, 0, m); B.append(q)
    return np.concatenate(B)
def bicara(y):
    """segmen() tanpa derau halus: potongan yang 20 dB lebih pelan dari ucapan biasa bukan kata."""
    S = segmen(y); k = np.array([20 * np.log10(np.sqrt((y[int(s * SR):int(e * SR)] ** 2).mean()) + 1e-6) for s, e in S])
    if not len(S): return S
    d = np.array([e - s for s, e in S]); o = np.argsort(k); c = np.cumsum(d[o]); m = k[o][np.searchsorted(c, c[-1] / 2)]; return [s for s, x in zip(S, k) if x > m - 20]
def teriak(y, S, n):
    """Keras sesaat itu wajar kalau naskahnya memang ada tanda seru; yang rusak adalah rekaman yang makin lama makin keras/pelan."""
    if not any('!' in w for q in n for w in q): return False
    k = [20 * np.log10(np.sqrt((y[int(s * SR):int(e * SR)] ** 2).mean()) + 1e-6) for s, e in S if e - s > .3]; m = max(1, len(k) // 3); return abs(np.median(k[:m]) - np.median(k[-m:])) <= 5
def babak(ed, ep, N, X, ada):
    """Naskah panjang direkam per babak: buang take rusak (berdengung, berderau, makin keras), lalu pilih gabungan take yang warna suara dan temponya paling mirip."""
    import itertools
    A = np.cumsum([0] + [len(b) for b in X]).tolist(); C = []
    for b in range(len(A) - 1):
        n = N[A[b]:A[b + 1]]; kt = [w for q in n for w in q]; ak = set((np.cumsum([len(q) for q in n]) - 1).tolist()); aw = np.cumsum([0] + [len(q) for q in n]); c = []
        for p in sorted(glob.glob(f'{ed}/audio/babak{b + 1}_*.wav')):
            y = baca(p); w, lantai = warna_suara(y)
            for halus in ((True,) if ada else (False, True)):   # ditolak karena hening panjang / derau halus? ukur ulang hanya bagian yang berbicara
                S = bicara(y) if halus else segmen(y); v = np.concatenate([y[int(s * SR):int(e * SR)] for s, e in S]) if halus else y; q = [20 * np.log10(np.sqrt((v[i:i + 5 * SR] ** 2).mean()) + 1e-6) for i in range(0, max(1, len(v) - 5 * SR), 5 * SR)]; laju = sum(map(syl, kt)) / sum(e - s for s, e in S); info = '%s %.1f dtk, derau %.0f dB, naik-turun %.1f dB, laju %.1f' % (os.path.basename(p), len(y) / SR, lantai, np.ptp(q), laju)
                rusak = lantai > -32 or (np.ptp(q) > 7 and not teriak(y, S, n)) or not 3.2 < laju < 7.6 or not len(ak) * (.95 if ada else 1.5) < len(S) < len(kt)
                if not rusak: break
            if rusak: print(info, 'RUSAK, dilewati'); continue
            if not np.isfinite(f0(y)): print(info, 'RUSAK (tidak ada nada suara), dilewati'); continue
            if halus and WANITA:   # sebagian dibisikkan = suara berubah di tengah jalan
                z = librosa.pyin(librosa.resample(y, orig_sr=SR, target_sr=16000), fmin=90, fmax=420, sr=16000, frame_length=1024)[1]; bs = [round(float(s_), 1) for s_, e_ in S if e_ - s_ > .4 and z[int(s_ * 62.5):int(e_ * 62.5)].mean() < .12]
                if bs: print(info, 'BERBISIK di detik', bs, 'dilewati'); continue
            T, ck = cocok(kt, S, ak); print(info, 'kecocokan %.1f' % ck); c.append((p, [y[max(0, int((T[aw[i]][0] - .06) * SR)):int((T[aw[i + 1] - 1][1] + .10) * SR)] for i in range(len(n))], w, laju, ck, f0(y))); print('     nada %.0f Hz' % c[-1][5])
        if not c: sys.exit(f'Babak {b + 1} tidak punya take yang layak: hapus babak{b + 1}_* di episodes lalu push ulang, atau pecah lebih pendek lewat vo_bagian.')
        C.append(c)
    nl = lambda K: sum(np.linalg.norm(a[2] - b[2]) for a, b in itertools.combinations(K, 2)) / max(1, len(K) - 1) + 60 * np.ptp([np.log(k[3]) for k in K]) + 9 * np.ptp([12 * np.log2(k[5]) for k in K]) + 2 * sum(k[4] for k in K); K = min(itertools.product(*C), key=nl); r = np.mean([k[3] for k in K]); print('dipakai:', [os.path.basename(k[0]) for k in K]); Y = [y for k in K for y in k[1]]; ep['_laju'] = [float(np.clip(r / k[3], .92, 1.08)) for k in K for _ in k[1]]
    md = np.exp(np.mean([np.log(k[5]) for k in K])); ep['_geser'] = [float(np.clip(-12 * np.log2(k[5] / md) - np.clip(.6 * 12 * np.log2(f0(z_) / k[5]), -1.3, 1.3), -2.3, 2.3)) for k in K for z_ in k[1]]; print('geser nada per babak:', [round(-12 * np.log2(k[5] / md), 1) for k in K])
    return Y, np.zeros(len(Y)), np.array([nada(y) for y in Y])
def main(ed, pub):
    global WANITA; ep = json.load(open(ed + '/episode.json')); WANITA = bool(ep.get('vo_wanita')); X = bagi(ep); G = [q for b in X for q in b]; D = suara_tokoh(ed, ep); M = [q[2].split() for q in G]; kata = [w for n in M for w in n]; akhir = set((np.cumsum([len(n) for n in M]) - 1).tolist()); awal = np.cumsum([0] + [len(n) for n in M]); H = []
    if len(X) > 1: return_babak = babak(ed, ep, M, X, bool(D))
    for p in sorted(glob.glob(f"{ed}/audio/{ep.get('vo_pilih', 'utuh_*')}.wav")) if len(X) == 1 else []:   # "vo_pilih": "utuh_12" = pakai rekaman itu saja
        y = baca(p); S = segmen(y); T, c = cocok_kunci(kata, S, akhir, awal, ep.get('vo_kunci')); Y = [y[max(0, int((T[awal[i]][0] - .06) * SR)):int((T[awal[i + 1] - 1][1] + .10) * SR)] for i in range(len(M))]; U = np.array([nada(q) for q in Y]); st = 12 * np.log2(U[:, 0] / np.nanmedian(U[:, 0])); laju = np.array([sum(map(syl, n)) / sum(e - s for s, e in segmen(q)) for n, q in zip(M, Y)])
        n = np.nanmax(st) - np.nanmin(st) + .4 * np.ptp(U[:, 1]) + 6 * laju.std() / laju.mean(); H.append((n, p, Y, st, U)); print(os.path.basename(p), 'beda nada %.1f semiton, keras %.1f dB, tempo ±%.0f%%, kecocokan %.1f -> nilai %.1f' % (np.ptp(st), np.ptp(U[:, 1]), 100 * laju.std() / laju.mean(), c, n)); print('   nada', np.round(st, 1).tolist())
    if len(X) > 1: Y, st, U = return_babak
    else: _, p, Y, st, U = min(H, key=lambda h: h[0]); print('dipakai:', os.path.basename(p))
    vo = float(ep.get('vo_speed', 1)); lj = ep.get('_laju') or [1] * len(Y); mp = float(ep.get('vo_max_pause', .35)); gb, tl, t = [], [], 0; ke = {q[:2]: i for i, q in enumerate(G)}; tegang = ep.get('mood') in ('horor', 'tegang')
    for i, sc in enumerate(ep['scenes']):
        z, W, N, siapa = np.zeros(0, np.float32), [], [], []
        for j, (_, _, teks) in enumerate(pecah(sc['narration'])):
            n = teks.split(); ini = np.zeros(int((SELA if j else LEAD) * SR), np.float32)
            if (i, j) in D:
                y, tk, ef = D[i, j]; v = ep['voices'][tk]; g = float(v.get('nada', 1.5 if tegang else 0)); k = 2 ** (g / 12); q = float(v.get('speed', vo)); y = y * 10 ** ((np.median(U[:, 1]) - keras(y) + v.get('keras', 0)) / 20)   # +1.5 semiton menebus efek nada berat di akhir, supaya tokoh tidak terdengar seperti narator
            else:
                u = ke[i, j]; y = Y[u]; ef = None; g = float(np.clip(-st[u], -1.5, 1.5)) if abs(st[u]) > 2.5 else (ep.get('_geser') or [0.] * len(Y))[u]; k = 2 ** (g / 12); q = vo * lj[u]; y = y * 10 ** ((np.median(U[:, 1]) - U[u, 1]) / 20)
            y = ff(y, (f'asetrate={int(SR * k)},aresample={SR},atempo={1 / k:.5f},' if abs(g) > .25 else '') + f'atempo={q}') if abs(g) > .25 or abs(q - 1) > .01 else y
            y = potong(y, mp, ini); w, _ = cocok(n, segmen(y), {len(n) - 1}) if D else (None, 0); siapa += [D[i, j][1] if (i, j) in D else None] * len(n)
            if ef:
                if ef not in EFEK: sys.exit(f'Efek suara "{ef}" tidak dikenal, pilih: ' + ', '.join(EFEK))
                kr = keras(y); y = ff(np.concatenate([y, np.zeros(int(.25 * SR), np.float32)]), (ep.get('efek_suara') or {}).get(ef) or EFEK[ef]); y = y * 10 ** ((kr - keras(y) - ((ep.get('turun_jauh') or 6) if ef == 'jauh' else 1)) / 20); y = np.tanh(y / .95) * .95   # filter membuang tenaga: kembalikan kerasnya supaya terdengar di HP
            if D: W += [[a + len(z) / SR, b + len(z) / SR] for a, b in w]
            z = np.concatenate([z, y]); N += n
        f = int(np.ceil((len(z) / SR + PAD + (PAD_LAST if i == len(ep['scenes']) - 1 else 0)) * FPS)); z = np.concatenate([z, np.zeros(f * SR // FPS - len(z), np.float32)])
        if not D: W, _ = cocok(N, segmen(z), {len(N) - 1})
        z, W, f = beri_jeda(z, W, N, sc, f); gb.append(z); tl.append(dict(id=sc['id'], audio=f"audio/{sc['id']}.wav", start=round(t / FPS, 3), frames=f, speech=round(W[-1][1], 3), words=[dict(w=w, s=round(a, 3), e=round(b, 3), **({'tokoh': k} if k else {})) for w, (a, b), k in zip(N, W, siapa)])); t += f
    x = np.concatenate(gb); r = .917
    if ep.get('mood') in ('horor', 'tegang') and ep.get('vo_efek', True): x = ff(x, f'asetrate={int(SR * r)},aresample={SR},atempo={1 / r:.4f},bass=g=5:f=140,treble=g=-2:f=6000,aecho=0.8:0.55:55|110:0.22|0.12')
    n = sum(map(len, gb)); x = np.pad(x, (0, max(0, n - len(x))))[:n]; k = np.abs(x) > .02; x *= .32 / np.sqrt((x[k] ** 2).mean()); x = np.tanh(x * 1.0 / .9) * .9; x = ff(x, 'acompressor=threshold=0.12:ratio=2:attack=15:release=250:makeup=1.2,alimiter=limit=0.84:level=false'); x = np.pad(x, (0, max(0, n - len(x))))[:n]; os.makedirs(pub + '/audio', exist_ok=True); a = 0; A = []
    import wave; bicara_tokoh = {ep['scenes'][i]['id'] for i, _ in D}   # beda nada hanya diukur di adegan narator
    for z, s in zip(gb, tl):
        q = x[a:a + len(z)]; a += len(z); A.append(nada(z)) if not any(k == s['id'] for k in bicara_tokoh) else None; w = wave.open(f"{pub}/{s['audio']}", 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(q, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
    json.dump(dict(fps=FPS, total_frames=t, scenes=tl), open(pub + '/timeline.json', 'w'), ensure_ascii=False, indent=1); A = np.array(A); print('HASIL %.1f detik | beda nada %.1f semiton | beda keras %.1f dB' % (t / FPS, 12 * np.log2(np.nanmax(A[:, 0]) / np.nanmin(A[:, 0])), np.ptp(A[:, 1])))
if __name__ == '__main__': main(*sys.argv[1:3])
