"""Jangan Dihitung Part 4. Baru di sini: Teplok, RumahKarso, foto Lala, Wewe (wujud asli), gandengan. Memakai jd1-jd3."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(_D), 'jd1'))
from dasar import *; from dasar import _muat, _kaku
_muat('jd1_s', 'jd1'); from jd1_s import *; from jd1_s import _isi, _muka, _malam
_muat('jd2_s', 'jd2'); from jd2_s import pegang_senter, pegang_benda, sandal_g
_muat('jd3_s', 'jd3'); from jd3_s import _JRR
from hantu import cekung, urat, gaun, noda, taring, mata as mata_h
from mathutils import Quaternion
muat(_D); DUR = rencana('jd4'); API_ = (1, .56, .20); G4 = [.55]
def isi(p, tgt, k, w=BR, sz=.7): return _isi(p, tgt, k * G4[0], w, sz)
def muka(n, k, d, w=BR, sz=.4): return _muka(n, k * G4[0], d, w, sz)
_JR = {k: tuple(f'{j}_{i}_{k}' for j in ('thumb', 'index', 'middle', 'ring', 'pinky') for i in ('01', '02', '03')) + ('hand_' + k,) for k in 'lr'}
# ---------- lampu teplok yang bisa dibawa
class Teplok:
    """Lampu minyak: titik asal = alas. .api(t, k) tiap frame; .taruh(p, rz)."""
    def __init__(s, p=(0, 0, 0), kuat=1.0):
        s.e = empty('teplok', p); s.e['tempel'] = 1; s.k = kuat; K = Rakit(s.e); kl = bahan('besi', (.13, .16, .13), metal=.4); K.b(kl, [(0, 0), (.052, 0), (.056, .010), (.050, .045), (.024, .062), (.022, .078), (0, .078)], n=28); K.p(kl, [(.050, 0, .02), (.082, 0, .035), (.084, 0, .065), (.030, 0, .072)], .005, n=8); [setattr(o, 'visible_shadow', False) for o in K.jadi('teplok')]
        g = bpy.data.materials.new('kaca_tp'); g.use_nodes = True; nt = g.node_tree; nt.nodes.clear(); o = nt.nodes.new('ShaderNodeOutputMaterial'); mx = nt.nodes.new('ShaderNodeMixShader'); tr = nt.nodes.new('ShaderNodeBsdfTransparent'); gl = nt.nodes.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = .1; tr.inputs['Color'].default_value = (.93, .90, .82, 1); mx.inputs[0].default_value = .07; [nt.links.new(a, b) for a, b in ((tr.outputs[0], mx.inputs[1]), (gl.outputs[0], mx.inputs[2]), (mx.outputs[0], o.inputs[0]))]
        s.g = tube([(0, 0, .078), (0, 0, .098), (0, 0, .125), (0, 0, .160), (0, 0, .215)], .030, g, s.e, 24, [.72, 1.0, 1.22, .92, .62]); s.g.visible_shadow = False; s.m = mat('api_tp' + s.e.name, API_, 1, emit=API_, power=26, fog=False); s.f = ball((0, 0, 0), (.0075, .0075, .021), s.m, s.e, 3); s.f.location = (0, 0, .118); s.f0 = tuple(s.f.scale); s.f.visible_shadow = False; s.l = light('POINT', (0, 0, .135), 22 * kuat, API_, .035, s.e, gl=False); s.api(0)
    def api(s, t, k=1.0): q = k * (1 + .09 * sin(t * 13) + .06 * sin(t * 7.3 + 1)); s.l.data.energy = 22 * s.k * q; s.f.scale = tuple(a * max(.01, b) for a, b in zip(s.f0, (min(1, k * 1.2),) * 2 + (q,))); s.f.hide_render = bool(k < .03); s.f.rotation_euler = (.08 * sin(t * 5), .08 * sin(t * 6.1), 0)
    def taruh(s, p, rz=0): s.e.location = p; s.e.rotation_euler = (0, 0, rz)
def bawa_teplok(n, tp, t, k='r', maju=.34, turun=.22, luar=.02, api=1.0):
    """Teplok berdiri di telapak: jari melingkari alasnya."""
    upd(); q = 1 if k == 'l' else -1; b = titik(n, 'upperarm_' + k, False); f = arah(n, (0, -1, 0)).normalized(); s_ = arah(n, (q, 0, 0)).normalized(); p = b + f * maju - UP * turun + s_ * luar; tgn(n, k, p, f * .9 - s_ * .35 + UP * .05, UP, siku=arah(n, (.35 * q, .5, -1))); n.jari(k, 26, 22); T = n.telapak(k).translation; tp.taruh(T + UP * .018 + f * .012, n.r.rotation_euler.z); tp.api(t, api); upd(); return tp.e.location
# ---------- rumah Pak Karso
FOTO = (-1.79, 1.95, 1.56)
class RumahKarso:
    """Satu ruangan papan, x -1.8..1.8, y 0..4.2, tinggi 2.5. Pintu di dinding belakang (x -.55) membuka ke luar; foto di dinding kiri; meja di kanan."""
    def __init__(s, buka=0, tanpa=(), foto=True, bulan=1.0, isian=1.0, luar_=True):
        G4[0] = 1.55; s.R = R = P_R.Ruang(3.6, 4.2, 2.5, dinding='papan', warna=(.185, .125, .078), lantai='semen', warna_lantai=(.125, .112, .092), plafon='papan', warna_kayu='cokelat tua', pintu=[dict(di='belakang', pos=-.55, gaya='tua', warna=(.095, .060, .036), ukuran=(.92, 2.02), ayun='luar', gelap=False)], jendela=[], lampu=None, isian=1.5 * isian, hari='malam', tanpa=tanpa); s.p = R.pintu[0] if R.pintu else None; s.p and s.p.buka(buka)
        s.m = P.meja(1.28, 2.35, 0, 90, gaya='kayu', warna=(.13, .080, .045), ukuran=(1.0, .62, .74)); s.k = P.kursi(1.28, 1.42, 0, 180, gaya='kayu', warna=(.12, .075, .042)); P.alas(-.15, 1.55, 0, gaya='tikar', warna=(.24, .18, .09), ukuran=(1.7, 1.5)); P.gelas(*s.m.di(.28, -.1), gaya='blirik'); PR.sapu(1.62, 3.95, 0, gaya='lidi', miring=6); P.rak(1.70, 3.30, 1.55, -90, gaya='dinding', isi=True)
        if foto: s.f = foto_lala(FOTO, 90)
        if luar_: TP._tanah(-12, 12, 4.35, 22, rumput=700, benih=6, dekat=12); a = P.pohon(-2.6, 11.5, gaya='bambu', seed=11, tinggi=8); [P.salin(a, x, y, 0, r) for x, y, r in ((-.4, 12.2, 40), (1.8, 11.4, 100), (-4.6, 12.6, 200), (3.8, 12.8, 260), (-1.5, 14.5, 20), (.9, 14.8, 90), (-6.5, 11, 70), (5.6, 11.6, 150))]; light('AREA', (3, 5, 6), 190 * bulan, BU, 2.4, target=(-.5, 9.5, 0), gl=False); s.lb = light('AREA', (-.55, 5.6, 2.3), 30 * bulan, BU, .8, target=(-.4, 2.6, .2), gl=False)
        s.d = light('AREA', (0, 2.0, 2.44), 15.0 * isian, (.55, .74, .95), 2.0, target=(0, 2, 0), gl=False)
def foto_lala(p=(0, 0, 0), putar=0):
    f = _D + '/foto_lala.png'; b = P.bingkai(p[0], p[1], p[2], putar, warna=(.10, .062, .036), ukuran=(.30, .38), gambar=f if os.path.exists(f) else None); return b
# ---------- wewe gombel
class Wewe:
    """Wujud asli: tinggi 2.55 m, rambut putih awut-awutan, kebaya + kain lurik, dua lengan pucat sampai lantai.
    pose(t, x, y, rz, bungkuk=0..1, kepala=(z, x)); tangan(k, titik, arah_jari, arah_telapak, titik_tengah) sesudahnya; rambut(t) terakhir."""
    def __init__(s, tinggi=2.55, lengan=True, rambut=1.0):
        n = s.n = orang('wewe', (0, 0, 0), 0, berkas=DJ, tua=False, warna={'baju': (.040, .072, .070), 'bawahan': (.105, .080, .055)}, pola={'bawahan': ('garis', (.030, .024, .020), .034)}, rambut=rambut); n.nempel, n.tiap, n.depan = [], [], []; s.sk = tinggi / n.tinggi * n.r.scale.x if hasattr(n, 'tinggi') else tinggi / 1.53; s.sk = tinggi / (n.m['top'] + n.m['sol']); n.r.scale = (s.sk,) * 3; n.z = n.m['sol'] * s.sk; n.r.location.z = n.z; n.gerak_lantai = 0
        cekung(n, besar=1.10); urat(n, (.10, .09, .10), .40); mata_h(n, 'nyala', (1, .50, .10), 1.6); taring(n, .010); noda(n.o['baju'], (.03, .024, .016), 6, .52, .8); gn = gaun(n, None, 1.5, 1.15); gn.data.materials.clear(); gn.data.materials.append(bahan('kain', (.135, .100, .065), ('garis', (.030, .022, .018), .052)))
        for h in n.hr:
            m = h['ob'].data.materials[0]; q = next((x for x in m.node_tree.nodes if x.type in ('BSDF_HAIR_PRINCIPLED', 'BSDF_PRINCIPLED')), None)
            for nm in ('Base Color', 'Color'):
                if q and nm in q.inputs: [m.node_tree.links.remove(l) for l in list(q.inputs[nm].links)]; q.inputs[nm].default_value = (.50, .50, .47, 1)
        s.asli = n.rambut; s.liar(); s.L = {}
        if lengan: topeng_kulit(n, _JR['l'] + _JR['r'] + ('lowerarm_l', 'lowerarm_r')); s.L = {k: Lengan(k, kuku_=.050, besar=1.55, jari=1.55, tebal=.046) for k in 'rl'}
    def ukuran(s, h):
        """Ubah tinggi badan (meter); lengannya ikut membesar."""
        n = s.n; k = h / (n.m['top'] + n.m['sol']); n.r.scale = (k,) * 3; n.z = n.m['sol'] * k; s.h_ = h; f = h / 2.55
        for L in s.L.values(): L.sk0 = getattr(L, 'sk0', L.sk); L.tb0 = getattr(L, 'tb0', L.tb); L.sk = L.sk0 * f; L.tb = L.tb0 * f
    def liar(s, M_=520):
        """Helai kusut tambahan: mengembang di sekitar kepala dan jatuh ke dada."""
        n = s.n; H = n.m; g = np.random.default_rng(8); K = 18; u = np.linspace(0, 1, K)[None]; ph = g.uniform(-pi, pi, M_); ph = np.where(np.abs(ph) < .42, np.sign(ph + 1e-6) * g.uniform(.42, 1.2, M_), ph); r0 = np.array([H['a'], H['b']]) * 1.02; zt = H['top'] - .03; L = g.uniform(.28, .62, M_); f = np.clip(u * 4, 0, 1) ** .55; rr = 1 + g.uniform(.10, .75, M_)[:, None] * np.sin(np.clip(u * 1.5, 0, 1) * pi) + g.uniform(0, .5, M_)[:, None] * u; x = np.sin(ph)[:, None] * r0[0] * f * rr + .012 * np.sin(u * 17 + ph[:, None] * 9); y = H['cy'] - np.cos(ph)[:, None] * r0[1] * f * rr + .012 * np.cos(u * 14 + ph[:, None] * 7); z = zt - L[:, None] * u ** 1.25 + .03 * np.sin(u * pi) * g.uniform(0, 1, M_)[:, None]
        hc = bpy.data.hair_curves.new('liar'); hc.add_curves([K] * M_); o = link(bpy.data.objects.new('wewe.liar', hc)); hc.materials.append(n.hr[0]['ob'].data.materials[0]); a = hc.attributes.get('radius') or hc.attributes.new('radius', 'FLOAT', 'POINT'); a.data.foreach_set('value', (np.tile(np.linspace(1, .35, K), M_) * .0011).astype(np.float32)); hc.attributes['position'].data.foreach_set('vector', np.stack([x, y, z], -1).astype(np.float32).ravel()); o['tempel'] = 1; s.lr = o
    def pose(s, t, x, y, rz=0, bungkuk=0, kepala=(0, 0)):
        n = s.n; lepas(n); n.diam(t); n.r.location = (x, y, n.z); n.r.rotation_euler = (0, 0, rz); b = bungkuk; n.putar('spine_01', 16 * b + 2 * sin(t * .9)); n.putar('spine_02', 24 * b); n.putar('spine_03', 22 * b + 1.5 * sin(t * 1.3)); n.kepala(z=kepala[0] + 5 * sin(t * .8), x=kepala[1] - 34 * b); [n.putar('upperarm_' + k, -(26 * b + 10), -4 * q) for q, k in ((1, 'l'), (-1, 'r'))]; upd()
    def tangan(s, k, p, F, N, tengah=(), curl=(22, 14)):
        n = s.n; upd(); a, e, w = (titik(n, q + k, False) for q in ('upperarm_', 'lowerarm_', 'hand_')); L = s.L[k]; L.curl(*curl); tl(L, p, F, N, [Vector(q) for q in tengah] + [w + (w - e).normalized() * .10, w - (w - e) * .15, e.lerp(w, .3)])
    def seret(s, t, maju=.75, lebar=.42, tarik=0.0):
        """Kedua tangan terseret di lantai di depan badan."""
        n = s.n; g = getattr(s, 'h_', 2.55) / 2.55; f = arah(n, (0, -1, 0)).normalized(); r = arah(n, (-1, 0, 0)).normalized(); c = Vector((n.r.location.x, n.r.location.y, 0))
        for k, q in (('r', 1), ('l', -1)): d = tarik + .05 * sin(t * 1.7 + q); p = c + f * (maju + d) * g + r * q * lebar * g + UP * .062 * g; s.tangan(k, p, f * 1.0 + r * q * .10 - UP * .10, (0, 0, -1), [p - f * .34 * g + UP * .10 * g, p - f * .62 * g + r * q * .06 * g + UP * .42 * g])
    def rambut(s, t=0, angin=.25): s.asli(t, angin); upd(); tempel(s.n, 'head', s.lr); [tempel(s.n, b, o) for b, o in s.n.nempel]; [q() for q in s.n.tiap]
    def sembunyi(s, k): [setattr(o, 'hide_render', bool(k)) for o in list(s.n.r.children_recursive) + [s.lr]]; [L.sembunyi(k) for L in s.L.values()]
# ---------- bergandengan
def pasang_tangan(a, ka, b, kb, turun=.31, maju=.02, longgar=0):
    """Tangan ka milik a menggenggam tangan kb milik b di antara keduanya."""
    upd(); A, B_ = titik(a, 'upperarm_' + ka, False), titik(b, 'upperarm_' + kb, False); z = min(A.z, B_.z) - turun * min(a.r.scale.z * a.S, b.r.scale.z * b.S) / .9 + .02; m = (A + B_) / 2; m.z = z; d = (B_ - A); d.z = 0; d.normalize(); f = arah(a, (0, -1, 0)).normalized()
    tgn(a, ka, m - d * .012 + UP * .014, -UP * .75 + d * .35 + f * .35, d * .75 - f * .25, siku=-f - UP * .5 - d * .2); a.jari(ka, 40, 28); tgn(b, kb, m + d * .014 - UP * .010, -UP * .75 - d * .35 + f * .35, -d * .75 - f * .25, siku=-f - UP * .5 + d * .2); b.jari(kb, 40, 28); return m
RNT = ('putri', 'danu', 'wahyu')
def barisan(n, A, t, y, detik, x0=.75, dy=.46, dx=.50, jarak=1.9, kepala=None):
    """Tari di depan, anak bergandengan miring ke belakang; semuanya berjalan ke -y."""
    L = [n] + list(A.values()); [(jalan(q, 'walk' if i == 0 else 'walk-relaxed', (x0 - dx * i, y + dy * i), (x0 - dx * i, y + dy * i - jarak), t, detik=detik, mulai=.3 * i), q.kepala(x=0)) for i, q in enumerate(L)]; kepala and kepala(); [pasang_tangan(a, 'r', b, 'l') for a, b in zip(L, L[1:])]; return L
def rnt(kk=RNT, r=.8): return {k: ANAK[k]((0, 0, 0), 0, rambut=r) for k in kk}
# ---------- s01-s04 halaman
def s01a():
    H = _malam(); n = tari(); A = rnt(); isi((1.4, 1.0, 2.6), (0, 3.4, 1.0), 34, BU, 1.0); isi((-2.2, 2.0, 1.8), (0, 3.6, .9), 12, BR, .8); c = Cam(29); T = max(3.0, DUR('s01a') + .3)
    def u(t, d):
        H.angin(t, .7); y = 5.0; barisan(n, A, t, y, T, jarak=2.6); n.ekspresi(takut=.45, kedip=kd(t)); n.rambut(t, .6); [(a.ekspresi(takut=.3, kedip=kd(t, i)), a.rambut(t, .4)) for i, a in enumerate(A.values())]; kam(c, t, d, (.55, -1.55, 1.42), (-.02, 5.0, 1.12), (-.05, -.25, 0), .008)
    return u
def s02a():
    H = _malam(rumput=.6); n = tari(); A = rnt(('putri',)); isi((1.6, .9, 2.0), (.7, 2.6, 1.4), 16, BR, .6); c = Cam(46); T = max(2.8, DUR('s02a') + .3)
    def u(t, d):
        H.angin(t, .7); q = ease((t - .5) / .6) * (1 - ease((t - 2.3) / .6)); barisan(n, A, t, 4.0, T, jarak=1.7, kepala=lambda: (n.putar('spine_03', 0, 0, -26 * q), n.kepala(z=-66 * q, x=3))); lirik(n, -.0018 * q, 0); n.ekspresi(takut=.5, kedip=kd(t)); n.rambut(t, .6); [(a.ekspresi(takut=.3), a.rambut(t, .4)) for a in A.values()]; y = n.r.location.y; a, b = shake(t, .008); c.at((1.02 + a, y - 2.15, 1.52 + b), (.60, y, 1.30))
    return u
def s02b():
    H = _malam(rumput=.4, bambu=.5); H.p.buka(86); L = Lengan('l', kuku_=.034, besar=1.25); isi((-1.0, 7.0, 2.2), (-1.8, 8.95, 1.5), 9, BU, .5); isi((-2.9, 7.4, 1.8), (-1.8, 8.95, 1.5), 5, KN, .4); c = Cam(44)
    def u(t, d): H.angin(t, .3); q = ease((t - .15) / 1.0); w = ease((t - 1.0) / .5); L.curl(14 + 26 * w, 10 + 14 * w); p = Vector((-1.92 + .20 * q, 8.905 - .012 * (1 - w), 1.50)); tl(L, p + Vector((-.16 * (1 - q), .05 * (1 - q), 0)), (1, .05 - .10 * (1 - q), .12), (0, 1, 0), [Vector((-2.02 - .06 * (1 - q), 8.90, 1.42)), Vector((-2.17, 9.10, 1.36)), Vector((-2.24, 9.6, 1.28)), Vector((-2.2, 10.4, 1.2))]); kam(c, t, d, (-1.30, 6.75, 1.56), (-1.86, 8.95, 1.50), (-.05, .35, 0), .003)
    return u
def _s03(cam, tj, geser, ld):
    H = _malam(rumput=.7); n = tari(); A = rnt(r=.6); isi((.6, .4, 1.4), (0, 3.2, .8), 16, BR, .8); isi((-2.4, 1.6, 2.2), (-.2, 3.4, .8), 20, BU, .9); c = Cam(ld)
    def u(t, d):
        H.angin(t, .7); barisan(n, A, t, 3.6, max(2.6, d + .2), jarak=1.0); n.rambut(t, .5); [a.rambut(t, .4) for a in A.values()]; y = n.r.location.y - 3.6; e = ease(t / d); a, b = shake(t, .006); c.at((cam[0] + a + geser * e, cam[1] + y, cam[2] + b), (tj[0] + geser * e, tj[1] + y, tj[2]))
    return u
def s03a(): return _s03((.62, 1.55, .34), (.40, 3.9, 1.02), -.30, 30)
def s03b(): return _s03((-.25, 1.85, .36), (-.48, 4.4, .98), -.45, 31)
def s04a():
    H = _malam(rumput=.5); n = tari(); muka(n, 7, (.6, -.6, .2), BU); isi((-.6, 1.2, 1.8), (0, 2.4, 1.4), 7, BR, .5); c = Cam(58); a = W('s04a', 'ketukan', 1.2)
    def u(t, d): H.angin(t, .4 * (1 - ease((t - a) / .4))); q = ease((t - a - .10) / .22); w = ease((t - a - 1.25) / .5); siap(n, t * .3, 0, 2.4, 0); n.putar('spine_03', 0, 0, -22 * w); n.kepala(z=-62 * w, x=2 - 4 * q); lirik(n, -.0022 * max(0, q - w) - .001 * w, 0); n.ekspresi(kaget=.45 * q, takut=.35 + .2 * q, kedip=1 if a - .12 < t < a else 0); n.rambut(t, .3); h = kepala_(n, .02); kam(c, t, d, (h.x - .72, h.y - 1.18, h.z + .03), tuple(h - UP * .03), (.05, .10, 0), .003)
    return u
def s04b():
    H = _malam(rumput=.6); n = danu((-.2, 3.2, 0), -.25); m = putri((.42, 2.75, 0), -.1); isi((-1.4, 1.6, 1.8), (-.3, 3.2, .9), 13, BR, .6); isi((1.4, 3.4, 2.2), (-.2, 3.2, .9), 12, BU, .7); c = Cam(38)
    def u(t, d): H.angin(t, 0); siap(m, t * .3, .42, 2.75, -.1); siap(n, t * .3, -.2, 3.2, -.25); q = ease((t - .2) / .6); n.putar('spine_03', 0, 0, -20 * q); n.kepala(z=-56 * q, x=8); n.ekspresi(kaget=.35 * q, takut=.45, kedip=kd(t)); pasang_tangan(m, 'r', n, 'l'); m.kepala(z=-40 * q); m.ekspresi(takut=.4); b = titik(n, 'upperarm_r', False); g = .5 + .5 * sin(t * 5); tgn(n, 'r', b + Vector((-.24, .26, -.20)), (-.6, .72, -.10), (0, .1, -1), siku=(-.6, -.1, -.8)); n.jari('r', 24 + 34 * g, 18 + 16 * g); n.rambut(t, .1); m.rambut(t, .1); kam(c, t, d, (-1.55, 1.05, 1.24), (-.30, 3.25, .92), (-.05, .14, 0), .004)
    return u
# ---------- s05-s07 rumah Pak Karso
def s05a():
    R = RumahKarso(); tp = Teplok(kuat=1.3); m = karso((0, 0, 0), pi); n = tari(); A = rnt(('putri', 'danu')); isi((-.4, 5.6, 2.0), (-.5, 4.6, 1.2), 5, BU, .5); c = Cam(28); T = max(1.4, DUR('s05a') - 1.3)
    def u(t, d):
        q = ease((t - .25) / .8); R.p.buka(96 * q); siap(m, t * .3, .30, 3.42, pi + .55 - .75 * q); bawa_teplok(m, tp, t, 'r', .32, .10); m.kepala(z=8 * q, x=4); g = Vector(R.p.gagang('depan')); q < .22 and tgn(m, 'l', g + Vector((.02, -.05, 0)), (-.5, .8, 0), (.4, .9, 0), siku=(-.5, -.6, -.8), gaya='genggam_gagang'); m.rambut(t, 0); w = max(0, t - .95)
        for i, (x, y0, y1, a) in enumerate(((-.55, 5.15, 3.35, n), (-.86, 5.75, 3.92, A['putri']), (-.30, 5.95, 4.15, A['danu']))): jalan(a, 'walk' if a is n else 'walk-relaxed', (x, y0), (x - (.18 if i == 0 else 0), y1), w, detik=T, mulai=.2 * i); a.kepala(z=-14 if i == 0 else 0, x=2); a.ekspresi(takut=.45, kedip=kd(t, i)); a.rambut(t, .2)
        kam(c, t, d, (.95, .32, 1.62), (-.32, 3.9, 1.12), (-.05, .12, 0), .005)
    return u
def _tepl_muka(n, tp, t, k='r', **a): return bawa_teplok(n, tp, t, k, **a)
def s05b():
    R = RumahKarso(buka=96); tp = Teplok(kuat=.5); m = karso(); isi((-.6, 2.2, 1.7), (.3, 3.4, 1.5), 4, BU, .4); c = Cam(60)
    def u(t, d): siap(m, t * .3, .30, 3.35, -.75); bawa_teplok(m, tp, t, 'r', .30, .06, .06); m.kepala(z=4, x=6); m.ekspresi(kedip=1 if 1.1 < t < 1.24 else .12); m.rambut(t, 0); h = kepala_(m, .02); kam(c, t, d, (h.x + .28, h.y - 1.34, h.z - .02), tuple(h - UP * .06), (-.03, .10, 0), .003)
    return u
def s06a():
    R = RumahKarso(buka=0); tp = Teplok(kuat=.55); n = tari((-1.02, 1.95, 0), -pi / 2); isi((.3, 1.0, 1.9), (-1.0, 1.9, 1.3), 4, BU, .6); c = Cam(38)
    def u(t, d): q = ease((t - .2) / 1.0); siap(n, t * .3, -1.10, 2.10, -pi / 2 - .25 + .1 * q); bawa_teplok(n, tp, t, 'l', .36, .34 - .30 * q); n.kepala(z=6, x=-2); n.ekspresi(kaget=.30 * q, takut=.2, kedip=kd(t)); n.rambut(t, .05); kam(c, t, d, (.42, .72, 1.52), (-1.42, 2.02, 1.38), (-.08, .05, 0), .004)
    return u
def _foto_dekat(lens): R = RumahKarso(luar_=False); tp = Teplok(kuat=.26); isi((-.9, 1.4, 1.9), FOTO, 1.2, BR, .4); return R, tp, Cam(lens)
def s06b():
    R, tp, c = _foto_dekat(58)
    def u(t, d): tp.taruh((-1.42, 2.22 - .05 * sin(t * .8), 1.30 + .02 * sin(t * 1.3))); tp.api(t); kam(c, t, d, (-.72, 1.78, 1.60), (-1.78, 1.96, 1.55), (-.28, .05, -.03), .004)
    return u
KF, TF = (-1.28, 2.62), (-.30, 1.86)
def s07a():
    R = RumahKarso(); tp = Teplok((-1.5, 2.95, 0)); m = karso(); n = tari(); bx = P.meja(-1.52, 3.02, 0, 90, gaya='nakas', warna=(.12, .075, .042), ukuran=(.40, .38, .78)); tp.taruh((-1.50, 2.98, bx.atas)); isi((-.3, 1.6, 2.0), (-1.2, 2.6, 1.4), 7, KN, .6); isi((.6, .6, 2.0), (-.6, 1.7, 1.3), 4, BU, .5); c = Cam(30)
    def u(t, d): tp.api(t); siap(m, t * .3, *KF, .55); m.kepala(z=-10 + 24 * ease((t - .5) / .8), x=6); ucap_tokoh(m, 'PAK KARSO', 's07a', t, sedih=.55); m.rambut(t, 0); siap(n, t * .3, *TF, yaw((*TF, 0), (*KF, 0))); n.kepala(x=2, y=3 * sin(t)); n.rambut(t, .05); kam(c, t, d, (-.22, .30, 1.58), (-1.22, 2.35, 1.42), (-.05, .06, 0))
    return u
def s07b():
    R, tp, c = _foto_dekat(50); m = karso((-1.22, 2.40, 0), -1.2)
    def u(t, d): tp.taruh((-1.36, 2.34, 1.24)); tp.api(t); siap(m, t * .3, -1.22, 2.24, -pi / 2 + .45); m.kepala(x=6); q = ease((t - .15) / .7); z = 1.60 - .10 * ease((t - 1.0) / 1.4); F = Vector((-.90, -.40, .12)).normalized(); tip = Vector((-1.752, 1.985 + .02 * sin(t * 1.4), z)); tgn(m, 'r', tip - F * (.165 + .10 * (1 - q)), F, (-.35, .55, -.55), siku=(.3, .8, -.9), gaya='tunjuk'); m.rambut(t, 0); kam(c, t, d, (-.70, 1.42, 1.62), (-1.76, 1.99, 1.54), (-.10, .06, -.02), .003)
    return u
# ---------- s08-s09 kilas balik di kelas
def s08a():
    K = Kelas('siang', isian=.34, lampu=.01); m = karso(); b = Absen(1); b.e.location = (1.26, 5.80, K.mg.atas + .008); b.e.rotation_euler = (0, 0, pi); tp = Teplok((1.68, 5.62, K.mg.atas), kuat=.7); pn = balok_([(0, 0, 0, .007, .007, .13)], mat('pena', (.03, .04, .10), .4), 'pena')[0]; pn['tempel'] = 1; isi((.2, 4.8, 1.7), (1.2, 6.1, 1.1), 7, BU, .6); c = Cam(42)
    def u(t, d): tp.api(t); sikap(m, 'duduk', t, kursi=K.kg, maju=12); m.putar('neck_01', 14); m.kepala(x=26, z=-4); m.ekspresi(sedih=.35, kedip=.30 + kd(t, 3) * .7); w = .05 * (t / d) ; tip = Vector((1.19 - w, 5.905 + .006 * sin(t * 17), K.mg.atas + .020)); tgn(m, 'r', tip + Vector((-.045, .075, .040)), (.45, -.85, -.25), (.35, .05, -1), siku=(-.9, .3, -.2)); m.jari('r', 46, 34); pn.location = tip + Vector((-.014, .022, .058)); pn.rotation_euler = (-.38, -.22, 0); tgn(m, 'l', Vector((1.44, 5.94, K.mg.atas + .035)), (-.5, -.85, 0), (0, 0, -1), siku=(.9, .3, -.2)); m.rambut(t, 0); kam(c, t, d, (.10, 4.42, 1.52), (1.22, 6.02, .98), (.08, .10, 0))
    return u
def s08b():
    K = Kelas('siang', isian=.34, lampu=.01); m = karso(); b = Absen(1); b.e.location = (1.26, 5.80, K.mg.atas + .008); b.e.rotation_euler = (0, 0, pi); tp = Teplok((1.62, 5.66, K.mg.atas), kuat=.55); pn = balok_([(0, 0, 0, .007, .007, .13)], mat('pena', (.03, .04, .10), .4), 'pena')[0]; pn['tempel'] = 1; c = Cam(58)
    def u(t, d): tp.api(t); sikap(m, 'duduk', t, kursi=K.kg, maju=12); tip = b.di(.90, .955 - .015 * ease(t / 1.2), .012) + Vector((.004 * sin(t * 13), .004 * cos(t * 13), 0)); tgn(m, 'r', tip + Vector((-.055, .075, .040)), (.45, -.85, -.25), (.35, .05, -1), siku=(-.9, .3, -.2)); m.jari('r', 46, 34); pn.location = tip + Vector((-.014, .022, .058)); pn.rotation_euler = (-.38, -.22, 0); m.rambut(t, 0); kam(c, t, d, (1.02, 6.20, 1.24), (1.17, 5.90, .755), (.02, -.05, -.05), .002)
    return u
def _dekat_karso(s, psi=.55, sud=40, dz=0, lens=62, kuat=1.0, pos=KF, api=(-.40, 1.95, 1.15)):
    R = RumahKarso(); m = karso(); tp = Teplok(api, kuat=.9 * kuat); isi((-.2, 3.2, 1.9), (*pos, 1.4), 3, BU, .4); c = Cam(lens); return R, m, tp, c
def s09a():
    R, m, tp, c = _dekat_karso('s09a'); p = Vector((*KF, 1.4))
    def u(t, d): tp.api(t); siap(m, t * .3, *KF, .55); m.kepala(z=6, x=2); ucap_tokoh(m, 'PAK KARSO', 's09a', t, sedih=.62, takut=.25); lirik(m, .0004, -.0004); m.rambut(t, 0); h = kepala_(m, .02); a_ = .55 - .72; e = ease(t / d); x, y = shake(t, .003); c.at((h.x + sin(a_ + 1.45) * (1.34 - .12 * e) + x, h.y - cos(a_ + 1.45) * (1.34 - .12 * e), h.z + .02 + y), tuple(h - UP * .03))
    return u
def s09b():
    K = Kelas('siang', isian=.55, lampu=.01); A = K.anak('lala', part=1); n = A['lala']; isi((-1.4, 4.4, 1.9), (.7, 4.3, .9), 9, PG, .7); c = Cam(35)
    def u(t, d): K.duduk(n, 'lala', t * .4); q = ease((t - .2) / .9); tatap(n, (-2.3, 4.1, 1.45), q); tangan_meja(n, K, 'lala'); n.ekspresi(senyum=.80, kedip=kd(t)); n.rambut(t, 0); kam(c, t, d, (-1.05, 6.75, 1.95), (.52, 3.85, .80), (.06, -.22, -.05), .003)
    return u
# ---------- s10-s13 dipeluk
PT = (.02, 1.72)
def peluk_dua(n, A, t, rapat=1.0, rz=0, tinggi=.03):
    """Tari berdiri memeluk anak di kiri dan kanannya."""
    siap(n, t * .3, *PT, rz); f = arah(n, (0, -1, 0)).normalized(); l_ = arah(n, (1, 0, 0)).normalized(); O = Vector((*PT, 0))
    for k, q in (('danu', 1), ('putri', -1)):
        a = A.get(k)
        if a: p = O + l_ * q * .345 + f * .10; siap(a, t * .3 + q, p.x, p.y, rz - q * .55); a.kepala(z=q * -18, x=4); upd(); s_ = titik(a, 'upperarm_' + ('l' if q > 0 else 'r'), False); tgn(n, 'l' if q > 0 else 'r', s_ + l_ * q * .035 + UP * .035 + f * .02, f * .75 - l_ * q * .25 - UP * .35, -l_ * q * .8 - UP * .6, siku=l_ * q - UP * .5 - f * .3); n.jari('l' if q > 0 else 'r', 20, 14)
def s10a():
    R = RumahKarso(tanpa=('depan',)); n = tari(); A = rnt(('putri', 'danu')); tp = Teplok((1.2, 2.1, .74), kuat=1.6); isi((-1.0, .3, 1.8), (0, 1.7, 1.2), 9, KN, .6); isi((1.0, .4, 1.6), (0, 1.7, 1.2), 4, BU, .5); c = Cam(43)
    def u(t, d): tp.api(t); peluk_dua(n, A, t, rz=-.35); n.kepala(z=-8, x=2, y=4 * sin(t * 1.4)); ucap(n, 's10a', t, marah=.62, sedih=.15); n.rambut(t, .05); [(a.ekspresi(takut=.55, kedip=kd(t, i)), a.rambut(t, 0)) for i, a in enumerate(A.values())]; kam(c, t, d, (.62, -.62, 1.46), (-.02, 1.68, 1.13), (-.05, .10, 0))
    return u
def s11a():
    R = RumahKarso(foto=False); m = karso(); b = P.bingkai(0, 0, 0, 0, warna=(.10, .062, .036), ukuran=(.24, .30), gambar=_D + '/foto_lala.png'); tp = Teplok((-1.05, 1.95, 1.02), kuat=.62); isi((-1.9, 1.6, 1.9), (*KF, 1.3), 2.5, BU, .4); c = Cam(54)
    def u(t, d): tp.api(t); siap(m, t * .3, *KF, .25); m.putar('neck_01', 12); m.kepala(x=26 + 3 * sin(t), z=0); ucap_tokoh(m, 'PAK KARSO', 's11a', t, sedih=.70); lirik(m, 0, -.0014); f = arah(m, (0, -1, 0)).normalized(); r = arah(m, (-1, 0, 0)).normalized(); p = Vector((*KF, 1.16)) + f * .36; y = (f * .62 + UP * .78).normalized(); z = -f; zz = (-f * .78 + UP * .62).normalized(); M = Matrix((-r, -zz, y)).transposed().to_4x4(); M.translation = p; b.e.matrix_world = M; [(tgn(m, k, p + r * q * .135 - y * .03 - zz * .012, -r * q * .35 + y * .55 + f * .2, zz * .5 - r * q * .8, siku=r * q * .8 - UP), m.jari(k, 26, 14)) for k, q in (('r', 1), ('l', -1))]; m.rambut(t, 0); h = kepala_(m, 0); kam(c, t, d, (h.x + .98, h.y - 1.05, h.z + .02), (h.x + .06, h.y - .08, h.z - .15), (-.05, .08, 0), .003)
    return u
def s11b():
    R = RumahKarso(foto=False); m = karso(); tp = Teplok((-.62, 1.72, 1.10), kuat=.62); isi((-1.7, 1.6, 1.9), (*KF, 1.4), 3, BU, .4); c = Cam(66)
    def u(t, d): tp.api(t); siap(m, t * .3, *KF, .25); m.putar('neck_01', 10); m.kepala(x=20 + 3 * sin(t), z=0); ucap_tokoh(m, 'PAK KARSO', 's11b', t, sedih=.75); lirik(m, 0, -.0014); m.rambut(t, 0); h = kepala_(m, 0); kam(c, t, d, (h.x - .22, h.y - 1.32, h.z - .10), (h.x, h.y, h.z + .01), (.02, .10, 0), .003)
    return u
def debu_jatuh(n_=70, y=(1.0, 3.0), x=(-1.1, .9), z=2.46):
    g = random.Random(5); m = mat('debu_j', (.45, .38, .28), 1, emit=(.45, .36, .24), power=.25); L = [(ball((0, 0, 0), (g.uniform(.0025, .006),) * 3, m, None, 1), g.uniform(*x), g.uniform(*y), g.uniform(0, .5), g.uniform(.5, 1.0)) for _ in range(n_)]; [o.__setitem__('tempel', 1) for o, *_ in L]
    def u(t, T0):
        for o, a, b, w, v in L: q = max(0, t - T0 - w); o.location = (a + .03 * sin(q * 3 + b * 9), b, z - .5 * v * q - .35 * q * q); o.hide_render = bool(q <= 0 or o.location.z < .02)
    return u
def s12a():
    R = RumahKarso(); tp = Teplok((1.2, 2.1, .74), kuat=2.0); db = debu_jatuh(); isi((.0, 1.0, 1.3), (-.1, 2.2, 2.5), 6, KN, .6); c = Cam(26)
    def u(t, d): tp.api(t); db(t, .25); kam(c, t, d, (.30, .42, .62), (-.15, 2.45, 2.42), (0, .12, .03), .004)
    return u
def s12b():
    R = RumahKarso(); tp = Teplok((1.20, 2.12, R.m.atas), kuat=.8); isi((.2, 1.6, 1.7), (1.2, 2.1, .9), 2.0, BU, .4); c = Cam(54); a = W('s12b', 'apinya', 1.6)
    def u(t, d): k = 1 - ease((t - a - .02) / .16); tp.api(t * (1 + 2 * ease((t - .1) / .5)), k * (1 - .25 * max(0, sin(t * 21)) * ease(t / .5)) if k > .02 else 0); kam(c, t, d, (.34, 1.45, 1.10), (1.20, 2.12, .87), (.05, .04, 0), .002)
    return u
class Korek:
    def __init__(s): s.e = empty('korek'); s.e['tempel'] = 1; tube([(0, 0, 0), (0, 0, .055)], .0014, mat('batang_k', (.40, .28, .15), .8), s.e, 6); s.m = mat('api_k', API_, 1, emit=API_, power=30, fog=False); s.f = ball((0, 0, 0), (.0055, .0055, .013), s.m, s.e, 3); s.f.location = (0, 0, .066); s.f0 = tuple(s.f.scale); s.f.visible_shadow = False; s.l = light('POINT', (0, 0, .075), 1, API_, .02, s.e, gl=False)
    def api(s, t, k): q = k * (1 + .12 * sin(t * 15) + .08 * sin(t * 8.1)); s.l.data.energy = 9 * q; s.f.scale = tuple(a * max(.01, q) for a in s.f0); s.f.hide_render = bool(k < .03)
def s13a():
    R = RumahKarso(tanpa=('depan',)); n = tari(); A = rnt(('danu',)); m = karso(); kr = Korek(); r2 = isi((-.5, .3, 1.7), (0, 1.7, 1.2), 7, KN, .5); e2 = r2.data.energy; c = Cam(29)
    def u(t, d):
        k = ease((t - .25) / .22); r2.data.energy = e2 * k; peluk_dua(n, A, t, rz=-.15); P2 = titik(n, 'pelvis', False); f = arah(n, (0, -1, 0)).normalized(); l_ = arah(n, (1, 0, 0)).normalized(); tgn(n, 'r', Vector((*PT, 1.00)) - l_ * .36 + f * .14, f * .8 + l_ * .35 - UP * .2, l_ * .8 - UP * .4, siku=-l_ - UP * .5); n.jari('r', 22, 14); w = ease((t - 1.0) / .5); n.kepala(z=26 - 60 * w, x=8 + 8 * w); n.ekspresi(takut=.45, kaget=.5 * w, kedip=0); n.rambut(t, .05); a = A['danu']; a.ekspresi(takut=.5, kedip=kd(t)); a.rambut(t, 0); siap(m, t * .3, -.98, 1.15, pi - .55); h_ = titik(m, 'upperarm_l', False) if 0 else titik(m, 'upperarm_r', False); p = Vector((-.62, 1.02, 1.22)); tgn(m, 'r', p, (.55, .55, .55), (-.2, .2, -.9) if 0 else (.6, -.5, .2), siku=(.2, -.7, -1)); m.jari('r', 48, 34); kr.e.location = p + Vector((.05, .055, .060)); kr.api(t, k); m.kepala(z=10, x=6); m.ekspresi(sedih=.4); m.rambut(t, 0); kam(c, t, d, (.30, -.78, 1.52), (-.24, 1.55, 1.10), (-.05, .10, 0))
    return u
# ---------- s14-s17 dia masuk
def peluk_danu(n, a, t, x=.55, y=1.35, rz=pi, kepala_a=0):
    """Tari berlutut memeluk Danu di depan dadanya. Kembalikan arah hadapnya."""
    sikap(n, 'berlutut', t, di=(x, y), rz=rz); upd(); f = arah(n, (0, -1, 0)).normalized(); l_ = arah(n, (1, 0, 0)).normalized(); p = Vector((x, y, 0)) + f * .41; siap(a, t * .3, p.x, p.y, rz + pi - .10); upd(); b = titik(a, 'spine_02', False); [(tgn(n, k, b + f * .115 + l_ * q * .035 + UP * (.10 if q > 0 else -.03), -l_ * q * .95 + f * .1, -f, siku=l_ * q * 1.0 - UP * .5), n.jari(k, 14, 10)) for k, q in (('l', 1), ('r', -1))]; return f, l_
def s14a():
    R = RumahKarso(); w = Wewe(); isi((.6, .8, 1.8), (-.5, 3.4, 1.4), 9, BR, .7); isi((-1.3, 1.0, 1.2), (-.5, 3.6, 1.2), 5, KN, .6); c = Cam(28); a = W('s14a', 'kebuka', .8) + .25
    def u(t, d):
        q = ease((t - .10) / .85); R.p.buka(100 * q); g = ease((t - a) / max(1.0, d - a + .1)); y = 5.25 - 1.35 * g; w.pose(t, -.55, y, 0, 1.15 - .1 * g, (0, 0)); w.seret(t, .72, .26, .05 * sin(t * 2.2)); w.rambut(t); kam(c, t, d, (.42, .25, 1.12), (-.42, 4.0, 1.22), (-.04, .18, 0), .005)
    return u
def s14b():
    R = RumahKarso(buka=100); w = Wewe(); isi((.7, .9, 1.0), (-.4, 2.9, 1.7), 11, BR, .7); isi((-1.4, 1.4, .8), (-.4, 2.9, 1.6), 6, KN, .6); c = Cam(25)
    def u(t, d): q = ease((t - .1) / 1.7); w.pose(t, -.45, 2.95, .06, 1.05 - .62 * q, (6 * q, 10 * q)); w.seret(t, .62, .44); w.rambut(t); kam(c, t, d, (.32, .72, .52), (-.38, 2.85, 1.62), (-.03, .06, 0), .004)
    return u
def s15a():
    R = RumahKarso(buka=100); w = Wewe(lengan=False); topeng_kulit(w.n, _JR['l'] + _JR['r']); l1 = isi((.3, 1.0, 1.7), (-.4, 2.6, 2.0), 8, KN, .4); isi((-1.3, 1.8, 2.1), (-.45, 2.6, 2.0), 5, BU, .4); c = Cam(56)
    def u(t, d): w.pose(t, -.45, 2.95, .10, .52, (10 * ease((t - .3) / 1.4), 4)); w.rambut(t); h = titik(w.n, 'head', False) + Vector((0, 0, .10)); kam(c, t, d, (h.x + .62, h.y - 1.42, h.z - .14), (h.x, h.y - .05, h.z - .06), (-.06, .22, 0), .003)
    return u
def s15b():
    R = RumahKarso(buka=100, tanpa=('plafon',)); w = Wewe(); n = tari(); a = danu(); isi((.2, 1.6, 2.2), (-.2, 1.9, 0), 12, BR, .7); isi((1.2, .5, 1.8), (.4, 1.4, .3), 7, KN, .6); c = Cam(31)
    def u(t, d): peluk_danu(n, a, t, .42, .95); n.rambut(t, 0); a.rambut(t, 0); q = ease(t / d); w.pose(t, -.42, 3.05, .22, .75); w.seret(t, .78 + .52 * q, .26 - .06 * q); w.rambut(t); kam(c, t, d, (.05, .62, 3.35), (.02, 1.92, 0), (0, .05, -.25), .003)
    return u
XP = (.55, 1.25)
def _peluk_set(lens, kuat=1.0, tanpa=()): R = RumahKarso(buka=100, tanpa=tanpa); n = tari(); a = danu(); isi((-1.2, .8, 1.6), (.5, 1.5, 1.0), 8 * kuat, KN, .5); isi((1.5, 2.6, 1.8), (.5, 1.5, 1.0), 7 * kuat, BU, .5); return R, n, a, Cam(lens)
def s16a():
    R, n, a, c = _peluk_set(44)
    def u(t, d): peluk_danu(n, a, t, *XP, rz=pi + .25); q = ease((t - .6) / .8); n.kepala(z=0, x=14); n.ekspresi(takut=.5, sedih=.3, kedip=kd(t)); n.rambut(t, .1); a.kepala(x=6 - 28 * q, z=8); a.ekspresi(sedih=.5, takut=.3, kedip=kd(t, 2)); a.rambut(t, 0); kam(c, t, d, (-1.32, 1.62, 1.16), (.44, 1.46, .98), (.10, 0, 0))
    return u
def s16b():
    R, n, a, c = _peluk_set(60)
    def u(t, d): peluk_danu(n, a, t, *XP, rz=pi + .25); n.kepala(z=0, x=14); n.rambut(t, .1); a.kepala(x=-20, z=6, y=3 * sin(t * 1.2)); ucap_tokoh(a, 'DANU', 's16b', t, sedih=.62, takut=.2); a.rambut(t, 0); h = kepala_(a, .02); kam(c, t, d, (h.x - .82, h.y - 1.02, h.z + .12), tuple(h - UP * .04), (.06, .08, 0), .003)
    return u
def s16c():
    R, n, a, c = _peluk_set(66)
    def u(t, d): peluk_danu(n, a, t, *XP, rz=pi + .25); n.kepala(z=0, x=16); n.ekspresi(sedih=.4); n.rambut(t, .1); a.kepala(x=-16, z=4, y=4 * sin(t * 1.2)); ucap_tokoh(a, 'DANU', 's16c', t, sedih=.75, takut=.15); a.rambut(t, 0); h = kepala_(a, .02); kam(c, t, d, (h.x - 1.08, h.y - .56, h.z + .06), tuple(h - UP * .03), (.08, .04, 0), .003)
    return u
def s17a():
    R, n, a, c = _peluk_set(50); k0 = W('s17a', 'ketukan', .46)
    def u(t, d): peluk_danu(n, a, t, *XP, rz=pi + .25); q = ease((t - k0 - .08) / .15); n.kepala(z=0, x=16 - 14 * q); n.ekspresi(kedip=(1 - q), kaget=.6 * q, takut=.4); n.rambut(t, .1); a.kepala(x=6, z=8); a.ekspresi(kedip=1); a.rambut(t, 0); kam(c, t, d, (-.92, 2.30, 1.36), (.46, 1.36, .98), (.05, -.04, 0), .003)
    return u
def s17b():
    R, n, a, c = _peluk_set(32, 1.1, ('depan',)); k0 = -2
    def u(t, d):
        peluk_danu(n, a, t, .15, 1.95, rz=-.45); g = t > k0 + .12; a.r.location.z -= 9; upd(); q = ease((t - .2) / .7); w = ease((t - 1.3) / .8); n.kepala(x=6 + 16 * q, z=0 + 10 * w); n.ekspresi(kaget=.5 * q, takut=.4, sedih=.4 * w, kedip=0); n.rambut(t, .15 + .7 * max(0, 1 - t * 1.5)); a.rambut(t, 0); kam(c, t, d, (-.62, -.55, 1.42), (.08, 1.80, .70), (.03, .12, 0))
    return u
# ---------- s18-s20
def _lutut_berdua(lens):
    R = RumahKarso(buka=100); n = tari(); m = karso(); tp = Teplok((-.62, 1.22, .012), kuat=.9); isi((-.9, .4, 1.5), (.1, 1.7, 1.0), 4, KN, .5); isi((-.5, 3.3, 1.5), (.4, 1.7, 1.0), 4, BR, .5); return R, n, m, tp, Cam(lens)
TL, KL = (.42, 1.62), (-.34, 1.98)
def s18a():
    R, n, m, tp, c = _lutut_berdua(54)
    def u(t, d): tp.api(t); sikap(n, 'berlutut', t, di=TL, rz=pi - .5); n.kepala(x=24); n.ekspresi(sedih=.6, kedip=.3); n.rambut(t, 0); psi = yaw((*KL, 0), (*TL, 0)); sikap(m, 'berlutut', t, di=KL, rz=psi - .1); m.kepala(x=0, z=4 + 4 * sin(t)); ucap_tokoh(m, 'PAK KARSO', 's18a', t, sedih=.55); m.rambut(t, 0); h = kepala_(m, 0); kam(c, t, d, (h.x + .30, h.y - 1.62, h.z + .12), (h.x + .06, h.y, h.z - .08), (-.03, .12, 0), .003)
    return u
def s18b():
    R, n, m, tp, c = _lutut_berdua(46)
    def u(t, d): tp.api(t); q = ease((t - .5) / .9); sikap(n, 'berlutut', t, di=TL, rz=pi + .2); n.kepala(x=24 - 24 * q, z=4 + 22 * q); n.ekspresi(sedih=.5 - .3 * q, kaget=.18 * q, kedip=.3 * (1 - q)); n.rambut(t, .1); sikap(m, 'berlutut', t, di=KL, rz=yaw((*KL, 0), (*TL, 0))); m.kepala(x=6); ucap_tokoh(m, 'PAK KARSO', 's18b', t, sedih=.5); m.rambut(t, 0); kam(c, t, d, (.88, 3.55, 1.12), (.22, 1.70, .92), (-.04, -.08, 0), .003)
    return u
def s19a():
    L = TP.jalan_kampung(seed=12, hari='malam', pos=False); L.nyala(0); c = Cam(26); L.bulan.data.energy *= 1.3
    for o in bpy.data.objects:
        if o.type == 'LIGHT' and o.data.type == 'POINT': o.data.energy = 0
    for m in bpy.data.materials:
        if m.use_nodes:
            q = next((x for x in m.node_tree.nodes if x.type == 'BSDF_PRINCIPLED'), None)
            if q and q.inputs['Emission Strength'].default_value > .05: q.inputs['Emission Strength'].default_value = .0; q.inputs['Base Color'].default_value = (.02, .026, .034, 1)
    def u(t, d): L.angin(t); kam(c, t, d, (.35, -3.4, 2.35), (-.1, 9.0, 1.35), (-.12, .75, -.15), .004)
    return u
def s20a():
    R = RumahKarso(buka=100); n = tari((-.1, 2.2, 0), 0); muka(n, 6, (-.5, -.7, .2), KN); isi((.9, 1.6, 1.8), (-.1, 2.2, 1.3), 5, BU, .5); c = Cam(48)
    def u(t, d): q = ease((t - .15) / .6); w = ease((t - 1.1) / .5); siap(n, t * .3, -.1, 2.2, .05); n.kepala(z=-40 * q + 70 * w, x=2); lirik(n, -.0014 * q + .0026 * w, 0); n.ekspresi(takut=.4, sedih=.25, kedip=kd(t)); n.rambut(t, .1); h = kepala_(n, 0); kam(c, t, d, (h.x + .30, h.y - 1.75, h.z + .04), tuple(h - UP * .08), (-.03, .10, 0))
    return u
def s20b():
    H = Hutan('malam', seed=9); isi((0, 1.0, 3.2), (0, 4.5, .4), 50, BU, 1.0); sp = light('SPOT', (.25, -2.2, 1.25), 900, KN, .03, angle=40, blend=.7, gl=False); c = Cam(27)
    def u(t, d): sp.rotation_mode = 'QUATERNION'; sp.rotation_quaternion = Vector((-.02 + .05 * sin(t * 1.3), 1, -.10 + .02 * sin(t * 1.9))).to_track_quat('-Z', 'Y'); kam(c, t, d, (0, -2.4, 1.52), (0, 5.0, 1.36), (0, .55, 0), .006)
    return u
def s20c():
    R = RumahKarso(buka=100); ts = PR.tas(.25, 3.86, 0, 0, warna='cokelat'); n = tari((.62, 3.35, 0), pi); isi((-.6, 2.7, 1.5), (.1, 3.8, .3), 9, KN, .5); c = Cam(44)
    def u(t, d): q = ease((t - .25) / 1.0); sikap(n, 'berlutut', t, di=(.70, 3.72), rz=-pi / 2); n.putar('spine_01', 16); n.putar('spine_02', 12); n.kepala(x=20); p = Vector((.36, 3.60, .72)).lerp(Vector((.19, 3.80, .475)), q); tgn(n, 'l', p, (-.92, .10, -.30), (-.25, 0, -1), siku=(.4, -.8, .1)); n.jari('l', 18 + 26 * ease((t - 1.1) / .4), 14); n.rambut(t, .05); kam(c, t, d, (-.02, 2.22, .98), (.26, 3.80, .38), (.03, .08, -.03), .003)
    return u
def s90c():
    R = RumahKarso(buka=100, tanpa=('depan',)); w = Wewe(); n = tari(); a = danu(); isi((.8, .6, 1.8), (-.4, 3.0, 1.5), 24, BR, .7); isi((-1.4, .8, 1.4), (0, 2.0, 1.1), 20, KN, .6); c = Cam(31)
    def u(t, d): peluk_danu(n, a, 0, .20, .62, rz=pi / 2 - .25); n.kepala(z=52, x=-8); n.ekspresi(takut=.8, kaget=.4); n.rambut(t, .1); a.kepala(x=4, z=-34); a.ekspresi(takut=.7); a.rambut(t, 0); w.pose(.4, -.62, 3.30, .10, .95); w.seret(.4, .80, .46); w.rambut(.4); c.at((.10, -1.75, 1.12), (-.12, 3.0, 1.34))
    return u
def _bungkus(f):
    def g(): G4[0] = .55; return f()
    return g
SHOTS = {n: _bungkus(f) for n, f in list(globals().items()) if n[:1] == 's' and n[1:3].isdigit() and callable(f) and f.__module__ == __name__}
