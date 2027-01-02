"""Warna, vignette, grain, subtitle, sampul: pengganti Remotion yang jauh lebih cepat (cv2). Tampilan mengikuti mesin v2."""
import cv2, numpy as np, json, math, os, random, re, subprocess
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); W, H = 1080, 1920; FPS = 30
def font(n, s): return ImageFont.truetype(f'{D}/fonts/Poppins-{n}.ttf', s)
def teks(t, f, warna, garis, bayang, by, sp=0):
    """RGBA (premultiplied float32) teks dengan garis tepi + bayangan."""
    w = int(f.getlength(t)) + 2 * garis + 12 + sp * len(t); h = int(f.size * 1.5) + 2 * garis + by; o = Image.new('RGBA', (w, h), (0, 0, 0, 0)); x, y = garis + 4, garis
    def tulis(d, xy, **k):
        if not sp: d.text(xy, t, font=f, **k); return
        cx = xy[0]
        for c in t: d.text((cx, xy[1]), c, font=f, **k); cx += f.getlength(c) + sp
    s = Image.new('RGBA', (w, h), (0, 0, 0, 0)); tulis(ImageDraw.Draw(s), (x, y + by), fill=(0, 0, 0, int(255 * bayang)), stroke_width=garis, stroke_fill=(0, 0, 0, int(255 * bayang))); o = Image.alpha_composite(o, s); l = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(l)
    if garis: tulis(d, (x, y), fill=(17, 17, 17), stroke_width=garis, stroke_fill=(17, 17, 17))
    tulis(d, (x, y), fill=warna); return Image.alpha_composite(o, l)
def n_tokoh(L, x):
    """Benar kalau kata sesudah x diucapkan orang lain: subtitle dipotong di pergantian pembicara."""
    i = next(i for i, w in enumerate(L) if w is x); return i + 1 < len(L) and L[i + 1].get('tokoh') != x.get('tokoh')
def pre(im): a = np.asarray(im).astype(np.float32); al = a[..., 3:] / 255; return (a[..., 2::-1] * al, 1 - al)     # BGR premultiplied
def tempel(img, p, x, y, op=1.0):
    c, k = p; h, w = c.shape[:2]; x, y = int(round(x)), int(round(y)); x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    s = (slice(y0 - y, y1 - y), slice(x0 - x, x1 - x)); r = img[y0:y1, x0:x1]; cc, kk = c[s], k[s]
    if op < 1: cc = cc * op; kk = 1 - (1 - kk) * op
    img[y0:y1, x0:x1] = np.clip(r * kk + cc, 0, 255).astype(np.uint8)
def ekor(ep):
    """Frame tambahan setelah narasi habis: hitung mundur + kartu ajakan (hanya kalau episode punya "pilihan")."""
    p = ep.get('pilihan'); k = ep.get('tamat')   # "tamat": {"teks": "TAMAT", "detik": 3} = kartu gelap penutup, hening
    return round((p.get('hitung', 5) + p.get('kartu', 4)) * FPS) if p else round(k.get('detik', 3) * FPS) if k else 0
def judul_part(ep):
    """Judul + nomor part untuk watermark. Part dari "part", atau dari ujung judul ("Sandal Terbalik — Part 1"). "judul_pendek" dipakai kalau judulnya panjang."""
    j = ep.get('title', ''); m = re.search(r'\W*\bpart\s*(\w+)\)?\s*$', j, re.I); return ep.get('judul_pendek') or (j[:m.start()] if m else j).strip(), ep.get('part') or (m[1] if m else None)
def tanda(w, judul, part):
    f, g, h = font('Bold', 28), font('ExtraBold', 28), font('Bold', 34); L = ['']
    for k in judul.split():
        if L[-1] and h.getlength(L[-1] + ' ' + k) > 640: L.append(k)
        else: L[-1] = (L[-1] + ' ' + k).strip()
    if len(L) > 2: L = [L[0], L[1] + '…']
    o = Image.new('RGBA', (760, 52 + 44 * len(L) + 12), (0, 0, 0, 0)); a = teks(w, f, (255, 255, 255), 0, .8, 2, 5); o.alpha_composite(a, (4, 0)); x = 4 + a.size[0] + 4
    if part: t = f'PART {part}'; n = int(g.getlength(t)); d = ImageDraw.Draw(o); d.rounded_rectangle((x, 3, x + n + 28, 43), 10, fill=(190, 24, 24, 255)); d.text((x + 14 + n / 2, 23), t, font=g, fill=(255, 255, 255), anchor='mm')
    for i, l in enumerate(L): o.alpha_composite(teks(l, h, (255, 255, 255), 0, .8, 3), (4, 46 + 44 * i))
    return o
class Komposit:
    def __init__(s, V, terang=1.55, fx=None):
        s.ep = json.load(open(V + '/episode.json')); s.tl = json.load(open(V + '/timeline.json'))['scenes']; s.gelap = s.ep.get('mood') in ('horor', 'tegang'); s.c = {}; s.hangat = s.ep.get('nada') == 'hangat'; terang = 1.5 if s.hangat else terang; s.sifat = {h['background_variant']: h for q in s.ep['scenes'] for h in q.get('shots', [])}   # sifat shot: "cctv": {jam, tempat, cam}, "mulut": true
        s.cover = round(s.ep.get('cover_seconds', .8) * FPS) if s.ep.get('cover') else 0; s.awal = {}; a = s.cover
        for t in s.tl: s.awal[t['id']] = a; a += t['frames']
        s.pil = s.ep.get('pilihan'); s.ekor = ekor(s.ep); s.belah = bool(s.pil) and isinstance(s.pil['a'], dict); s.idpil = s.tl[-1]['id'] if s.pil else None; assert not s.pil or s.pil.get('adegan', s.idpil) == s.idpil, 'adegan pilihan harus adegan terakhir'; s.nakhir = s.tl[-1]['frames']; s.total = a + s.ekor; s.lut = np.clip(np.arange(256) * terang, 0, 255).astype(np.uint8)
        if s.gelap:
            L = np.array([.213, .715, .072]); I = np.eye(3); sat = .62 * I + .38 * np.ones((3, 1)) * L; h = math.radians(-10); hue = np.ones((3, 1)) * L + math.cos(h) * (I - np.ones((3, 1)) * L) + math.sin(h) * np.array([[-.213, -.715, .928], [.143, .140, -.283], [-.787, .715, .072]]); mul = np.diag(1 - .3 + .3 * np.array([0x16, 0x32, 0x4a]) / 255); s.M = {}
            if s.hangat: sat = .80 * I + .20 * np.ones((3, 1)) * L; hue = I; mul = np.diag([1.05, 1.0, .92])   # kejadian SEKARANG: kuning hangat dan terang
            for d in (1, .78, .55) if not s.hangat else (1, .97, .93): A = mul @ hue @ (np.eye(3) * .93 * d) * 1.18 @ sat; b = mul @ hue @ np.full(3, (.5 - .5 * 1.18) * 255 * .93 * d); m = np.hstack([A, b[:, None]]); s.M[d] = np.vstack([np.append(m[2 - i, 2::-1], m[2 - i, 3]) for i in range(3)])
            y = np.linspace(0, 1, H)[:, None]; g = 1 - np.maximum(np.interp(y, [0, .34], [.45, 0]), np.interp(y, [.70, 1], [0, .5])); xx, yy = np.meshgrid((np.arange(W) - W * .5) / (W * .75), (np.arange(H) - H * .48) / (H * .60)); r = np.clip((np.sqrt(xx * xx + yy * yy) - .45) / .55, 0, 1); s.vig = [cv2.merge([(255 * g * (1 - r * b)).astype(np.uint8)] * 3) for b in np.linspace(.74, .90, 9) * (.45 if s.hangat else 1)]; s.vig = [cv2.addWeighted(v, .6, np.full_like(v, 255), .4, 0) for v in s.vig] if s.hangat else s.vig
            F = fx or os.path.join(V, 'fx'); s.grain = []
            for i in range(4):
                q = cv2.imread(f'{F}/grain_{i}.png', -1); al = q[..., 3:] / 255 if q.ndim == 3 and q.shape[2] == 4 else 1; q = (q if q.ndim == 3 else q[..., None])[..., :3] * al * .16; q = cv2.resize(np.broadcast_to(q, q.shape[:2] + (3,)).astype(np.float32), (1280, 2120)); s.grain.append((np.round(255 - q).astype(np.uint8), np.round(q).astype(np.uint8)))
        s.judul, s.part = judul_part(s.ep); s.wm = pre(tanda(s.ep['watermark'], s.judul, s.part)) if s.ep.get('watermark') else None; s.tenang = next(f for f in range(2, 400, 2) if random.Random(f'pilihan-fl-{f // 2}').random() > .07); s.f82 = font('ExtraBold', 82); s.pot = {}
        for t in s.tl:
            C, cur = [], []
            for x in t['words']:
                cur.append(x)
                if len(cur) == 3 or n_tokoh(t['words'], x) or re.search(r'[.,!?;:]$', x['w']) or len(' '.join(['[object Object]'] * len(cur))) > 16 and len(cur) >= 2: C.append(cur); cur = []
            if cur:
                if len(cur) == 1 and C and len(C[-1]) < 3 and C[-1][-1].get('tokoh') == cur[0].get('tokoh'): C[-1] += cur
                else: C.append(cur)
            s.pot[t['id']] = C
    def warna(s, im, f, seed, atmos=None):
        """im BGR ukuran bebas -> 1080x1920 dengan gaya akhir."""
        im = cv2.resize(cv2.LUT(im, s.lut), (W, H), interpolation=cv2.INTER_CUBIC)
        if not s.gelap: return im
        r = random.Random(f'{seed}-fl-{f // 2}').random(); im = cv2.transform(im, s.M[(.93 if s.hangat else .55) if r < .035 else (.97 if s.hangat else .78) if r < .07 else 1]); f = f if atmos is None else atmos
        b = .82 + .08 * math.sin(f / 38); im = cv2.multiply(im, s.vig[int(round((b - .74) / .02))], scale=1 / 255); g = random.Random(f'{seed}-g-{f}'); inv, q = s.grain[g.randrange(4)]; x, y = g.randrange(200), g.randrange(200); return cv2.add(cv2.multiply(im, inv[y:y + H, x:x + W], scale=1 / 255), q[y:y + H, x:x + W])
    def cctv(s, im, f, seed, c, tulis=True):
        """Gambar rekaman CCTV: hijau satu warna, garis pindai, jam, dan tulisan besar "1 MENIT LAGI". c = {jam, tempat, cam, jam_besar}."""
        g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY); g = cv2.resize(g, (W, H), interpolation=cv2.INTER_CUBIC); k = ('lut_c',)
        if k not in s.c:
            x = np.arange(256) / 255; y = np.clip((x * 1.55) ** .72 * .94 + .055, 0, 1); s.c[k] = np.stack([y * .36 + .30 * y ** 5, y, y * .30 + .38 * y ** 5], -1).clip(0, 1) * 255; s.c[k] = s.c[k].astype(np.uint8)[None]
            p = np.full((H, 1, 1), 1.0); p[::6] = p[1::6] = .80; yy, xx = np.mgrid[-1:1:H * 1j, -1:1:W * 1j]; s.c['pindai'] = np.repeat((255 * p * (1 - .30 * np.clip(xx ** 2 * .6 + yy ** 2 * .7, 0, 1))[..., None]), 3, 2).astype(np.uint8)
        o = cv2.LUT(cv2.merge([g] * 3), s.c[k]); r = random.Random(f'{seed}-c-{f // 2}'); y = (f * 9) % (H + 300) - 150; a, b = max(0, y), min(H, y + 110)
        if b > a: o[a:b] = cv2.convertScaleAbs(o[a:b], alpha=1.10, beta=5)      # pita terang yang merambat turun
        o = cv2.multiply(o, s.c['pindai'], scale=1 / 255); inv, q = s.grain[r.randrange(4)]; x, y = r.randrange(200), r.randrange(200); o = cv2.add(cv2.multiply(o, inv[y:y + H, x:x + W], scale=1 / 255), q[y:y + H, x:x + W] // 2)
        if tulis:
            F = font('ExtraBold', 118); t = '1 MENIT LAGI'; k = 'cc1'
            if k not in s.c: s.c[k] = pre(teks(t, F, (214, 255, 220), 9, .6, 8)); s.c['cc2'] = pre(teks(f"CAM {c.get('cam', 2)}  {c['tempat']}", font('Bold', 40), (190, 255, 200), 4, .4, 3))
            tempel(o, s.c[k], W / 2 - F.getlength(t) / 2 - 13, 262); tempel(o, pre(teks(f"CAM {c.get('cam', 2)}  {c['tempat']}", font('Bold', 40), (190, 255, 200), 4, .4, 3)), 60, 440)
            z = 1 + (.04 * math.sin(f / 5) if c.get('jam_besar') else 0); J = font('ExtraBold', int((250 if c.get('jam_besar') else 74) * z)); n = J.getlength(c['jam']); tempel(o, pre(teks(c['jam'], J, (214, 255, 220), 8 if c.get('jam_besar') else 5, .5, 5)), W - 70 - n, 560 if c.get('jam_besar') else 424)
            if f % 30 < 18: cv2.circle(o, (int(W - 100 - n) if not c.get('jam_besar') else W - 90, 474), 15, (40, 40, 235), -1, cv2.LINE_AA)
        return o
    def kata(s, t, w, on, tk=False):
        k = (w, on, tk)
        if k not in s.c:
            f = font('ExtraBold', 87) if on else s.f82; s.c[k] = (pre(teks(w, f, ((255, 160, 20) if tk else (255, 58, 58) if s.gelap else (255, 225, 77)) if on else ((255, 205, 96) if tk else (241, 237, 230) if s.gelap else (255, 255, 255)), 7, .35, 8)), s.f82.getlength(w), f.getlength(w))
        return s.c[k]
    def subtitle(s, im, idx, t):
        C = s.pot[idx]; i = next((k for k, c in enumerate(C) if c[0]['s'] - .05 <= t < (C[k + 1][0]['s'] if k + 1 < len(C) else c[-1]['e'] + .4) - .05), -1)
        if i < 0: return
        K = [(re.sub(r'[.,;:]$', '', w['w']).upper(), w['s'] <= t < min(w['e'] + .08, C[i][k + 1]['s'] if k + 1 < len(C[i]) else 1e9), bool(w.get('tokoh'))) for k, w in enumerate(C[i])]; baris, lb = [[]], [0]
        for w, on, tk in K:
            n = s.f82.getlength(w)
            if baris[-1] and lb[-1] + 22 + n > 960: baris.append([]); lb.append(0)
            lb[-1] += n + (22 if baris[-1] else 0); baris[-1].append((w, on, n, tk))
        lh = 92; y0 = H - 300 - lh * len(baris)
        for j, b in enumerate(baris):
            x = (W - lb[j]) / 2
            for ps in (False, True):
                q = x
                for w, on, n, tk in b:
                    if on == ps:
                        p, _, n2 = s.kata(t, w, on, tk); dx, dy = (math.sin(t * 60) * 2, math.cos(t * 47) * 2) if on and s.gelap else (0, 0); tempel(im, p, q - (n2 - n) / 2 - 11 + dx, y0 + j * lh - 7 - 16 - (3 if on else 0) + dy)
                    q += n + 22
    def frame(s, im, idx, f, kilat=0, sid=None):
        """f = frame di dalam adegan idx."""
        cc = s.sifat.get(sid, {}).get('cctv'); o = s.cctv(im, f, idx, cc) if cc else s.warna(im, f, idx)
        if kilat > 0: o = cv2.addWeighted(o, 1 - kilat, np.full_like(o, 255), kilat, 0)
        s.subtitle(o, idx, f / FPS)
        s.cap(o)
        e = s.ep.get('hasil')   # hasil vote part sebelumnya, tampil di awal: "hasil": {"teks": "PILIHAN KALIAN: A", "detik": 3}
        if e and idx == s.tl[0]['id'] and f < e.get('detik', 3) * FPS: fo = font('ExtraBold', 58); tempel(o, pre(teks(e['teks'], fo, (255, 74, 74), 7, .5, 5)), W / 2 - fo.getlength(e['teks']) / 2 - 11, 330, min(1, (f + 2) / 8))
        return o
    def label(s, huruf, L):
        """Kotak huruf + nama pilihan."""
        k = 'pil' + huruf + '|'.join(L)
        if k not in s.c:
            f, g = font('ExtraBold', 100), font('ExtraBold', 62); w = int(max(g.getlength(t.upper()) for t in L)) + 200; h = max(150, 68 * len(L) + 20); o = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(o); y = (h - 140) // 2
            d.rounded_rectangle((0, y, 140, y + 140), 18, fill=(198, 24, 24, 255)); d.text((70, y + 68), huruf, font=f, fill=(255, 255, 255), anchor='mm')
            for i, t in enumerate(L): d.text((172, h / 2 + (i - (len(L) - 1) / 2) * 68), t.upper(), font=g, fill=(241, 237, 230), anchor='lm', stroke_width=6, stroke_fill=(17, 17, 17))
            s.c[k] = pre(o)
        return s.c[k]
    def layar_pilihan(s, G, f):
        """Adegan pilihan: gambar DIAM (freeze) selama A/B dibacakan dan hitung mundur, lalu kartu ajakan. G = [(gambar, frame mulai)], f = frame sejak adegan itu mulai.
        Dua bentuk: kartu A/B di atas gambar ("a": ["BARIS", ..]) atau layar terbelah ("a": {"shot": .., "teks": [..]})."""
        p = s.pil; nh = round(p.get('hitung', 5) * FPS); q = f - s.nakhir
        if q >= nh:   # kartu ajakan
            o = np.full((H, W, 3), 9, np.uint8); u = q - nh; L = p.get('lanjut') or (f'Part {int(s.part) + 1}' if str(s.part).isdigit() else 'part berikutnya')
            for i, (t, z, c, y) in enumerate((('TULIS A ATAU B', 96, (241, 237, 230), 740), ('DI KOMENTAR', 96, (241, 237, 230), 850), (p.get('ajakan') or f'Suara terbanyak jadi {L}', 48, (255, 74, 74), 1020))): fo = font('ExtraBold' if z > 60 else 'Bold', z); tempel(o, pre(teks(t, fo, c, 0, .5, 3)), W / 2 - fo.getlength(t) / 2 - 4, y, min(1, max(0, (u - 4 - (0, 0, 12)[i]) / 8)))
            s.cap(o); return o
        beku = lambda k, im: s.c.setdefault(('beku', k), s.warna(im, s.tenang, 'pilihan'))
        if s.belah:
            b_ = lambda x: re.sub(r'\W', '', x.lower()); on = [next((round(w['s'] * FPS) for w in s.tl[-1]['words'] if b_(w['w']) == b_(p[k].get('kata', ''))), 0) for k in 'ab']; o = np.empty((H, W, 3), np.uint8)
            for i, k in enumerate('ab'):
                y = int(np.clip(H * p[k].get('fokus', .5) - H / 4, 0, H // 2)); o[i * H // 2:(i + 1) * H // 2] = cv2.convertScaleAbs(beku(k, G[i][0])[y:y + H // 2], alpha=.35 + .65 * min(1, max(0, (f - on[i]) / 8)))
            for i, k in enumerate('ab'): tempel(o, s.label(k.upper(), p[k]['teks']), 60, (330, H // 2 + 150)[i], min(1, max(0, (f - on[i]) / 8)))
            cv2.rectangle(o, (0, H // 2 - 4), (W, H // 2 + 4), (24, 24, 198), -1); cy = H // 2
        else: k = max(i for i, g in enumerate(G) if g[1] <= f); o = beku(k, G[k][0]).copy(); s.pilihan(o, s.idpil, f / FPS); cy = 790
        if q < 0: s.subtitle(o, s.idpil, f / FPS)
        else:   # jam hitung mundur: cincin habis dalam 1 putaran, angka berdenyut tiap detik
            d = q / FPS; r = 118; n = max(1, math.ceil(p.get('hitung', 5) - d - 1e-6)); l = o.copy(); cv2.circle(l, (W // 2, cy), r + 26, (10, 10, 10), -1, cv2.LINE_AA); o = cv2.addWeighted(l, .82, o, .18, 0); cv2.circle(o, (W // 2, cy), r, (60, 60, 60), 14, cv2.LINE_AA); cv2.ellipse(o, (W // 2, cy), (r, r), -90, 0, 360 * (1 - q / nh), (40, 40, 225), 14, cv2.LINE_AA)
            fo = font('ExtraBold', int(126 * (1 + .22 * max(0, 1 - d % 1 / .25)))); im = Image.new('RGBA', (240, 240), (0, 0, 0, 0)); ImageDraw.Draw(im).text((120, 120), str(n), font=fo, fill=(255, 255, 255), anchor='mm'); tempel(o, pre(im), W / 2 - 120, cy - 120)
        s.cap(o); return o
    def tamat(s, f):
        o = np.full((H, W, 3), 6, np.uint8); fo = font('ExtraBold', 128); t = s.ep['tamat'].get('teks', 'TAMAT'); im = teks(t, fo, (241, 237, 230), 0, .5, 3, 14); tempel(o, pre(im), W / 2 - (fo.getlength(t) + 14 * (len(t) - 1)) / 2 - 4, 850, min(1, max(0, (f - 8) / 20))); s.cap(o); return o
    def cap(s, o):
        """Watermark kiri atas sepanjang video: ARSIP GELAP · PART n, lalu judul."""
        if s.wm: tempel(o, s.wm, 52, 128, .62)
    def pilihan(s, o, idx, t):
        """Layar pilihan A/B di atas gambar; kartu menyala di katanya, dua-duanya menyala di akhir. episode.json: "pilihan": {adegan, a:[baris], a_at, b:[baris], b_at}"""
        c = s.ep['pilihan']; b = lambda q: re.sub(r'\W', '', q.lower()); d = next(q for q in s.tl if q['id'] == idx); at = {k: next(q['s'] for q in d['words'] if b(c[k + '_at']) in b(q['w'])) for k in 'ab'}; hb = d['words'][-1]['e'] + .15; w, h, y0 = 462, 262, 318; masuk = min(1, t / .25)
        for i, k in enumerate('ab'):
            on = at[k] - .05 <= t < (at['b'] - .05 if k == 'a' else 99) or t >= hb; q = on, k
            if ('pil', q) not in s.c:
                S = 2; im = Image.new('RGBA', (w * S, h * S), (0, 0, 0, 0)); r = ImageDraw.Draw(im); r.rounded_rectangle((8, 8, w * S - 8, h * S - 8), 44, fill=(150, 18, 18, 238) if on else (10, 14, 22, 200), outline=(255, 226, 190, 255) if on else (150, 140, 120, 150), width=10 if on else 5); r.ellipse((w * S / 2 - 48, 26, w * S / 2 + 48, 122), fill=(255, 236, 208, 255) if on else (120, 112, 98, 220)); f = font('ExtraBold', 70); r.text((w * S / 2, 74), k.upper(), font=f, fill=(120, 10, 10) if on else (14, 16, 22), anchor='mm'); u = min(98, *[98 * (w * S - 70) / font('ExtraBold', 98).getlength(l) for l in c[k]]); f = font('ExtraBold', int(u))
                for j, l in enumerate(c[k]): r.text((w * S / 2, 222 + j * 122), l, font=f, fill=(255, 255, 255) if on else (190, 182, 166), anchor='mm')
                s.c['pil', q] = im
            z = 1 + (.035 * math.sin(t * 9 + i * 1.5) if on else 0) + .10 * (1 - masuk); kz = ('pil', q, round(z, 2))
            if kz not in s.c: s.c[kz] = pre(s.c['pil', q].resize((int(w * z), int(h * z)), Image.LANCZOS))
            tempel(o, s.c[kz], 70 + i * (W - 140 - w) + w / 2 - w * z / 2, y0 + h / 2 - h * z / 2, masuk)
    def sampul(s, im, fr):
        c = s.ep['cover']; cc = s.sifat.get(c['background_variant'], {}).get('cctv'); o = s.cctv(im, 1, 'cover', cc, False) if cc else s.warna(im, 1, 'cover', 2); L = c['title']; top = c.get('text_y', 260); sz = c.get('size', 118); y = np.arange(H); a = np.interp(y, [max(0, top - 120), top + 60, top + 120 * len(L) + 60, top + 120 * len(L) + 240], [0, .62, .62, 0]); o = (o * (1 - a)[:, None, None]).astype(np.uint8); k = min(1, .85 + fr * .03); f = font('ExtraBold', max(10, int(sz * k)))
        for i, l in enumerate(L): p = teks(l.upper(), f, (255, 43, 43) if i in c.get('accent', []) else (255, 255, 255), 8, .55, 10); tempel(o, pre(p), W / 2 - f.getlength(l.upper()) / 2 - 12, top + i * sz * 1.02 * k - 8 - sz * .24 * k)
        e = c.get('circle')
        if e:
            for w, q in ((26, (10, 10, 10)), (14, (43, 43, 255))): cv2.ellipse(o, (e['x'], e['y']), (e['r'], int(e['r'] * .9)), 0, 0, 360, q, w, cv2.LINE_AA)
        return o
def ffmpeg():
    import shutil
    if shutil.which('ffmpeg'): return 'ffmpeg'
    import imageio_ffmpeg; return imageio_ffmpeg.get_ffmpeg_exe()
class Tulis:
    def __init__(s, p): s.p = subprocess.Popen([ffmpeg(), '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p', '-g', '30', '-bf', '0', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', p], stdin=subprocess.PIPE)
    def __call__(s, im): s.p.stdin.write(im.tobytes())
    def tutup(s): s.p.stdin.close(); assert s.p.wait() == 0
