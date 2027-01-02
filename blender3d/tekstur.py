"""Tekstur padat buatan sendiri (tanpa unduhan, bebas lisensi): tembok mengelupas, papan kayu, ubin, plafon lembap, rajutan, denim, kulit, tanah.
from tekstur import peta;  d, h = peta('tembok')   -> path gambar warna dan gambar tinggi (dibuat sekali, lalu diambil dari cache). Semua menyambung mulus saat diulang."""
import os, numpy as np, cv2
C = os.environ.get('TEKSTUR', '/tmp/tekstur_ag'); N = 2048
def derau(seed, b=1.8, fx=1, fy=1, lo=0, hi=1e9, n=N):
    """Derau berulang mulus 0..1. b = kehalusan; fx/fy > 1 = memanjang di arah itu; lo/hi = batas frekuensi."""
    g = np.random.default_rng(seed); kx = np.fft.rfftfreq(n, 1 / n)[None]; ky = np.fft.fftfreq(n, 1 / n)[:, None]; k = np.hypot(kx * fx, ky * fy); k[0, 0] = 1; a = k ** -b * (k >= lo) * (k <= hi); a[0, 0] = 0; z = np.fft.irfft2(a * np.exp(2j * np.pi * g.random(a.shape)), (n, n)); z -= z.mean(); return np.clip(z / (z.std() * 5) + .5, 0, 1).astype(np.float32)
s_ = lambda x, a, b: np.clip((x - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((x - a) / (b - a), 0, 1))
def campur(a, b, w): return a * (1 - w[..., None]) + b * w[..., None]
W = lambda *c: np.array(c, np.float32)
def kabur(x, s): p = int(s * 3) + 1; return cv2.GaussianBlur(cv2.copyMakeBorder(x, p, p, p, p, cv2.BORDER_WRAP), (0, 0), s)[p:-p, p:-p]
def retak(seed, n=26, tebal=1.6):
    """Garis retak: tepi sel Voronoi yang dibelokkan derau, hanya muncul di sebagian tempat."""
    g = np.random.default_rng(seed); P = g.random((n, 2)) * N; Y, X = np.mgrid[0:N, 0:N].astype(np.float32); X = X + (derau(seed + 1, 1.7, lo=3) - .5) * 420; Y = Y + (derau(seed + 2, 1.7, lo=3) - .5) * 420; a = np.full((N, N), 1e9, np.float32); b = a.copy()
    for p in P: dx = np.abs(X - p[0]) % N; dy = np.abs(Y - p[1]) % N; d = np.hypot(np.minimum(dx, N - dx), np.minimum(dy, N - dy)); b = np.where(d < a, a, np.minimum(b, d)); a = np.minimum(a, d)
    return np.clip(1 - (b - a) / (tebal * 2 * (.4 + 1.2 * derau(seed + 3, 1.2, lo=6))), 0, 1) * s_(derau(seed + 4, 2.0), .50, .60)
def tembok(cat=(176, 122, 84), dasar=(120, 116, 104), lepas=.30, seed=1):
    a = derau(seed, 1.75, lo=2) * .75 + derau(seed + 5, 1.25, lo=10) * .25; t = np.quantile(a, lepas); m = s_(a, t - .004, t + .004); tepi = np.clip(m - kabur(m, 7), 0, 1); dalam = np.clip(kabur(m, 12) - m, 0, 1); bt = derau(seed + 7, 1.0, lo=4); bt2 = derau(seed + 8, .35, lo=60); r = retak(seed + 10) * m; no = derau(seed + 20, 2.0); al = derau(seed + 21, 1.8, .14, 1, lo=2)
    p = W(*cat) * (.74 + .52 * (no * .55 + al * .45))[..., None] * (.95 + .10 * bt2)[..., None]; p = campur(p, p * W(.55, .52, .42), s_(al, .50, .85) * .8); d = W(*dasar) * (.45 + 1.0 * bt)[..., None] * (.80 + .4 * bt2)[..., None]; d = campur(d, d * W(.62, .56, .44), s_(no, .5, .62)); c = campur(d, p, m); c = campur(c, c * 1.35 + 10, tepi * .9); c = campur(c, c * .42, dalam * .9); c = campur(c, c * .22, r); h = .42 * m + .20 * bt * (1 - m) + .10 * bt2 * (1 - m) + .04 * bt2 * m + .06 * no + .10 * tepi - .30 * r; return c, h
def papan(warna=(126, 82, 48), baris=9, seed=3, sambung=2.2):
    Y, X = np.mgrid[0:N, 0:N].astype(np.float32); g = np.random.default_rng(seed); H = N / baris; i = (Y // H).astype(int); v = (Y % H) / H; ge = derau(seed, 1.35, 1, .045, lo=2); gh = derau(seed + 1, .8, 1, .02, lo=20); lb = derau(seed + 2, 1.9, 1, .16, lo=1); c = np.zeros((N, N, 3), np.float32); h = np.zeros((N, N), np.float32)
    of = g.random(baris) * N; sh = g.integers(0, N, baris); L = N / sambung; k = ((X + of[i]) % N // L).astype(int); u = ((X + of[i]) % N % L) / L; T = g.uniform(.66, 1.22, (baris, 8))[i, k]; hu = g.uniform(-.06, .06, (baris, 8))[i, k]; R = np.stack([np.roll(ge[int(b * H):int((b + 1) * H) + 1], sh[b], 1)[:int(np.ceil((b + 1) * H)) - int(np.ceil(b * H))] if 0 else 0 for b in range(0)]) if 0 else ge
    cin = .5 + .5 * np.sin((lb * 46 + v * 7 + T * 40)); serat = .50 * R + .26 * gh + .24 * cin; f = W(*warna) * (T * (.42 + 1.12 * serat))[..., None]; f[..., 0] *= 1 + hu; f[..., 2] *= 1 - hu; cl = np.minimum(np.minimum(v, 1 - v) * H, np.minimum(u, 1 - u) * L); ce = 1 - s_(cl, 3, 9); pud = s_(derau(seed + 9, 1.8), .52, .70); f = campur(f, W(120, 108, 92) * (.5 + serat * .8)[..., None], pud * .35); f = campur(f, f * .10, ce); gr = s_(gh, .66, .74) * .5; f = campur(f, f * .35, gr); return f, .55 * (1 - ce) + .30 * serat - .15 * gr + .10 * (T - .9)
def ubin(warna=(120, 58, 46), n=10, seed=5, nat=(52, 44, 38)):
    Y, X = np.mgrid[0:N, 0:N].astype(np.float32); g = np.random.default_rng(seed); H = N / n; w1, w2 = (derau(seed + 1, 1.2, lo=8) - .5) * 9, (derau(seed + 2, 1.2, lo=8) - .5) * 9; i, j = (Y // H).astype(int), (X // H).astype(int); u, v = ((X % H) + w1), ((Y % H) + w2); e = np.minimum(np.minimum(u, H - u), np.minimum(v, H - v)); m = s_(e, 5, 10); T = g.uniform(.72, 1.2, (n, n))[i, j]; b1, b2 = derau(seed + 3, 1.5), derau(seed + 4, .7, lo=20); k = retak(seed + 6, 30, 1.1); f = W(*warna) * (T * (.55 + .9 * b1) * (.86 + .28 * b2))[..., None]; deb = s_(derau(seed + 8, 1.9), .5, .68); f = campur(f, W(118, 100, 84) * (.6 + .6 * b2)[..., None], deb * .30); f = campur(W(*nat) * (.6 + .8 * b2)[..., None], f, m); f = campur(f, f * .3, k * m); return f, .8 * m + .10 * b1 + .05 * b2 - .25 * k + .06 * g.random((n, n))[i, j]
def plafon(seed=9): c, h = tembok((108, 100, 82), (64, 58, 46), .10, seed); a = derau(seed + 40, 2.1); s = s_(a, .42, .5) * (1 - s_(a, .5, .60)); c = campur(c, c * W(.50, .38, .24), np.clip(s * 1.1 + s_(a, .55, .72) * .6, 0, 1)); return c, h
def rajut(warna=(150, 104, 52), kolom=46, seed=11, rusuk=False):
    Y, X = np.mgrid[0:N, 0:N].astype(np.float32); u = X / N * kolom; fu = u % 1 - .5; v = Y / N * kolom * 1.35; b = derau(seed, 1.4, lo=6); f2 = derau(seed + 1, .2, lo=150)
    if rusuk: g = np.cos(fu * 2 * np.pi) * .5 + .5; h = g ** .7 * .85 + .10 * np.sin(v * 2 * np.pi * 1.4) * g
    else: vv = (v - np.abs(fu) * 1.5) % 1 - .5; h = np.clip(1 - (vv / .46) ** 2, 0, 1) * np.clip(1 - ((np.abs(fu) - .25) / .27) ** 2, 0, 1)
    c = W(*warna) * (.40 + .72 * h ** .8)[..., None] * (.84 + .32 * b)[..., None] * (.86 + .28 * f2)[..., None]; return c, h * .85 + .15 * f2
def denim(warna=(50, 62, 86), seed=13): Y, X = np.mgrid[0:N, 0:N].astype(np.float32); t = np.sin((X + Y) / N * 2 * np.pi * 190) * .5 + .5; a = derau(seed, .6, 1, .1, lo=20); b = derau(seed + 1, 1.7); return W(*warna) * (.55 + .35 * t + .5 * a + .45 * (b - .5))[..., None], .6 * t + .4 * a
def katun(warna=(200, 192, 174), seed=15): Y, X = np.mgrid[0:N, 0:N].astype(np.float32); t = (np.sin(X / N * 2 * np.pi * 240) * np.sin(Y / N * 2 * np.pi * 240)) * .5 + .5; b, d = derau(seed, 1.8), derau(seed + 1, .3, lo=100); return W(*warna) * (.80 + .10 * t + .22 * (b - .5) + .10 * d)[..., None], .5 * t + .35 * d
def kulit(seed=17):
    """Pengali warna kulit (netral = 200): belang halus kemerahan, bintik, pori."""
    a, b, p = derau(seed, 1.7, lo=3), derau(seed + 1, 1.1, lo=16), derau(seed + 2, .05, lo=170, hi=520); bt = s_(derau(seed + 3, .3, lo=70, hi=260), .80, .90); c = W(200, 200, 200) * (.93 + .14 * b)[..., None]; c = campur(c, c * W(1.05, .90, .87), s_(a, .35, .85) * .7); c = campur(c, c * W(.72, .60, .52), bt * .28); return c * (.97 + .06 * p)[..., None], .60 * p + .25 * b
def tanah(seed=19): a, b, d = derau(seed, 1.6), derau(seed + 1, .9, lo=10), derau(seed + 2, .3, lo=80); k = s_(d, .66, .78); c = W(92, 74, 52) * (.40 + .8 * a + .5 * (b - .3))[..., None]; return campur(c, W(150, 138, 120) * (.6 + .6 * d)[..., None], k * .5), .5 * a + .3 * b + .3 * k
JENIS = dict(tembok=tembok, papan=papan, ubin=ubin, plafon=plafon, rajut=rajut, denim=denim, katun=katun, kulit=kulit, tanah=tanah)
def peta(jenis, **k):
    os.makedirs(C, exist_ok=True); n = f'{C}/{jenis}_' + '_'.join(f'{a}{v}' for a, v in sorted(k.items())).translate(str.maketrans('', '', ' (),[]\'')); d, h = n + '_w.jpg', n + '_t.png'
    if not os.path.exists(h): c, t = JENIS[jenis](**k); t = (t - t.min()) / (t.max() - t.min()); cv2.imwrite(d, np.clip(c, 0, 255).astype(np.uint8)[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 94]); cv2.imwrite(h, (t * 65535).astype(np.uint16))
    return d, h
