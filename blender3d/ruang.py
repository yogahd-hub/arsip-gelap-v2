"""Ruangan dari ukuran: dinding berlubang pintu/jendela, lantai, plafon, lampu, dan penempatan perabot otomatis. Panduan: PERLENGKAPAN.md.
from ruang import *
  R = ruang_tamu(seed=7)                                  ruangan jadi lengkap; seed lain = ukuran, warna, bahan, susunan, dan perabot lain
  R = Ruang(3.6, 4.2, dinding='setengah', warna='hijau muda', lantai='tegel', pintu=[dict(di='belakang', pos=-1)], jendela=[dict(di='kiri', pos=2)])
  R.taruh('lemari', 'kanan', 2.2, gaya='kaca')            punggung menempel dinding; tanpa angka = cari tempat kosong sendiri
Koordinat: x dari -lebar/2 sampai lebar/2, y dari 0 (dinding 'depan', sisi kamera) sampai panjang ('belakang'), lantai z = 0. 'kiri' = x negatif, 'kanan' = x positif.
pos = koordinat di sepanjang dinding: x untuk depan/belakang, y untuk kiri/kanan. tanpa = ('depan', 'plafon') membuka sisi untuk kamera."""
import bpy, math, random
import numpy as np
from mathutils import Vector
import kit, perabot as P
from kit import mat, mesh, empty, light
from perabot import Rakit, bahan, WARNA, KUNING, NEON
__all__ = ['Ruang', 'suasana', 'halaman', 'ruang_tamu', 'kamar', 'dapur', 'teras', 'lorong']
T = .10; PUTAR = {'belakang': 0, 'depan': 180, 'kiri': 90, 'kanan': -90}; NEMPEL = ('jam', 'bingkai', 'gorden', 'rak dinding', 'lampu')
_SUASANA = {'malam': (.006, (.006, .010, .016), (.010, .016, .034), (.42, .62, 1), 1.0), 'gelap': (.012, (.003, .005, .008), (.004, .007, .015), (.36, .55, 1), .45), 'sore': (.004, (.090, .055, .035), (.200, .110, .060), (1, .58, .28), 3.0), 'siang': (.003, (.150, .170, .168), (.200, .235, .245), (.95, .97, 1), 5.0)}
def suasana(nama='malam', kabut=None):
    """Warna langit dan kabut. Panggil SEBELUM membuat benda (bahan menyimpan warna kabut). Ruang(...) memanggilnya sendiri."""
    k, c, l, *_ = _SUASANA[nama]; kit.FOG.update(color=c, k=k if kabut is None else kabut); next(n for n in bpy.context.scene.world.node_tree.nodes if n.type == 'BACKGROUND').inputs[0].default_value = (*l, 1)
def _gelapkan(c, k): return tuple(q * k for q in P.warna(c))
class Ruang:
    """.pintu[i], .jendela[i], .lampu[i], .isi['nama'] = Benda; .nyala(0..1) semua lampu; .cahaya = lampu pengisi redup; .di(dinding, pos, jarak) = dict x, y, putar untuk benda apa pun."""
    def __init__(s, lebar=3.6, panjang=4.0, tinggi=2.7, dinding='cat', warna='krem', warna2=None, lantai='ubin', warna_lantai=None, plafon='polos', warna_kayu='cokelat', pintu=(), jendela=(), lampu='bohlam', posisi_lampu=None, kuat=1.0, isian=1.0, hari='malam', tanpa=(), kabut=None):
        hari and suasana(hari, kabut); s.hari = hari or 'malam'; s.w, s.p, s.h = lebar, panjang, tinggi; s.tanpa = set(tanpa); s.pintu, s.jendela, s.lampu, s.isi, s.penuh, s.tinggi_ = [], [], [], {}, [], []; s.kayu = warna_kayu; s.gaya_dinding = dinding; s.lubang = {d: [] for d in PUTAR}
        for i, o in enumerate(pintu): s._bukaan('pintu', dict(o))
        for o in jendela: s._bukaan('jendela', dict(o))
        for d in PUTAR: d not in s.tanpa and s._dinding(d, dinding, warna, warna2)
        s._lantai(lantai, warna_lantai); 'plafon' not in s.tanpa and plafon and s._plafon(plafon, warna)
        for j in s.jendela:   # cahaya dari luar masuk lewat jendela
            if j.asal in s.tanpa: continue
            q = j.titik(0, -.22, j.sengkang + j.tinggi / 2); t = j.titik(0, -1.8, .3); j.sinar = light('AREA', tuple(q), 9 * _SUASANA[s.hari][4] * j.lebar * j.tinggi, _SUASANA[s.hari][3], j.lebar * .8, target=tuple(t), sy=j.tinggi * .8, gl=False)
        if lampu:
            for x, y in (posisi_lampu or [(0, s.p / 2)]): s.lampu.append(P.lampu(x, y, tinggi, gaya=lampu, kuat=kuat * min(1.5, max(.55, lebar * panjang / 14))) if lampu in ('bohlam', 'kap', 'gantung', 'neon') else P.lampu(x, y, gaya=lampu, kuat=kuat))
        s.cahaya = light('AREA', (0, s.p * .45, tinggi - .12), 3.2 * isian * lebar * panjang / 14, (.62, .78, .95), min(lebar, panjang) * .6, target=(0, s.p * .45, 0), gl=False)
    # ---------- koordinat
    def _u(s, d, pos): return {'belakang': pos, 'depan': -pos, 'kiri': pos - s.p / 2, 'kanan': s.p / 2 - pos}[d]
    def di(s, dinding, pos=None, jarak=0):
        """Titik di depan dinding (jarak dari muka dinding), menghadap ke dalam ruangan."""
        pos = (0 if dinding in ('depan', 'belakang') else s.p / 2) if pos is None else pos; x, y = {'belakang': (pos, s.p - jarak), 'depan': (pos, jarak), 'kiri': (-s.w / 2 + jarak, pos), 'kanan': (s.w / 2 - jarak, pos)}[dinding]; return dict(x=x, y=y, putar=PUTAR[dinding])
    def _bukaan(s, n, o):
        d = o.pop('di', 'belakang'); pos = o.pop('pos', None); q = s.di(d, pos, -T / 2); o.setdefault('warna', s.kayu)
        if d in s.tanpa: o['x'], o['y'] = 0, 0
        gelap = o.pop('gelap', n == 'pintu')
        if n == 'jendela' and 'cahaya' not in o: o['cahaya'] = {'malam': 'malam', 'gelap': 'malam', 'sore': 'sore', 'siang': 'siang'}[s.hari]
        if d in s.tanpa: return   # dinding dibuka untuk kamera: pintunya ikut hilang
        b = getattr(P, n)(q['x'], q['y'], putar=q['putar'], tebal=T, **o); b.asal = d; getattr(s, n).append(b); gelap and s._gelap(b, n); u = s._u(d, pos if pos is not None else (0 if d in ('depan', 'belakang') else s.p / 2)); w, h = b.lubang; z0 = 0 if n == 'pintu' else b.dasar; s.lubang[d].append((u - w / 2, u + w / 2, z0, z0 + h))
        a, c = b.titik(-w / 2 - .06, -T / 2), b.titik(w / 2 + .06, -T / 2 - (max(.90, b.lebar + .05) if n == 'pintu' else .16)); r = (min(a.x, c.x), max(a.x, c.x), min(a.y, c.y), max(a.y, c.y)); s.penuh.append((*r, 0, 9)) if n == 'pintu' else s.tinggi_.append((*r, b.sengkang - .12))
    def _gelap(s, b, n):
        """Ruang gelap di balik pintu, supaya pintu terbuka atau berkaca tidak memperlihatkan langit. Matikan dengan gelap=False di dict pintu kalau di baliknya ada ruangan lain."""
        w, h, d = b.lebar + .5, b.tinggi + .25, max(1.0, b.lebar + .12); z = 0 if n == 'pintu' else b.dasar - .1; y = T / 2 + .004; e = empty('gelap', b.e.location); e.rotation_euler.z = b.e.rotation_euler.z; w /= 2; mesh('gelap', [(q * w, yy, zz) for yy in (y, y + d) for zz in (z - .001, z + h) for q in (-1, 1)], [(4, 5, 7, 6), (0, 4, 6, 2), (1, 3, 7, 5), (2, 6, 7, 3), (0, 1, 5, 4)], mat('pk_gelap', (.004, .0045, .006), .95), e, False)
    # ---------- bangunan
    def _petak(s, L, H, lub, tepi=()):
        """Bidang dinding dikurangi lubang -> daftar (u0, u1, z0, z1)."""
        E = sorted({-L / 2, L / 2, *(e for q in lub for e in q[:2]), *tepi}); E = [e for e in E if -L / 2 - 1e-6 <= e <= L / 2 + 1e-6]; O = []
        for a, b in zip(E, E[1:]):
            if b - a < .004: continue
            c = (a + b) / 2; Z = sorted((q[2], q[3]) for q in lub if q[0] < c < q[1]); z = 0
            for z0, z1 in Z: z0 - z > .004 and O.append((a, b, z, z0)); z = z1
            H - z > .004 and O.append((a, b, z, H))
        return O
    def _dinding(s, d, gaya, warna, warna2):
        assert gaya in ('cat', 'papan', 'setengah', 'anyaman', 'ubin', 'dua warna'), f'dinding {gaya!r}: pilih cat, papan, setengah, anyaman, ubin, dua warna'
        L = s.w if d in ('depan', 'belakang') else s.p; q = s.di(d, None, -T / 2); e = empty('dinding_' + d, (q['x'], q['y'], 0)); e.rotation_euler.z = math.radians(q['putar']); K = Rakit(e); lub = s.lubang[d]; H = s.h; LL = L + (2 * T if d in ('depan', 'belakang') else 0); f = -T / 2; tm = bahan('tembok', warna)
        if gaya == 'papan':
            n = round(LL / .17); mp = bahan('kayu', warna) if sum(P.warna(warna)) < .75 else bahan('catkayu', warna); g = random.Random(len(d)); [K.k(mp, (a + b) / 2, g.uniform(-.003, .003), (z0 + z1) / 2, b - a - .003, T - .05, z1 - z0, bv=.004) for a, b, z0, z1 in s._petak(LL, H, lub, np.linspace(-LL / 2, LL / 2, n + 1))]; [K.k(bahan('kayux', _gelapkan(warna, .5)), 0, .004, z, LL, .012, .06) for z in (.4, H - .2) if not any(q_[2] < z < q_[3] for q_ in lub)]
        elif gaya == 'anyaman': ma = bahan('anyam', warna, ('kotak', _gelapkan(warna, .55), .09)); [K.k(ma, (a + b) / 2, 0, (z0 + z1) / 2, b - a, T - .04, z1 - z0, bv=.001) for a, b, z0, z1 in s._petak(LL, H, lub)]; mk = bahan('kayu', s.kayu); [K.k(mk, u, f + .012, H / 2, .06, .03, H) for u in np.linspace(-L / 2 + .03, L / 2 - .03, max(2, round(L / 1.2) + 1)) if not any(q_[0] - .10 < u < q_[1] + .10 for q_ in lub)]
        else:
            [K.k(tm, (a + b) / 2, 0, (z0 + z1) / 2, b - a, T, z1 - z0, bv=.0008) for a, b, z0, z1 in s._petak(LL, H, lub)]
            if gaya == 'setengah': mp = bahan('kayu', warna2 or s.kayu); [K.k(mp, (a + b) / 2, f - .006, (z0 + z1) / 2, b - a - .004, .016, z1 - z0, bv=.003) for a, b, z0, z1 in s._petak(L - .02, .92, [(p0, p1, r0, min(r1, .93)) for p0, p1, r0, r1 in lub if r0 < .92], np.arange(-L / 2 + .06, L / 2, .124))]; [K.k(bahan('kayux', warna2 or s.kayu), (a + b) / 2, f - .010, .935, b - a, .026, .035) for a, b, z0, z1 in s._petak(L - .02, 1.0, lub) if z0 <= .92 < z1]
            if gaya == 'dua warna': m2 = bahan('tembok', warna2 or _gelapkan(warna, .45)); [K.k(m2, (a + b) / 2, f - .001, (z0 + z1) / 2, b - a, .003, z1 - z0, bv=.0005) for a, b, z0, z1 in s._petak(L, 1.10, [(p0, p1, r0, min(r1, 1.11)) for p0, p1, r0, r1 in lub if r0 < 1.10])]
            if gaya == 'ubin': mu = bahan('keramik', warna2 or 'putih'); U = np.arange(-L / 2, L / 2 + .2, .20); [K.k(mu, (a + b) / 2, f - .003, z + min(.20, z1 - z) / 2, b - a - .004, .010, min(.20, z1 - z) - .004, bv=.0015) for a, b, z0, z1 in s._petak(L - .004, 1.40, [(p0, p1, r0, min(r1, 1.41)) for p0, p1, r0, r1 in lub if r0 < 1.40], U) for z in np.arange(z0, z1 - .01, .20)]
        if gaya in ('cat', 'dua warna', 'papan'): ml = bahan('kayux', _gelapkan(s.kayu, .7)); [K.k(ml, (a + b) / 2, f - .006, .05, b - a, .012, .10, bv=.003) for a, b, z0, z1 in s._petak(L - .024, .10, [(p0 - .01, p1 + .01, 0, .2) for p0, p1, r0, r1 in lub if r0 < .1])]
        [setattr(o, 'name', 'dinding_' + d) for o in K.jadi('dinding_' + d)]
    def _lantai(s, gaya, c):
        W, L = s.w + 2 * T, s.p + 2 * T; y0 = s.p / 2; e = empty('lantai', (0, 0, 0)); K = Rakit(e); K.k(bahan('tembok', (.110, .105, .095)), 0, y0, -.0615, W, L, .12, bv=.0005)
        if gaya in ('ubin', 'keramik', 'tegel'):
            u = {'ubin': .30, 'keramik': .40, 'tegel': .20}[gaya]; c = c or {'ubin': 'merah bata', 'keramik': 'putih tulang', 'tegel': 'krem'}[gaya]; c1, c2 = c if gaya == 'tegel' and isinstance(c, (list, tuple)) and len(c) == 2 else (c, _gelapkan(c, .80 if gaya != 'tegel' else .42)); m1 = bahan('keramik', c1); m2 = bahan('keramik', c2, rough=.21) if gaya != 'keramik' else m1; nx, ny = math.ceil(W / u), math.ceil(L / u)
            for i in range(nx):
                for j in range(ny):
                    a, b = -W / 2 + i * u, y0 - L / 2 + j * u; a2, b2 = min(a + u, W / 2), min(b + u, y0 + L / 2)
                    if a2 - a > .02 and b2 - b > .02: K.k(m1 if (gaya == 'tegel' and (i + j) % 2) or (gaya != 'tegel' and (i * 7 + j * 13) % 5) else m2, (a + a2) / 2, (b + b2) / 2, -.005, a2 - a - .004, b2 - b - .004, .010, bv=.0015)
        elif gaya in ('papan', 'parket'):
            u = .14 if gaya == 'papan' else .09; m = bahan('kayuy', c or s.kayu); n = round(W / u); g = random.Random(4)
            for i in range(n):
                y = y0 - L / 2; 
                while y < y0 + L / 2 - .01: l = min(y0 + L / 2 - y, L if gaya == 'papan' else g.uniform(.5, 1.1)); K.k(m, -W / 2 + (i + .5) * W / n, y + l / 2, -.010, W / n - .003, l - .003, .020, bv=.002); y += l
        else: K.k(bahan('tembok', c or {'semen': 'semen', 'tanah': (.075, .058, .040)}[gaya], rough=.6 if gaya == 'semen' else .95), 0, y0, -.005, W, L, .010, bv=.0005)
        K.jadi('lantai')
    def _plafon(s, gaya, warna):
        W, L = s.w + 2 * T, s.p + 2 * T; K = Rakit(empty('plafon', (0, s.p / 2, s.h)))
        if gaya == 'papan': n = round(W / .16); [K.k(bahan('kayuy', _gelapkan(s.kayu, .8)), -W / 2 + (i + .5) * W / n, 0, .015, W / n - .004, L, .030) for i in range(n)]
        elif gaya == 'anyaman': K.k(bahan('anyam', 'bambu'), 0, 0, .015, W, L, .030, bv=.0005)
        else: K.k(bahan('tembok', 'putih tulang'), 0, 0, .015, W, L, .030, bv=.0005)
        if gaya != 'polos': [K.k(bahan('kayux', _gelapkan(s.kayu, .6)), 0, y, -.025, s.w, .07, .05) for y in np.linspace(-s.p / 2 + .2, s.p / 2 - .2, max(2, round(s.p / 1.1)))]
        K.jadi('plafon')
    # ---------- penempatan
    def _bebas(s, r, atas, renggang=.03): return not any(r[0] < q[1] + renggang and r[1] > q[0] - renggang and r[2] < q[3] + renggang and r[3] > q[2] - renggang and atas > q[4] for q in s.penuh) and not any(atas > q[4] and r[0] < q[1] and r[1] > q[0] and r[2] < q[3] and r[3] > q[2] for q in s.tinggi_) and r[0] > -s.w / 2 - .001 and r[1] < s.w / 2 + .001 and r[2] > -.001 and r[3] < s.p + .001
    def _tapak(s, b, x, y, putar):
        w, d = b.kotak; a = math.radians(putar); W = abs(w * math.cos(a)) + abs(d * math.sin(a)); D = abs(w * math.sin(a)) + abs(d * math.cos(a)); return x - W / 2, x + W / 2, y - D / 2, y + D / 2
    def _hapus(s, b):
        for o in list(b.e.children_recursive) + [b.e]: bpy.data.objects.remove(o)
    def taruh(s, nama, dinding=None, pos=None, x=None, y=None, putar=0, z=None, jarak=.016, sebagai=None, paksa=False, seed=0, **k):
        """Benda dari perabot.py. Dengan dinding: punggungnya menempel dinding, pos di sepanjang dinding (kosong = cari sendiri). Tanpa dinding: x, y, putar. Tempat terisi / menutup pintu = kembali None (paksa=True untuk tetap menaruh).
        Benda dinding (jam, bingkai, rak gaya='dinding', lampu 'dinding'/'teplok') otomatis menempel di muka dinding."""
        gantung = nama in ('jam', 'bingkai') or (nama == 'rak' and k.get('gaya') == 'dinding') or (nama == 'lampu' and k.get('gaya') in ('dinding', 'teplok'))
        if gantung:
            z = z or {'jam': 2.0, 'bingkai': 1.6, 'rak': 1.55, 'lampu': 1.75}[nama]; w = {'rak': .85, 'bingkai': (k.get('ukuran') or (.5,))[0], 'jam': .4, 'lampu': .2}[nama]; zb = z - (.72 if k.get('gaya') == 'bandul' else .3); pos = s._celah(dinding, w, z, seed, zb) if pos is None else pos
            if pos is None: return None
            u = s._u(dinding, pos); s.lubang[dinding].append((u - w / 2 - .05, u + w / 2 + .05, zb, z + .3)); q = s.di(dinding, pos, .014 if s.gaya_dinding == 'setengah' and z < .95 else -.018 if s.gaya_dinding == 'papan' else 0); b = getattr(P, nama)(q['x'], q['y'], z, q['putar'], **k)
        else:
            b = getattr(P, nama)(putar=0, **k); tinggi = b.__dict__.get('ukuran', (0, 0, 0))[2]; tinggi = max(b.atas, tinggi, {'kursi': .95, 'pot': 1.0, 'kasur': .4, 'galon': 1.0, 'rak': 1.0}.get(nama, 0)); d = b.kotak[1] / 2 + jarak + (.012 if s.gaya_dinding == 'setengah' else 0)
            if dinding: C = [pos] if pos is not None else s._calon(dinding, b.kotak[0], seed); C = [(c, s.di(dinding, c, d)) for c in C]; C = [(q['x'], q['y'], q['putar'] + putar) for _, q in C]
            else: C = [(x, y, putar)]
            for cx, cy, a in C:
                r = s._tapak(b, cx, cy, a)
                if paksa or s._bebas(r, tinggi): b.taruh(cx, cy, z or 0, a); s.penuh.append((*r, 0)); break
            else: s._hapus(b); return None
        n = sebagai or nama; i = 2
        while n in s.isi: n = f'{sebagai or nama}{i}'; i += 1
        s.isi[n] = b; return b
    def _calon(s, d, w, seed):
        a, b = (-s.w / 2, s.w / 2) if d in ('depan', 'belakang') else (0, s.p); a, b = a + w / 2 + .03, b - w / 2 - .03
        if a > b: return []
        L = list(np.linspace(a, b, max(3, int((b - a) / .08)))); L = [a, b] + L[1:-1]; g = random.Random(seed); g.random() < .5 and L.reverse() ; return L if seed else L
    def _celah(s, d, w, z, seed, zb):
        g = random.Random(seed + 5); a, b = (-s.w / 2, s.w / 2) if d in ('depan', 'belakang') else (0, s.p); L = [a + w / 2 + .2 + i * .1 for i in range(int(max(0, (b - a - w - .4) / .1)) + 1)]; m = (a + b) / 2; L.sort(key=lambda q: abs(q - m - g.uniform(-.8, .8)))
        for q in L:
            u = s._u(d, q)
            if not any(l[0] < u + w / 2 + .20 and l[1] > u - w / 2 - .20 and l[2] < z + .35 and l[3] > zb - .05 for l in s.lubang[d]): return q
    def nyala(s, k):
        for l in s.lampu: l.nyala(k)
        s.cahaya.data.energy = s.__dict__.setdefault('_e0', s.cahaya.data.energy) * (.35 + .65 * k)
def _pilihan(seed, k, **P_):
    """Pilihan acak yang tetap untuk satu seed; yang ditulis pemanggil selalu menang."""
    g = random.Random(seed * 7919 + 13); O = {}
    for a, L in P_.items(): v = g.uniform(*L) if isinstance(L, tuple) and len(L) == 2 and all(isinstance(q, float) for q in L) else g.choice(L); O[a] = k.pop(a) if a in k else round(v, 2) if isinstance(v, float) else v
    return g, O
_WD = ['krem', 'hijau muda', 'putih tulang', 'biru muda', (.300, .345, .300), (.360, .300, .240), (.330, .340, .360), (.400, .330, .200)]; _KY = ['cokelat', 'cokelat tua', 'jati', (.140, .070, .034), (.240, .140, .070)]
def ruang_tamu(seed=1, isi=True, **k):
    g, o = _pilihan(seed, k, lebar=(3.6, 4.8), panjang=(4.0, 5.2), dinding=['cat', 'setengah', 'papan', 'dua warna', 'cat'], warna=_WD, lantai=['ubin', 'tegel', 'keramik', 'papan', 'semen'], warna_kayu=_KY, plafon=['polos', 'papan', 'anyaman'], lampu=['bohlam', 'kap', 'gantung']); sp = g.choice([-1, 1]); w, p = o['lebar'], o['panjang']
    if o['dinding'] == 'papan' and 'warna' not in k: o['warna'] = g.choice(['cokelat muda', 'jati', 'putih tulang', 'hijau'])
    pt = k.pop('pintu', [dict(di='belakang', pos=round(sp * (w / 2 - .75), 2), gaya=g.choice(['tua', 'panel', 'kaca']))]); jd = k.pop('jendela', [dict(di='belakang', pos=round(-sp * w * .20, 2), gaya=g.choice(['kaca', 'kotak', 'krepyak', 'nako']), tirai=g.choice(['krem', 'merah tua', 'hijau tua', None]))]); hd = k.pop('hadap', None); R = Ruang(pintu=pt, jendela=jd, **o, **k)
    if not isi: return R
    sisi = 'kiri' if sp > 0 else 'kanan'; lain = 'kanan' if sp > 0 else 'kiri'; q = 1 if sisi == 'kiri' else -1; yt = round(p * .46, 2); gy = g.choice(['sofa', 'tamu', 'rotan', 'sofa']); wk = g.choice(['cokelat tua', 'merah tua', 'hijau tua', 'biru tua', 'abu tua']); R.taruh('kursi', sisi, yt, sebagai='sofa', gaya='sofa', warna=wk) if gy == 'sofa' else R.taruh('kursi', sisi, yt, sebagai='sofa', gaya='tamu', ukuran=(1.25, .60, .40), jok=wk, warna=o['warna_kayu']); dl = .82 if gy == 'sofa' else .60; xm = -q * (w / 2 - dl - .42 - .28); m = R.taruh('meja', x=xm, y=yt, putar=90, gaya='tamu', warna=o['warna_kayu'], taplak=g.choice([None, None, 'krem', 'hijau muda']))
    kg = 'rotan' if gy == 'rotan' else 'tamu'; kk = dict(gaya=kg, **({} if kg == 'rotan' else dict(jok=wk, warna=o['warna_kayu']))); R.taruh('kursi', x=xm, y=yt + 1.12, putar=0, **kk) or R.taruh('kursi', x=xm, y=yt - 1.12, putar=180, **kk); R.taruh('kursi', x=xm + q * .82, y=yt, putar=-90 * q, **kk) if g.random() < .6 and w > 4.0 else None
    if m: x, y, z = m.di(.02, -.25); g.random() < .8 and R.isi.__setitem__('gelas', P.gelas(x, y, z, gaya=g.choice(['bening', 'cangkir', 'blirik']))); x, y, z = m.di(0, .06); R.isi['piring'] = P.piring(x, y, z, isi=g.choice(['gorengan', 'kue', 'buah', None]), ukuran=.20)
    g.random() < .7 and R.isi.__setitem__('karpet', P.alas(xm, yt, putar=90, gaya=g.choice(['karpet', 'tikar']), ukuran=(1.9, 1.3) if m else None, warna=None)) ; s = seed
    b = R.taruh('lemari', lain, gaya=g.choice(['kaca', 'kaca', 'kecil']), warna=o['warna_kayu'], seed=s) or R.taruh('rak', lain, gaya='kayu', isi=True, seed=s); R.taruh('jam', g.choice([sisi, lain]), gaya=g.choice(['bulat', 'kotak', 'bulat', 'bandul']), seed=s); R.taruh('bingkai', sisi, ukuran=(g.choice([.5, .7]), .45), warna_gambar=g.choice(['krem', 'hijau tua', 'biru tua']), seed=s + 1); R.taruh('pot', 'belakang', tanaman=g.choice(['puring', 'lidah mertua', 'palem']), seed=s); return R
def kamar(seed=1, isi=True, **k):
    g, o = _pilihan(seed + 100, k, lebar=(2.9, 3.7), panjang=(3.2, 4.0), dinding=['cat', 'cat', 'setengah', 'papan', 'anyaman', 'dua warna'], warna=_WD, lantai=['keramik', 'ubin', 'papan', 'semen', 'tegel'], warna_kayu=_KY, plafon=['polos', 'papan', 'polos'], lampu=['bohlam', 'kap', 'neon']); sp = g.choice([-1, 1]); w, p = o['lebar'], o['panjang']; sisi, lain = ('kiri', 'kanan') if sp > 0 else ('kanan', 'kiri')
    if o['dinding'] == 'papan' and 'warna' not in k: o['warna'] = g.choice(['cokelat muda', 'jati', 'putih tulang'])
    if o['dinding'] == 'anyaman' and 'warna' not in k: o['warna'] = 'bambu'
    pt = k.pop('pintu', [dict(di=lain, pos=round(p - .72, 2), gaya=g.choice(['polos', 'panel', 'tua', 'krepyak']))]); jd = k.pop('jendela', [dict(di='belakang', pos=round(sp * w * .10, 2), gaya=g.choice(['kaca', 'kotak', 'nako']), tirai=g.choice(['krem', 'biru', 'hijau tua', 'merah muda']), teralis=g.random() < .4, ukuran=(1.0, 1.1))]); R = Ruang(pintu=pt, jendela=jd, **o, **k)
    if not isi: return R
    kw = g.choice([1.0, 1.2, 1.2, 1.4]); gy = g.choice(['ranjang', 'besi', 'dipan', 'lantai']); sr = g.choice(['biru muda', 'krem', 'hijau muda', 'merah muda', 'putih']); kk = dict(gaya=gy, ukuran=(kw, 1.95), sprei=sr, jumlah_bantal=2 if kw > 1.3 else 1, guling=g.random() < .6, selimut=g.choice([None, 'merah tua', 'biru', 'hijau', 'cokelat'])); s = seed; xk = -sp * (w / 2 - kw / 2 - .07); b = R.taruh('kasur', 'belakang', xk, jarak=.145, **kk) or R.taruh('kasur', 'belakang', **kk, jarak=.145); xn = xk + sp * (kw / 2 + .30); n = R.taruh('meja', 'belakang', round(xn, 2), sebagai='nakas', gaya='nakas', warna=o['warna_kayu'], seed=s)
    if n: x, y, z = n.di(-.05, -.045); R.isi['lampu_meja'] = P.lampu(x, y, z, gaya='meja', kuat=.5, warna=g.choice(['krem', 'merah tua', 'hijau tua'])); x, y, z = n.di(.15, -.13); R.isi['gelas'] = P.gelas(x, y, z, isi='air', gaya='bening')
    R.taruh('lemari', lain, gaya=g.choice(['kayu', 'cermin', 'plastik']), warna=o['warna_kayu'], seed=s) or R.taruh('lemari', sisi, gaya='plastik', seed=s); mj = R.taruh('meja', lain, gaya='belajar', ukuran=(.95, .50, .74), warna=o['warna_kayu'], seed=s + 1)
    if mj and g.random() < .8: q = mj.titik(0, -.42); R.taruh('kursi', x=q.x, y=q.y, putar=mj.putar + 180, gaya=g.choice(['makan', 'plastik', 'bakso']))
    R.taruh('jam', sisi, gaya=g.choice(['bulat', 'digital', 'kotak']), seed=s); R.taruh('bingkai', lain, ukuran=(.4, .5), warna_gambar=g.choice(['krem', 'biru', 'merah tua']), seed=s + 1); xs = xk + sp * (kw / 2 + .32); r = (xs - .16, xs + .16, p - 1.62, p - 1.28); R._bebas(r, .1) and R.isi.__setitem__('sandal', P.sandal(xs, p - 1.45, putar=g.choice([0, 180, 90]), warna=g.choice(['hijau', 'biru', 'merah', 'kuning']), letak=g.choice(['rapi', 'berantakan']))); return R
def dapur(seed=1, isi=True, **k):
    g, o = _pilihan(seed + 200, k, lebar=(2.8, 3.6), panjang=(3.0, 3.9), dinding=['ubin', 'cat', 'ubin', 'dua warna', 'anyaman'], warna=_WD, lantai=['keramik', 'ubin', 'semen', 'tegel'], warna_kayu=_KY, plafon=['polos', 'anyaman', 'papan'], lampu=['bohlam', 'neon', 'bohlam']); sp = g.choice([-1, 1]); w, p = o['lebar'], o['panjang']; sisi, lain = ('kiri', 'kanan') if sp > 0 else ('kanan', 'kiri')
    if o['dinding'] == 'anyaman' and 'warna' not in k: o['warna'] = 'bambu'
    pt = k.pop('pintu', [dict(di=lain, pos=round(p - .75, 2), gaya=g.choice(['tua', 'polos', 'besi', 'krepyak']))]); jd = k.pop('jendela', [dict(di='belakang', pos=round(-sp * w * .12, 2), gaya=g.choice(['nako', 'kaca', 'mati']), ukuran=(.95, .80), sengkang=1.20)]); R = Ruang(pintu=pt, jendela=jd, **o, **k)
    if not isi: return R
    s = seed; lm = round(min(2.1, w - 1.15), 2); m = R.taruh('meja', 'belakang', -sp * (w / 2 - lm / 2 - .03), sebagai='meja_dapur', gaya='dapur', ukuran=(lm, .56, .82), warna=g.choice(['krem', 'putih tulang', 'hijau muda']))
    if m: x, y, z = m.di(-sp * (lm / 2 - .50), .03); R.isi['kompor'] = P.kompor(x, y, z, api=g.random() < .5); x, y, z = m.di(sp * (lm / 2 - .25), -.02); R.isi['piring'] = P.piring(x, y, z, isi=g.choice(['nasi', 'gorengan', None]), gaya=g.choice(['polos', 'blirik'])); x, y, z = m.di(sp * (lm / 2 - .48), .12); R.isi['gelas'] = P.gelas(x, y, z, gaya=g.choice(['tinggi', 'blirik', 'bening'])); gl = m.titik(-sp * lm / 4, -.02, 0); R.isi['galon'] = P.galon(gl.x, gl.y, kursi_kayu=False)
    R.taruh('rak', sisi, gaya='piring', isi=True, seed=s) or R.taruh('rak', lain, gaya='piring', isi=True, seed=s); R.taruh('rak', sisi, gaya='dinding', isi=True, warna=o['warna_kayu'], seed=s); R.taruh('galon', lain, sebagai='dispenser', seed=s); R.isi.get('meja_dapur') and R.taruh('ember', lain, warna=g.choice(['biru', 'merah', 'hijau']), gayung=g.random() < .5, seed=s + 1)
    xm, ym = -sp * w * .14, round(p * .36, 2); mk = R.taruh('meja', x=xm, y=ym, gaya=g.choice(['kayu', 'plastik', 'bulat']), ukuran=(.80, .70, .74), warna=None, sebagai='meja_makan')
    if mk: kg = g.choice(['makan', 'plastik', 'bakso']); [R.taruh('kursi', x=xm + q * .62, y=ym, putar=-90 * q, gaya=kg) for q in (-1, 1)]; x, y, z = mk.di(-.2, 0); R.isi['cangkir'] = P.gelas(x, y, z, gaya='cangkir', isi='kopi')
    R.taruh('jam', lain, gaya='bulat', seed=s); return R
def lorong(seed=1, isi=True, **k):
    g, o = _pilihan(seed + 300, k, lebar=(1.35, 1.75), panjang=(6.0, 9.0), dinding=['cat', 'dua warna', 'setengah', 'papan'], warna=_WD, lantai=['ubin', 'tegel', 'keramik', 'papan'], warna_kayu=_KY, plafon=['polos', 'papan'], lampu=['bohlam', 'neon', 'kap']); w, p = o['lebar'], o['panjang']
    if o['dinding'] == 'papan' and 'warna' not in k: o['warna'] = g.choice(['cokelat muda', 'jati', 'putih tulang'])
    gp = g.choice(['panel', 'polos', 'tua', 'krepyak']); Y = np.arange(1.5, p - 1.0, 2.1); pt = k.pop('pintu', [dict(di='kiri' if i % 2 == seed % 2 else 'kanan', pos=round(float(y), 2), gaya=gp, ayun='luar') for i, y in enumerate(Y)] + ([dict(di='belakang', pos=0, gaya=gp, ayun='luar')] if g.random() < .6 else [])); jd = k.pop('jendela', [] if any(q.get('di') == 'belakang' for q in pt) else [dict(di='belakang', pos=0, ukuran=(.70, 1.0), gaya='kotak')]); k.setdefault('posisi_lampu', [(0, float(y)) for y in np.arange(1.2, p, 3.0)]); k.setdefault('kuat', .75); R = Ruang(pintu=pt, jendela=jd, **o, **k)
    if not isi: return R
    s = seed; R.taruh('bingkai', 'kanan', ukuran=(.40, .50), seed=s); R.taruh('bingkai', 'kiri', ukuran=(.50, .36), warna_gambar='biru tua', seed=s + 2); R.taruh('jam', g.choice(['kiri', 'kanan']), seed=s + 3, gaya=g.choice(['bulat', 'bandul'])); R.taruh('meja', g.choice(['kiri', 'kanan']), gaya='kayu', ukuran=(.70, .26, .74), warna=o['warna_kayu'], seed=s); R.taruh('pot', g.choice(['kiri', 'kanan']), tanaman=g.choice(['lidah mertua', 'kering']), ukuran=.24, seed=s); return R
def halaman(x0=-12, x1=12, y0=-16, y1=0, z=-.15, rumput=2600, bersih=None, seed=2, warna=(.075, .060, .042)):
    """Tanah bergelombang halus + rumput. bersih(x, y) = True untuk jalan setapak tanpa rumput."""
    g = np.random.default_rng(seed); X, Y = np.linspace(x0, x1, 60), np.linspace(y0, y1, 60); A, C = np.meshgrid(X, Y, indexing='ij'); Z = z - .012 + .010 * np.sin(A * 1.7 + C * .8) * np.sin(C * 1.5); o = mesh('lantai_halaman', np.stack([A, C, Z], -1).reshape(-1, 3), [(i * 60 + j, (i + 1) * 60 + j, (i + 1) * 60 + j + 1, i * 60 + j + 1) for i in range(59) for j in range(59)], bahan('tembok', warna, rough=.95, bump=.8, bscale=14))
    if rumput: c = g.uniform(0, 1, (160, 2)) * [x1 - x0, min(y1 - y0, 12)] + [x0, max(y0, y1 - 12)]; p = c[g.integers(0, 160, rumput)] + g.normal(0, .16, (rumput, 2)); p = p[(p[:, 0] > x0) & (p[:, 0] < x1) & (p[:, 1] < y1 - .03)]; p = p[[not (bersih and bersih(a, b)) for a, b in p]]; n = len(p); a = g.uniform(0, 6.28, n); b = np.concatenate([p, np.full((n, 1), z - .02)], 1); d = np.stack([np.cos(a), np.sin(a), 0 * a], 1) * .006; h = g.uniform(.06, .22, n)[:, None]; t = b + [0, 0, 1] * h + d * g.uniform(-14, 14, n)[:, None]; mesh('rumput.helai', np.stack([b - d, b + d, t], 1).reshape(-1, 3), np.arange(3 * n).reshape(-1, 3), bahan('daun', (.050, .085, .030)), None, False)
    return o
def teras(seed=1, isi=True, luar=True, **k):
    """Teras rumah: dinding rumah di 'belakang', tepi teras di y = 0, halaman di y < 0 (z = -.15), pagar di y = -4,2. Kamera biasanya dari halaman (y negatif)."""
    g, o = _pilihan(seed + 400, k, lebar=(4.4, 6.0), panjang=(1.9, 2.4), dinding=['papan', 'cat', 'setengah', 'dua warna', 'anyaman'], warna=_WD, lantai=['ubin', 'tegel', 'keramik', 'semen'], warna_kayu=_KY, plafon=['papan', 'anyaman', 'polos'], lampu=['bohlam', 'kap']); sp = g.choice([-1, 1]); w, p = o['lebar'], o['panjang']; hr = k.get('hari', 'malam')
    if o['dinding'] == 'papan' and 'warna' not in k: o['warna'] = g.choice(['cokelat muda', 'hijau', 'putih tulang', 'biru'])
    if o['dinding'] == 'anyaman' and 'warna' not in k: o['warna'] = 'bambu'
    pt = k.pop('pintu', [dict(di='belakang', pos=round(sp * w * .08, 2), gaya=g.choice(['tua', 'panel', 'kaca']), ayun='luar', daun=g.choice([1, 1, 2]))]); jd = k.pop('jendela', [dict(di='belakang', pos=round(-sp * w * .30, 2), gaya=g.choice(['kaca', 'kotak', 'nako']), cahaya='sore' if hr in ('malam', 'gelap') else None, gelap=hr not in ('malam', 'gelap'), tirai=None)]); tp = set(k.pop('tanpa', ())) | {'depan', 'kiri', 'kanan'}; R = Ruang(pintu=pt, jendela=jd, tanpa=tp, tinggi=k.pop('tinggi', 2.6), **o, **k); H = R.h; [bpy.data.objects.remove(j.sinar) for j in R.jendela if hasattr(j, 'sinar')]
    K = Rakit(empty('tiang_teras')); mk = bahan('kayu', _gelapkan(o['warna_kayu'], .8)); mx = bahan('kayux', _gelapkan(o['warna_kayu'], .8)); XT = [-w / 2 + .02, w / 2 - .02] + ([0 - sp * w * .22] if w > 5.2 else []); [K.k(mk, x, .08, H / 2, .12, .12, H) for x in XT]; [K.k(bahan('tembok', 'semen'), x, .08, .10, .20, .15, .20, bv=.01) for x in XT]; K.k(mx, 0, .08, H - .06, w + .2, .10, .12); K.k(bahan('tembok', 'semen'), 0, -.108, -.080, w + 2 * T, .016, .16); K.k(bahan('tembok', 'semen'), R.pintu[0].e.location.x if R.pintu else 0, -.30, -.115, 1.3, .36, .07, bv=.008); [K.k(bahan('tembok', o['warna']), q * (w / 2 + .75), p + T / 2, H / 2 + .2, 1.3, T, H + .7) for q in (-1, 1)]; K.jadi('tiang')
    XR, n = np.linspace(-w / 2 - 1.5, w / 2 + 1.5, 150), 9; V = [(x, -.75 + (p + .9) * j / n, H + .02 + .62 * j / n + .020 * abs(math.sin(x * 13)) + .018 * (j % 2)) for j in range(n + 1) for x in XR]; a = mesh('atap', V, [(j * 150 + i, j * 150 + i + 1, (j + 1) * 150 + i + 1, (j + 1) * 150 + i) for j in range(n) for i in range(149)], bahan('tembikar', (.130, .062, .040)), None, False); a.modifiers.new('t', 'SOLIDIFY').thickness = .018
    if luar:
        px = R.pintu[0].e.location.x if R.pintu else 0; halaman(y1=-.115, bersih=lambda x, y: abs(x - px) < .55 and y > -4.3 or y < -4.6 and y > -7); L = w + 5; R.isi['pagar'] = P.pagar(px, -4.2, -.15, gaya=g.choice(['kayu', 'bambu', 'besi', 'tembok']), panjang=L, tinggi=g.choice([.9, 1.0, 1.15]), gerbang=1.0); R.isi['pohon'] = P.pohon(-sp * (w / 2 + 1.5), -2.6, -.15, gaya=g.choice(['pisang', 'rindang', 'kelapa']), seed=seed); R.isi['pohon2'] = P.pohon(sp * (w / 2 + 1.7), -6.8, -.15, gaya=g.choice(['bambu', 'rindang', 'pisang']), seed=seed + 1); R.isi['semak'] = P.pohon(sp * (w / 2 + .9), -1.7, -.15, gaya='semak', seed=seed)
        if hr in ('malam', 'gelap'): R.bulan = light('AREA', (5, -11, 9), 700, (.46, .64, 1), 3.5, target=(0, -1, .5), gl=False)
        elif hr == 'siang': R.bulan = light('AREA', (-5, -9, 10), 1500, (1, .95, .86), 3, target=(0, -1, .6), gl=False)
        else: R.bulan = light('AREA', (-9, -8, 4), 1300, (1, .55, .26), 3, target=(0, 0, .8), gl=False)
    if not isi: return R
    s = seed; kg = g.choice(['rotan', 'kayu', 'plastik']); xm = -sp * w * .30; b = R.taruh('meja', x=xm, y=p - .62, gaya='nakas' if g.random() < .3 else 'kayu', ukuran=(.50, .46, .52), warna=o['warna_kayu']); [R.taruh('kursi', x=xm + q * .66, y=p - .62, putar=0, gaya=kg, **({'warna': o['warna_kayu']} if kg == 'kayu' else {})) for q in (-1, 1)]
    if b: x, y, z = b.di(.08, -.05); R.isi['gelas'] = P.gelas(x, y, z, gaya=g.choice(['bening', 'blirik', 'cangkir']), isi=g.choice(['kopi', 'teh']))
    for i, x in enumerate((-w / 2 + .32, w / 2 - .32)): tn = g.choice(['puring', 'lidah mertua', 'palem', 'bunga']); lb = P.LEBAR_DAUN[tn] / 2; R.taruh('pot', x=math.copysign(w / 2 - max(.24, lb + .02), x), y=.20 + lb, tanaman=tn, seed=s + i)
    if R.pintu: x = R.pintu[0].e.location.x; R.isi['keset'] = P.alas(x, p - .30, gaya='keset'); R.isi['sandal'] = P.sandal(x + sp * .62, p - .30, putar=g.choice([0, 180, 25]), warna=g.choice(['hijau', 'biru', 'merah', 'kuning']), letak=g.choice(['rapi', 'terbalik', 'berantakan'])); xs = x + sp * .62; R.penuh.append((xs - .24, xs + .24, p - .54, p - .06, 0))
    r = R.taruh('rak', 'belakang', gaya='bambu', ukuran=(.70, .30, .62), susun=2, seed=s)
    if r: q = r.titik(-.12, 0, r.papan[0]); R.isi['sandal2'] = P.sandal(q.x, q.y, q.z, 0, warna=g.choice(['cokelat', 'hitam', 'biru tua']))
    return R
def uji_ruang(N=6):
    """Dipanggil uji_perlengkapan.py ruang: semua ruangan, N seed; benda saling masuk, kaki menapak, dan pintu bisa dibuka 90 derajat."""
    from uji_perlengkapan import jala, dalam; buruk = 0
    for f in (ruang_tamu, kamar, dapur, lorong, teras):
        for sd in range(1, N + 1):
            kit.reset(); R = f(sd); bpy.context.view_layer.update(); G = {n: jala(b.e.children_recursive) for n, b in R.isi.items() if not n.startswith(('pohon', 'semak'))}; D_ = {}
            for i, b in enumerate(R.pintu): b.buka(90); bpy.context.view_layer.update(); D_[f'pintu{i}'] = jala(b.e.children_recursive); b.buka(0)
            for i, b in enumerate(R.jendela): D_[f'jendela{i}'] = jala(b.e.children_recursive)
            for o in bpy.context.scene.objects:
                if o.parent is None and o.name.startswith(('dinding', 'plafon', 'tiang')): D_[o.name] = jala(o.children_recursive)
            L = list(G) + list(D_); A = {**G, **D_}; X = []
            for i, a in enumerate(L):
                for b in L[i + 1:]:
                    if a in D_ and b in D_: continue
                    if {a, b} == {'karpet', 'x'}: continue
                    m = dalam(A[a], A[b])
                    if m > .010: X.append(f'{a} x {b} {m * 100:.1f} cm')
            for n, b in R.isi.items():
                if n.startswith(('kursi', 'sofa', 'meja', 'lemari', 'kasur', 'nakas', 'dispenser')) and abs(G[n][2][2]) > .009: X.append(f'{n} alas {G[n][2][2]:.3f}')
            buruk += len(X); print(f.__name__, sd, f'{R.w}x{R.p}', R.gaya_dinding, 'AMAN' if not X else X, '| isi:', len(R.isi), flush=True)
    print('RUANG bermasalah', buruk)
