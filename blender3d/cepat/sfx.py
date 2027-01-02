"""Efek suara dari rekaman (earshot) + sfx-kit, volume selalu di bawah narasi.
python3 blender3d/cepat/sfx.py <set> video/<id>/public --es <folder wav earshot> --sk <klon sfx-kit>/sounds   -> <public>/audio.m4a
Daftar efek per episode: blender3d/<set>/efek.py, berisi fungsi efek(X) yang memanggil X.taruh / X.alas."""
import argparse, glob, importlib.util, json, os, subprocess, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000; FPS = 30; B_EFEK, B_KATA, B_ALAS = -7.5, -10.5, -14   # batas dB (RMS 150 md) terhadap suara orang
def baca(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()
def eq(x, lo=None, hi=None):
    if lo: x = sosfilt(butter(2, lo, 'high', fs=SR, output='sos'), x, axis=0)
    if hi: x = sosfilt(butter(2, hi, 'low', fs=SR, output='sos'), x, axis=0)
    return x
def rms(x, d=.15): k = int(d * SR); return np.sqrt(np.convolve((x ** 2).mean(1), np.ones(k) / k, 'same') + 1e-12)
dB = lambda v: 20 * np.log10(v + 1e-9)
class Campur:
    def __init__(s, st, V, es, sk):
        D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); s.V, s.es = V, es; s.rng = np.random.default_rng(3); s.kit = {os.path.basename(p)[:-4]: p for p in glob.glob(sk + '/*/*.wav')}; s.sy = {x['id']: x['sync']['at'] for x in json.load(open(os.path.join(sk, '..', 'sounds.json')))['sounds']}
        s.tl = json.load(open(V + '/timeline.json')); s.ep = json.load(open(V + '/episode.json')); R = json.load(open(f'{D}/{st}/rencana.json'))['shots']; s.K = json.load(open(f'{D}/{st}/kata.json')); s.cv = f = round(s.ep.get('cover_seconds', .8) * FPS) if s.ep.get('cover') else 0; s.A = {}
        for r in R: s.A[r['id']] = (f / FPS, r['n'] / FPS); f += r['n']
        s.N = f * SR // FPS; s.vo, s.fx, s.amb = (np.zeros((s.N, 2)) for _ in range(3)); f = s.cv
        for t in s.tl['scenes']: x = baca(f"{V}/{t['audio']}"); a = f * SR // FPS; x = x[:s.N - a]; s.vo[a:a + len(x)] += x; f += t['frames']
    def w(s, sh, k): return s.K[sh][k]
    def lama(s, sh, k):
        """Lama kata k (detik) di shot sh, supaya efek bisa ditaruh tepat sesudah kata itu selesai."""
        import re
        b = lambda q: re.sub(r'\W', '', q.lower()); return next(w['e'] - w['s'] for t in s.tl['scenes'] if t['id'] == sh[:3] for w in t['words'] if b(w['w']) == k)
    def ruang(s, x, d, wet, hi=3500): n = int(d * SR); t = np.arange(n) / SR; ir = eq(s.rng.standard_normal((n, 2)) * np.exp(-t * 6.9 / d)[:, None], 180, hi); ir /= np.sqrt((ir ** 2).sum(0)); o = np.stack([fftconvolve(x[:, c], ir[:, c]) for c in (0, 1)], 1) * wet; o[:len(x)] += x * (1 - wet * .5); return o
    def bunyi(s, n, db, nada=1, lo=None, hi=None, gema=None, pot=None, masuk=0, keluar=.05):
        x = baca(s.kit.get(n) or f'{s.es}/{n}.wav'); a = s.sy.get(n, 0) if n in s.kit else 0
        if nada != 1: i = np.linspace(0, len(x) - 1, int(len(x) / nada)); x = np.stack([np.interp(i, np.arange(len(x)), x[:, c]) for c in (0, 1)], 1); a /= nada
        if pot: x = x[int(pot[0] * SR):int(pot[1] * SR)]; a = 0
        x = eq(x, lo, hi); x = x / rms(x if len(x) > 7200 else np.pad(x, ((0, 7200), (0, 0)))).max() * 10 ** (db / 20)
        if masuk: m = int(masuk * SR); x[:m] *= np.linspace(0, 1, m)[:, None]
        m = min(len(x) // 2, int(keluar * SR)); x[-m:] *= np.linspace(1, 0, m)[:, None]; return (s.ruang(x, *gema) if gema else x), a
    def taruh(s, sh, t, n, db, pan=0, **k):
        """Efek n di detik t shot sh; db = keras sebelum batas (bisik -30, sedang -20, kejutan -12)."""
        x, y = s.bunyi(n, db, **k); a = int((s.A[sh][0] + t - y) * SR); x = x[max(0, -a):]; a = max(0, a); x = x[:s.N - a] * [min(1, 1 - pan), min(1, 1 + pan)]; s.fx[a:a + len(x)] += x
    def alas(s, s0, s1, n, db, naik=.8, turun=.8, **k):
        """Suasana menyambung dari awal shot s0 sampai akhir s1."""
        a = 0 if s.A[s0][0] <= s.cv / FPS else s.A[s0][0]; L = int((sum(s.A[s1]) - a + turun) * SR); x, _ = s.bunyi(n, db, **k); X = np.zeros((L, 2)); m = SR; p = 0
        while p < L:
            y = x.copy(); y[-m:] *= np.linspace(1, 0, m)[:, None] ** .5
            if p: y[:m] *= np.linspace(0, 1, m)[:, None] ** .5
            q = min(L - p, len(y)); X[p:p + q] += y[:q]; p += len(y) - m
        i, o, j = int(naik * SR), int(turun * SR), int(a * SR); X[:i] *= np.linspace(0, 1, i)[:, None]; X[-o:] *= np.linspace(1, 0, o)[:, None]; X = X[:s.N - j]; s.amb[j:j + len(X)] += X
    def selesai(s):
        e = rms(s.vo, .05); ada = e > .02; vr = np.sqrt((s.vo[ada] ** 2).mean()); k = int(.24 * SR); g = np.clip(np.convolve(ada.astype(float), np.ones(k) / k, 'same') * 1.6, 0, 1); hal = lambda v, d=.06: np.convolve(v, np.ones(int(d * SR)) / int(d * SR), 'same')
        def batas(x, b): L = vr * 10 ** (b / 20); q = np.minimum(1, L / rms(x)); m = int(.05 * SR); p = np.pad(q, (0, -len(q) % m), constant_values=1).reshape(-1, m).min(1); p = np.minimum(np.minimum(p, np.r_[1, p[:-1]]), np.r_[p[1:], 1]); return x * hal(np.repeat(p, m)[:len(q)])[:, None]
        s.fx = batas(s.fx * (10 ** ((-6 - 6 * g) / 20))[:, None], B_EFEK + (B_KATA - B_EFEK) * g - .3); s.amb = batas(s.amb * (10 ** (-3 * g / 20))[:, None], B_ALAS - .3)
        h = [dB(rms(s.fx).max() / vr), dB(rms(s.fx)[g > .98].max() / vr), dB(rms(s.amb).max() / vr)]; print('thd suara: efek terkeras %.1f dB | saat ada kata %.1f | suasana %.1f' % tuple(h)); assert h[0] < -7 and h[1] < -10 and h[2] < -13, 'SFX terlalu keras'
        m = baca(s.V + '/audio/bgm.wav'); b = .2; mg = np.zeros(s.N); f = s.cv; pr = None
        for q, t in zip(s.ep['scenes'], s.tl['scenes']):
            l = {'hening': 0, 'redup': b * .35}.get(q.get('music'), b); i, j = f * SR // FPS, (f + t['frames']) * SR // FPS; mg[i:j] = l
            if pr is not None and pr != l: r = int(.27 * SR); mg[i:i + r] = np.linspace(pr, l, r)
            pr = l; f += t['frames']
        o = s.vo + s.fx + s.amb; i = s.cv * SR // FPS; m = m[:s.N - i]; o[i:i + len(m)] += m * mg[i:i + len(m), None]; subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', '-', '-af', 'alimiter=limit=0.89:level=false', '-c:a', 'aac', '-b:a', '256k', s.V + '/audio.m4a'], input=o.astype(np.float32).tobytes(), check=True); print('AUDIO %.2f detik' % (s.N / SR))
        for n, (a, d) in s.A.items(): i, j = int(a * SR), int((a + d) * SR); print(n, 'efek %.0f alas %.0f' % (dB(rms(s.fx[i:j]).max() / vr), dB(rms(s.amb[i:j]).max() / vr)), end=' | ')
if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('set'); p.add_argument('V'); p.add_argument('--es', required=True); p.add_argument('--sk', required=True); a = p.parse_args(); X = Campur(a.set, a.V, a.es, a.sk); q = importlib.util.spec_from_file_location('efek', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), a.set, 'efek.py')); m = importlib.util.module_from_spec(q); q.loader.exec_module(m); m.efek(X); X.selesai(); import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import detik; detik.tambah(a.V)
