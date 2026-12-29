"""Jangan Berhenti Nari Part 4. Memakai jbn1-jbn3. Baru di sini: kilas balik (ratih_m, lastri_m, penabuh, Gong, Api), foto lama, papan gelap, Dinda ikut diambil."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__)); _B = os.path.dirname(_D)
import importlib.util as _iu
def _muat_(nm, f):
    if nm not in sys.modules: q = _iu.spec_from_file_location(nm, f); m = _iu.module_from_spec(q); sys.modules[nm] = m; q.loader.exec_module(m)
    return sys.modules[nm]
S1 = _muat_('jbn1_s', _B + '/jbn1/scenes.py'); from jbn1_s import *; S2 = _muat_('jbn2_s', _B + '/jbn2/scenes.py'); from jbn2_s import rombongan, menari; S3 = _muat_('jbn3_s', _B + '/jbn3/scenes.py'); from jbn3_s import airmata, sunyi, CP; from dasar_jbn import *; import dasar_jbn as DS; from jd1_dasar import gbr_mat; from prop import kabut_bahan; W = S1.W
def isi(p, tgt, k, w=BR, sz=.7): return S1.isi(p, tgt, k * (.55 if w is PG else 1), w, sz)
muat(_D); DUR = rencana('jbn4')
KH = (1, .62, .28)      # kuning hangat kilas balik
# ---------- tokoh muda dan penabuh
def ratih_m(loc=(0, 0, 0), rz=0, **k): return DS._penari('ratih_m', loc, rz, False, **k)
def lastri_m(loc=(0, 0, 0), rz=0, **k):
    asli = DS.Selendang; DS.Selendang = lambda n, w, *a: asli(n, (.34, .24, .10), .52, .16)
    try: return DS._penari('lastri_m', loc, rz, False, **k)
    finally: DS.Selendang = asli
def penabuh(i, loc=(0, 0, 0), rz=0):
    n = DS._nm(DS._orang(f'penabuh{i}', loc, rz, berkas=_D)); H = n.m; e = empty('blangkon'); m = mat(f'blangkon_{i}', (.060, .036, .022), .7, color2=(.17, .11, .055), nscale=60); h = H['top'] - H['ez']; o = ball((0, H['cy'] + .004, H['ez'] + h * .55), (H['a'] * 1.10, H['b'] * 1.10, h * .72), m, e, 4); torus(1, .10, m, e, (0, H['cy'] + .004, H['ez'] + h * .42), 'Z', 36, 10).scale = (H['a'] * 1.07, H['b'] * 1.08, .11); batik(n.o['bawahan'], (.24, .16, .08)); n.sl = None; DS._ikut_kepala(n, [e]); return n
class Gong:
    """Gong besar. gantung(S) di rangka; e = tengah gong, muka -Y. getar(t, t0) setelah dipukul."""
    R = .42
    def __init__(s, kusam=0):
        s.e = empty('gong'); K = Rakit(s.e); a = 1 - .55 * kusam; m = mat('gong_m', (.42 * a, .245 * a, .075 * a), .30 + .2 * kusam, metal=.6, color2=(.15 * a, .080 * a, .030 * a), nscale=7, bump=.12, bscale=60, coat=.25); m2 = mat('gong_t', (.60 * a, .40 * a, .14 * a), .22 + .2 * kusam, metal=.6, color2=(.40 * a, .25 * a, .08 * a), nscale=14, coat=.4)
        K.b(m, [(.40, .13), (.42, .11), (.425, .02), (.415, -.012), (.385, -.030), (.25, -.040), (.130, -.052), (.110, -.060), (.001, -.062)], (0, 0, 0), 56, 'Y') if 0 else None
        p = lambda L: [(r, -h) for r, h in L]; K.b(m, p([(.385, .13), (.420, .115), (.425, .02), (.415, -.012), (.385, -.030), (.25, -.040), (.120, -.052)]), (0, 0, 0), 56, 'Y'); K.b(m2, p([(.128, -.045), (.118, -.062), (.092, -.068), (.086, -.090), (.062, -.108), (.030, -.115), (.001, -.116)]), (0, 0, 0), 40, 'Y'); K.b(m2, p([(.335, -.030), (.328, -.042), (.316, -.042), (.309, -.032)]), (0, 0, 0), 56, 'Y'); K.b(m, p([(.001, .02), (.41, .02)]), (0, 0, 0), 40, 'Y'); s.o = K.jadi('gong'); s.e['tempel'] = 1; [o.__setitem__('tempel', 1) for o in s.o]
    def gantung(s, S, t=0, ayun=1.0): g = S.G.gong; a = .075 * ayun * sin(t * 1.5); z = 1.72 + S.G.z; s.e.location = (g[0], g[1] - (z - g[2]) * sin(a), z - (z - g[2]) * cos(a)); s.e.rotation_euler = (-a, 0, 0); [setattr(e, 'rotation_euler', (-a, 0, 0)) for e in S.G.tali]; return s
    def getar(s, t, t0): q = t - t0; k = math.exp(-q * 1.1) if q > 0 else 0; s.e.location.y += .035 * k * sin(q * 5.2); s.e.rotation_euler.x += .05 * k * sin(q * 5.2 + .5); s.e.rotation_euler.z = .012 * k * sin(q * 61)
class PemukulGong:
    """Gagang kayu, kepala terbungkus kain. Titik asal = genggaman, kepala di +Y lokal."""
    def __init__(s): s.e = empty('pemukul_g'); s.e['tempel'] = 1; ky = mat('gagang_g', (.20, .10, .045), .45, color2=(.11, .05, .025), nscale=30); tube([(0, -.09, 0), (0, .24, 0)], .0135, ky, s.e, 14); k = mat('kain_g', (.36, .29, .19), .9, color2=(.22, .16, .10), nscale=26, bump=.6, bscale=90); ball((0, .285, 0), (.066, .056, .066), k, s.e, 4); [torus(.052, .009, k, s.e, (0, .255 + .028 * i, 0), 'Y', 28, 8) for i in range(3)]; torus(.020, .007, mat('tali_g', (.35, .04, .03), .7), s.e, (0, .222, 0), 'Y', 20, 8); [c.__setitem__('tempel', 1) for c in s.e.children]
    def di(s, p, arah_): d = Vector(arah_).normalized(); s.e.location = p; s.e.rotation_mode = 'QUATERNION'; s.e.rotation_quaternion = d.to_track_quat('Y', 'Z')
def pegang_pemukul(n, k, pk, p, arah_, siku=None):
    """Tangan k menggenggam gagang di titik p; kepala pemukul ke arah_."""
    d = Vector(arah_).normalized(); f = arah(n, (0, -1, 0)); g = 1 if k == 'l' else -1; F = f - d * f.dot(d); F = F.normalized() if F.length > .2 else -UP; F = F * .8 + arah(n, (-g, 0, 0)) * .4; F = (F - d * F.dot(d)).normalized(); Nn = d.cross(F) * g; tgn(n, k, Vector(p) - F * .075 - Nn * .022, F, Nn, siku=siku or arah(n, (g * .7, .4, -.8))); n.jari(k, 62, 36); pk.di(p, d)
class Api:
    """Api kecil: lidah-lidah api di titik L. nyala(t, k 0..1)."""
    def __init__(s, L, tinggi=.13, kuat=26):
        g = random.Random(4); m1 = mat('api_l', (.02, .004, 0), 1, emit=(1, .13, .008), power=.62, fog=False); m2 = mat('api_d', (.02, .01, 0), 1, emit=(1, .34, .025), power=.95, fog=False); s.L = []; s.kw = kuat
        for i, p in enumerate(L):
            for m, r in ((m1, 1), (m2, .55)): e_ = empty('lidah'); K = Rakit(e_); K.b(m, [(.001, -1), (.62, -.80), (1, -.42), (.92, -.05), (.60, .32), (.27, .68), (.001, 1.15)], (0, 0, 0), 16); o = K.jadi('lidah')[0]; o['tempel'] = 1; o.visible_shadow = False; s.L.append((e_, Vector(p), tinggi * g.uniform(.6, 1.35) * r, g.uniform(0, 6), i / len(L), r))
        s.l = light('POINT', tuple(sum((Vector(p) for p in L), Vector()) / len(L) + Vector((0, -.25, .1))), 0, (1, .48, .14), .08, gl=False)
    def nyala(s, t, k):
        for o, p, h, f, a, r in s.L: q = max(0, min(1, (k - a * .8) / .2)); o_ = o.children[0]; w = h * q * (1 + .28 * sin(t * 11 + f) + .16 * sin(t * 19 + f * 2)); o_.hide_render = bool(q < .03); o.scale = (.26 * w + .002, .20 * w + .002, max(.003, w)); o.location = p + Vector((.012 * sin(t * 8 + f), -.02 * r - .012 * (r < 1), w * .8)); o.rotation_euler = (0, .20 * sin(t * 9 + f), 0)
        s.l.data.energy = s.kw * k * (1 + .18 * sin(t * 13) + .10 * sin(t * 23))
class Asap:
    def __init__(s, n=22, d=(-3.4, 3.4, 3.2, 7.2, .15, 1.9), k=.10, r=(.8, 1.7)):
        k *= .42; n = int(n * 1.4)
        g = random.Random(6); M = kabut_bahan(k).copy(); q = next(x for x in M.node_tree.nodes if x.type == 'EMISSION'); q.inputs[0].default_value = (.42, .37, .31, 1); q.inputs[1].default_value = .26; x0, x1, y0, y1, z0, z1 = d; s.p = [(ball((0, 0, -90), 1, M, None, 3), g.uniform(x0, x1), g.uniform(y0, y1), g.uniform(z0, z1), g.uniform(*r), g.uniform(0, 6)) for _ in range(n)]
        for o, *_ in s.p: o['tempel'] = 1; o.visible_shadow = False
    def update(s, t):
        for o, x, y, z, r, f in s.p: o.location = (x + .30 * sin(t * .4 + f) + .10 * t, y + .15 * sin(t * .3 + f), z + .10 * t); o.scale = (r * 1.5, r * 1.1, r * .75)
def Kilas(lampu=1.35, tanpa=('depan',), gong=True, tiang=(0, 1, 2, 3)):
    """Sanggar tiga puluh tahun lalu: lampu hangat, kain hias merah-kuning di balok, gong di rangkanya."""
    S = Sanggar(lampu=lampu, isian=1.25, tanpa=tanpa, tiang=tiang); S.gg = Gong() if gong else None; gong and S.gg.gantung(S, 0, 0); light('AREA', (-1.2, 1.2, 3.0), 120, KH, 2.2, target=(0, 5.2, .8), gl=False); light('AREA', (1.6, 4.4, 3.1), 60, KH, 1.4, target=(.6, 7.2, .6), gl=False); S.kn = []
    for x0, x1, w in ((-1.85, 0, (.20, .018, .014)), (0, 1.85, (.26, .16, .025))): k = Kain(w, f'hias{x0}', 40, 11, .02); k.set([(x0 + (x1 - x0) * i / 6, 5.24, 3.05 - .42 * sin(pi * i / 6)) for i in range(7)], (0, .15, 1), .34, 0, rapat=([0, 1], [1, 1])); S.kn.append(k)
    for x, w in ((-1.95, (.20, .018, .014)), (1.95, (.20, .018, .014))): k = Kain(w, f'juntai{x}', 30, 13, .03); k.set([(x, 5.235, 3.05), (x, 5.225, 2.4), (x + .01, 5.225, 1.7), (x, 5.22, 1.05)], (1, 0, 0), .40, 1, rapat=([0, .1, 1], [.5, .8, 1.1])); S.kn.append(k)
    return S
PNB = ((1, -1.60, 7.26, 1), (2, -.18, 7.52, 2), (3, 1.24, 7.26, 4))
def penabuh_semua(S): return [(penabuh(i), x, y, j) for i, x, y, j in PNB]
def menabuh(S, L, t, periode=.62):
    """Pemukul dipegang dari belakang alat; tangan penabuh ikut gagangnya."""
    S.G.main(t, periode, goyang=0)
    for e, b, off in S.G.P: e.rotation_euler = (e.rotation_euler.x, 0, pi)
    upd()
    for n, x, y, j in L:
        sikap(n, 'duduk lantai', t * .4, di=(x, y, .18), rz=0); n.putar('spine_02', 6); upd(); e = S.G.P[j][0]; h = e.matrix_world @ Vector((0, -.24, .030)); d = (e.matrix_world.to_3x3() @ Vector((0, 1, -.12))).normalized(); tgn(n, 'r', h - d * .07 + UP * .025, d, -UP, siku=(-.7, .5, -.4)); n.jari('r', 58, 34); b = titik(n, 'upperarm_l', False); tgn(n, 'l', b + Vector((.10, -.26, -.36)), (-.2, -.9, -.2), (0, .1, -1), siku=(.8, .4, -.3)); n.kepala(x=16, z=6 * sin(t + x)); n.ekspresi(kedip=kd(t, j)); n.rambut(t, 0)
# ---------- papan gelap (tempat gong dikubur)
PX, PY = 2.72, 5.62; LB = 8.2 / 59
def strip(x): i = round((x + 4.1) / LB - .5); return -4.1 + (i + .5) * LB
def papan(x, y, pj, gelap=1, nm='papan_g'): K = Rakit(empty(nm)); K.k(bahan('kayu', (.030, .017, .010) if gelap else (.150, .082, .042), rough=.42), 0, 0, 0, LB - .003, pj, .022, bv=.002); [K.o(bahan('besi', (.16, .10, .06)), (q * .035, a * (pj / 2 - .05), .0115), (.006, .006, .003), 10) for q in (-1, 1) for a in (-1, 1)] if gelap else 0; o = K.jadi(nm); e = o[0].parent; e['tempel'] = 1; [c.__setitem__('tempel', 1) for c in o]; e.location = (x, y, -.0075); return e
def papan_gelap(S): S.pg = papan(strip(PX), PY, .98); return S.pg
def kosongkan(n): n.pegang_ = {}
# ---------- s01-s03 siang: Bagas masih menari
def _siang(**k): return Sanggar(hari='pagi', lampu=.12, isian=.85, **k)
def _capek(b, t, x, y, rz, lemas=.75, **kw): nari(b, t, x, y, rz, tempo=.95, kaku=1, putar=.35, lemas=lemas, **kw); b.ekspresi(kedip=.42 + .10 * sin(t * 1.1), sedih=.35); b.kepala(x=13 + 5 * sin(t * 1.2), z=5 * sin(t * .8), y=7 * sin(t * 1.3))
def s01a():
    S = _siang(); S.G.diam(); b = bagas(); light('AREA', (2.6, 6.9, 2.6), 90, PG, .7, target=(-.4, 2.6, 0), gl=False); isi((-1.6, 1.2, 2.4), (0, 3.9, 1.0), 14, PG, 1.0); c = Cam(26)
    def u(t, d): S.G.goyang(t, .3); _capek(b, t + .3, 0, 3.95, .15); selesai(b, t); kam(c, t, d, (.60, -.70, 2.05), (0, 4.2, .92), (-.10, .35, -.04))
    return u
def s01b():
    S = _siang(tanpa=('depan', 'plafon')); S.G.diam(); b = bagas(); light('AREA', (3.0, 6.2, 1.9), 85, PG, .5, target=(-.4, 3.0, 0), gl=False); isi((-1.0, 1.6, 2.4), (0, 3.7, .8), 9, PG, .8); c = Cam(38)
    def u(t, d): _capek(b, t + 2.1, .10, 3.9, -.2); selesai(b, t); kam(c, t, d, (-.85, 1.25, 2.55), (-.05, 3.75, .70), (.12, .10, -.05), .005)
    return u
def _muka_b(sudut, dx, t0, lens=56, dz=.02):
    S = _siang(); b = bagas(); S1.keringat(b); cekung(b, (.20, .11, .085), .42, 1.0); isi((.9, 2.4, 1.8), (0, 3.8, 1.4), 7, PG, .4); isi((-1.0, 2.6, 1.6), (0, 3.8, 1.3), 3.6, KG, .4); c = Cam(lens)
    def u(t, d): _capek(b, t + t0, 0, 3.85, sudut); selesai(b, t); h = kepala_(b, 0); x, z = shake(t, .004); c.at((dx * .55 + x, h.y * .3 + 3.72 * .7 - 1.36, h.z + dz + z), (h.x * .8, h.y, h.z - .06))
    return u
def s02a(): return _muka_b(-.15, -.9, .7)
def s02b():
    S = _siang(); b = bagas(); isi((-.6, 2.2, 1.5), (0, 3.7, 1.0), 8, PG, .5); isi((.9, 2.6, 1.5), (0, 3.8, 1.0), 4, KG, .4); c = Cam(47)
    def u(t, d): _capek(b, t + 3.0, 0, 3.85, .1, lemas=.35); q = b.muka if hasattr(b, 'muka') else 0; b.kepala(x=20, z=-10); b.ekspresi(takut=.45, sedih=.4, kedip=.25); selesai(b, t); kam(c, t, d, (.62, 1.95, 1.34), (0, 3.8, 1.18), (-.06, .08, -.02))
    return u
def _pegangi(b, a, e, t, y=3.9):
    """Ayu dan Dinda merangkul Bagas dari dua sisi; badannya tetap menari di antara mereka."""
    _capek(b, t, 0, y, 0, lemas=.55, geser=.05, tangan=''); [(tgn(b, k_, titik(b, 'upperarm_' + k_, False) + Vector((-g_ * (.13 + .03 * sin(t * 1.8 + g_)), -.36, -.24 + .06 * sin(t * 1.6 + 2 * g_))), (-g_ * .3, -.5, .8), (-g_ * .3, -.8, -.3), siku=(g_ * .15, -.3, -1)), DS.lentik(b, k_, .5 + .5 * sin(t * 1.4 + g_))) for k_, g_ in (('l', 1), ('r', -1))]; bx = b.r.location.x; upd(); p = titik(b, 'spine_02', False); s_ = titik(b, 'spine_03', False)
    for n, g, k, m_ in ((a, 1, 'r', 'l'), (e, -1, 'l', 'r')): siap(n, t * .4 + g, bx * .8 + g * .53, y + .09, -g * (pi / 2 - .35)); n.putar('spine_02', 6); n.kepala(z=0, x=2, y=0); upd(); q = Vector((g * .04, -.165, -.06 - .05 * g)); kk = 'l' if g > 0 else 'r'; tgn(n, k, p + Vector((g * .20, -.10, -.05)), (-g * .7, -.7, .1), (-g * .7, .7, 0), siku=(g * .6, -.3, -.8)); tgn(n, kk, s_ + Vector((g * .05, .170, .02 - .07 * g)), (-g, .05, .05), (0, -1, 0), siku=(g * .4, .8, -.5)); n.sl and n.sl.ikut(t, {})
def s03a():
    S = _siang(); S.G.diam(); b, a, e = bagas(), ayu(), dinda(); isi((-1.2, 1.4, 2.2), (0, 3.9, 1.0), 20, PG, .9); isi((1.6, 1.9, 2.0), (0, 3.9, 1.0), 9, KG, .7); c = Cam(35)
    def u(t, d): _pegangi(b, a, e, t + .4); a.ekspresi(sedih=.5, takut=.25, kedip=kd(t)); e.ekspresi(sedih=.6, takut=.3, kedip=kd(t, 1)); [n.rambut(t, .1) for n in (a, e)]; selesai(b, t); kam(c, t, d, (.40, 1.0, 1.48), (0, 3.9, 1.06), (-.06, .14, -.02))
    return u
def s03b():
    S = _siang(); S.G.diam(); b, a, e = bagas(), ayu(), dinda(); S1.keringat(b); cekung(b, (.20, .11, .085), .42, 1.0); isi((-.7, 2.5, 1.8), (0, 3.8, 1.4), 7, PG, .4); isi((.7, 2.6, 1.6), (0, 3.8, 1.3), 3.6, KG, .4); c = Cam(47)
    def u(t, d): _pegangi(b, a, e, t + 2.2); upd(); b.kepala(z=26, x=10, y=8 + 3 * sin(t)); ucap_tokoh(b, 'BAGAS', 's03b', t, sedih=.45); k = dict(b.muka); k['kedip'] = max(k.get('kedip', 0), .38); b.ekspresi(**k); a.kepala(z=-4, x=-4); a.ekspresi(sedih=.6, kedip=kd(t)); e.ekspresi(sedih=.6, kedip=kd(t, 1)); [n.rambut(t, .1) for n in (a, e)]; selesai(b, t); h = kepala_(b, 0); x, z = shake(t, .004); c.at((-.10 + x, 2.28 - .10 * ease(t / d), 1.52 + z), (.09, 3.85, 1.44))
    return u
# ---------- s04, s05, s07, s11, s12 kamar Mbah Lastri, siang
LX, LY = .40, 2.52; AP = (-.42, 2.34)
def _kamar(tanpa=('depan', 'kiri')): return KamarT(lastri_=True, hari='siang', tanpa=tanpa)
def duduk_m(m, t, K, x=6): duduk_tepi_(m, t, K); m.putar('spine_02', x); m.putar('spine_03', x * .6); upd()
def duduk_tepi_(m, t, K): PO.duduk_tepi(m, 'sitting-idle', t * .4, LX, LY, .44 + .035, -pi / 2, tepi=.17, sela=.10); upd()
FT = _D + '/foto.jpg'
class Foto:
    def __init__(s): s.e = empty('foto'); s.e['tempel'] = 1; w, h = .125, .156; k = mat('foto_kertas', (.44, .39, .30), .7); K_ = Rakit(s.e); K_.k(k, 0, 0, 0, w + .014, h + .014, .0012, bv=.0004); K_.jadi('foto_k'); o = mesh('foto_g', [(-w / 2, -h / 2, .0010), (w / 2, -h / 2, .0010), (w / 2, h / 2, .0010), (-w / 2, h / 2, .0010)], [(0, 1, 2, 3)], gbr_mat('foto_m', FT, .85, .55) if os.path.exists(FT) else k, s.e); uv = o.data.uv_layers.new(name='UVMap'); [uv.data[i].__setattr__('uv', q) for i, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]; [c.__setitem__('tempel', 1) for c in s.e.children]
    def di(s, p, atas, muka_): y = Vector(atas).normalized(); z = Vector(muka_); z = (z - y * z.dot(y)).normalized(); x = y.cross(z); M = Matrix((x, y, z)).transposed().to_4x4(); M.translation = p; s.e.matrix_world = M; upd()
def lihat_foto(m, ft, p, usap=None, t=0):
    """Foto dipegang dua tangan di atas pangkuan; usap 0..1 = telunjuk kanan mengusap permukaannya."""
    at = Vector((-.62, 0, .52)).normalized(); mk = Vector((.52, 0, .85)).normalized(); ft.di(p, at, mk); X = ft.e.matrix_world.to_3x3()
    kn, ats, dp = X @ Vector((1, 0, 0)), at, mk
    tgn(m, 'l', p - kn * (-.075) * (1 if kn.y < 0 else -1) - ats * .10 - dp * .020, (ats * .8 + kn * -.35 * (1 if kn.y < 0 else -1)), dp, siku=(.3, -.7, -.7)); m.jari('l', 14, 8); m.jempol('l', 44, 10)
    if usap is None: tgn(m, 'r', p - kn * .075 * (1 if kn.y < 0 else -1) - ats * .10 - dp * .020, (ats * .8 + kn * .35 * (1 if kn.y < 0 else -1)), dp, siku=(.3, .7, -.7)); m.jari('r', 14, 8); m.jempol('r', 44, 10)
    else: tgn(m, 'r', p + kn * (.052) - ats * (.105 + .03 * usap) + dp * .050, (ats * .85 - kn * .42 - dp * .28), -dp, siku=(.3, .7, -.4), gaya='tunjuk')
PF = Vector((LX - .43, LY + .02, .80))
def s04a():
    K = _kamar(('depan', 'kanan')); m, a = lastri(), ayu(); isi((-1.2, 1.3, 2.1), (-.3, 2.3, .9), 12, PG, .6); isi((1.4, 1.6, 2.1), (.2, 2.5, 1.0), 6, KG, .5); c = Cam(33)
    def u(t, d): duduk_m(m, t, K); m.kepala(x=12); m.rambut(t, 0); q = ease((t - .15) / 1.25); jx = lambda w: (-.55 + (AP[0] + .55) * w, 1.15 + (AP[1] - 1.15) * w); sikap(a, 'jalan', t, dari=(-.55, .75), ke=(-.46, 1.95), detik=1.5) if t < 1.5 else sikap(a, 'berdiri', t, di=(-.46, 1.95), rz=pi - .05); w = ease((t - 1.35) / .8); a.kepala(z=-34 * ease((t - .3) / .7), x=6 + 6 * w); a.ekspresi(sedih=.3, kedip=kd(t)); juntai(a, t, .1); kam(c, t, d, (1.62, 3.38, 1.62), (-.30, 1.95, .98), (-.05, -.08, 0), .005)
    return u
def _lutut_a(a, t): sikap(a, 'berlutut', t * .5, di=AP, rz=yaw((*AP, 0), (LX, LY, 0)))
def s04b():
    K = _kamar(('depan', 'kanan')); m, a = lastri(), ayu(); isi((-1.2, 1.3, 2.1), (-.3, 2.3, .9), 10, PG, .6); isi((1.3, 1.5, 1.9), (.1, 2.4, 1.0), 6, KG, .5); c = Cam(42)
    def u(t, d): duduk_m(m, t, K); m.kepala(x=16 - 8 * ease((t - .8) / .5), z=0); m.rambut(t, 0); _lutut_a(a, t); tatap(a, tuple(kepala_(m, .03)), .9); a.ekspresi(sedih=.35, takut=.15, kedip=kd(t)); juntai(a, t, .05); kam(c, t, d, (1.10, 3.02, 1.42), (-.30, 2.36, .86), (-.04, -.06, 0))
    return u
def _set_l(lens, k=1.0): K = _kamar(('depan', 'kiri')); m = lastri(); isi((-.9, 1.7, 1.8), (.1, 2.5, 1.0), 9 * k, PG, .5); isi((-.6, 3.2, 1.6), (.2, 2.5, 1.0), 5 * k, KG, .4); return K, m, Cam(lens)
def s05a():
    K, m, c = _set_l(36); a = ayu(); ft = Foto(); P0 = Vector((.62, 3.08, .60)); tk = .15
    def u(t, d):
        duduk_m(m, t, K); q = ease((t - tk) / 1.0); w = ease((t - tk - .1) / .9); l = P0.lerp(PF, q); l.x -= .22 * sin(pi * q); l.z += .12 * sin(pi * q); ats = (Vector((-.2, .9, .1)) * (1 - w) + Vector((-.62, 0, .52)) * w).normalized(); mk = Vector((.05, 0, 1)) * (1 - w) + Vector((.52, 0, .85)) * w; ft.di(l, ats, mk); m.putar('spine_02', 6, 14 * (1 - q), 24 * (1 - q)); upd(); X = ft.e.matrix_world.to_3x3(); F = (Vector((.15, .95, -.25)) * (1 - w) + (ats * .8 + Vector((0, -.35, 0))) * w).normalized(); tgn(m, 'r', l - F * .10 + Vector((0, .055 * w, .012 * (1 - w) - .02 * w)), F, (Vector((0, -.2, -1)) * (1 - w) + mk * w), siku=(.2, .7, -.6)); m.jari('r', 22, 20); b = titik(m, 'upperarm_l', False); tgn(m, 'l', (b + Vector((-.20, -.05, -.40))).lerp(PF + Vector((.045, -.075, -.085)), w), (-.75, .15, .3 * w), (.1, 0, 1), siku=(.3, -.7, -.7)); m.jari('l', 14, 10); tatap(m, tuple(l.lerp(Vector((AP[0], AP[1], 1.0)), .25 * w)), .55); ucap_tokoh(m, 'MBAH LASTRI', 's05a', t, sedih=.35); m.rambut(t, 0); _lutut_a(a, t); tatap(a, tuple(l), .7); juntai(a, t, .05); kam(c, t, d, (-1.10, 1.30, 1.34), (.18, 2.58, .92), (.05, .06, 0))
    return u
def _dekat_foto(usap, lens=60):
    K = _kamar(('depan', 'kiri')); m = lastri(); ft = Foto(); isi((-.4, 2.0, 1.7), tuple(PF), 3.6, PG, .5); isi((-.7, 3.0, 1.5), tuple(PF), 1.6, KG, .4); c = Cam(lens)
    def u(t, d): duduk_m(m, t * .5, K); lihat_foto(m, ft, PF, usap(t) if usap else None, t); m.kepala(x=22); m.rambut(t, 0); x, z = shake(t, .002); e = ease(t / d); c.at((PF.x + .20 - .02 * e + x, PF.y - .02, PF.z + .44 - .05 * e + z), (PF.x - .01, PF.y, PF.z)) if 0 else c.at((PF.x + .26 - .02 * e + x, PF.y - .03, PF.z + .40 - .03 * e + z), (PF.x - .012, PF.y, PF.z - .006))
    return u
def s05b(): return _dekat_foto(None)
def _bicara_dekat(sh, tj, lens=50, foto=True, basah=False, dx=0, t0=0, **ek):
    K, m, c = _set_l(lens, .8); ft = Foto() if foto else None; basah and airmata(m)
    def u(t, d): duduk_m(m, t + t0, K); foto and lihat_foto(m, ft, PF, None, t); tatap(m, tj(t) if callable(tj) else tj, .75); ucap_tokoh(m, 'MBAH LASTRI', sh, t, **ek); m.rambut(t, 0); h = kepala_(m, 0); x, z = shake(t, .003); e = ease(t / d); c.at((h.x - 1.36 + .10 * e + x, h.y - .62 + dx, h.z + .00 + z), (h.x, h.y - .02, h.z - .13))
    return u
AM = (AP[0], AP[1], 1.02)
def s05c(): return _bicara_dekat('s05c', lambda t: tuple(Vector(AM).lerp(PF, 1 - ease((t - .3) / .6))), sedih=.45)
def s07a():
    K = _kamar(('depan', 'kiri')); m, a = lastri(), ayu(); ft = Foto(); isi((-.9, 1.7, 1.9), (.1, 2.5, 1.0), 9, PG, .5); isi((-.6, 3.2, 1.6), (.2, 2.5, 1.0), 5, KG, .4); c = Cam(43)
    def u(t, d): duduk_m(m, t, K, 9); lihat_foto(m, ft, PF, None, t); m.kepala(x=17 + 3 * sin(t), z=-4); ucap_tokoh(m, 'MBAH LASTRI', 's07a', t, sedih=.55); m.rambut(t, 0); _lutut_a(a, t); tatap(a, tuple(kepala_(m, 0)), .85); juntai(a, t, .05); kam(c, t, d, (-1.42, 2.88, 1.30), (.22, 2.46, 1.00), (.05, -.03, 0))
    return u
def s07c(): return _bicara_dekat('s07c', lambda t: (PF.x - .1, PF.y - .1, PF.z), 54, sedih=.65, takut=.15)
def s11a():
    K = _kamar(('depan', 'kanan')); m, a = lastri(), ayu(); isi((.3, 1.5, 1.8), (-.4, 2.3, 1.0), 9, PG, .5); isi((.2, 3.2, 1.7), (-.4, 2.3, 1.0), 5, KG, .4); c = Cam(47)
    def u(t, d): duduk_m(m, t, K); m.kepala(x=16); m.rambut(t, 0); _lutut_a(a, t); q = ease((t - .1) / .4); a.putar('spine_02', 8 * q); tatap(a, tuple(kepala_(m, .02)), .9); ucap(a, 's11a', t, sedih=.3, takut=.2, kaget=.12); juntai(a, t, .05); kam(c, t, d, (.92, 3.05, 1.34), (-.34, 2.34, .98), (-.05, -.04, 0), .005)
    return u
def s11b(): return _dekat_foto(lambda t: .5 + .5 * sin(t * 2.0 - .8), 64)
def s11c():
    K, m, c = _set_l(52, .75); ft = Foto()
    def u(t, d): duduk_m(m, t * .5, K, 9); lihat_foto(m, ft, PF, None, t); m.kepala(x=18 + 3 * ease(t / d), z=-3); m.ekspresi(sedih=.6, kedip=.35 + .65 * (.9 < t < 1.05)); m.rambut(t, 0); h = kepala_(m, 0); x, z = shake(t, .002); c.at((h.x - 1.30 + x, h.y - .55, h.z - .10 + z), (h.x, h.y - .02, h.z - .13))
    return u
def s12a(): return _bicara_dekat('s12a', AM, 46, True, True, sedih=.45, takut=.15)
def s12b():
    K = _kamar(('depan', 'kanan')); m, a = lastri(), ayu(); isi((.3, 1.5, 1.8), (-.4, 2.3, 1.0), 7, PG, .4); isi((.2, 3.2, 1.7), (-.4, 2.3, 1.0), 5, KG, .4); c = Cam(56)
    def u(t, d): duduk_m(m, t, K); m.rambut(t, 0); _lutut_a(a, t); q = ease((t - .35) / .5); tatap(a, tuple(kepala_(m, .02)), .9); a.putar('spine_03', -5 * q); a.ekspresi(sedih=.3 * (1 - q), kaget=.55 * q, takut=.45 * q, kedip=0 if q > 0 else kd(t)); juntai(a, t, .05); h = kepala_(a, 0); x, z = shake(t, .003); e = ease(t / d); c.at((h.x + 1.34 - .10 * e + x, h.y + .58, h.z + .04 + z), (h.x, h.y, h.z - .06))
    return u
def s12c(): return _bicara_dekat('s12c', AM, 60, True, True, .05, 3, sedih=.6, takut=.35)
# ---------- s06-s10 kilas balik
def s06a():
    S = Kilas(1.5); r = ratih_m(); L = penabuh_semua(S); ls = lastri_m(); isi((-1.0, .9, 2.5), (0, 4.3, 1.1), 40, KH, 1.3); c = Cam(27); pk = PemukulGong()
    def u(t, d): menabuh(S, L, t); S.gg.gantung(S, t, .15); siap(ls, t * .5, 3.12, 6.60, pi + .75); ls.r.location.z += .18; upd(); pegang_pemukul(ls, 'r', pk, titik(ls, 'upperarm_r', False) + Vector((-.12, .20, -.20)), (-.45, .35, .7)); ls.kepala(z=-10); ls.sl.ikut(t, {}); ls.rambut(t, 0); nari(r, t + .5, -.05, 3.95, 0, putar=.8); r.ekspresi(senyum=.45, kedip=kd(t)); selesai(r, t); kam(c, t, d, (-.75, .62, 1.62), (.62, 4.9, 1.02), (.10, .35, -.03))
    return u
TL = (-1.95, 5.22)
def s06b():
    S = Kilas(.9, gong=False); g = random.Random(2); AP_ = Api([(TL[0] + g.uniform(-.17, .17), TL[1] - .045 - g.uniform(0, .03), 1.02 + .028 * i) for i in range(16)], .085, 6); lp = P.lampu(TL[0] + .42, TL[1] - .22, 1.55, gaya='lentera', kuat=.45); isi((-.7, 3.4, 1.8), (-1.8, 5.2, .9), 9, KH, .6); c = Cam(43); z0 = 1.62; e = lp.e; p0 = Vector((TL[0] + .40, TL[1] - .24)); tk = .30; paku = tube([(TL[0] + .40, TL[1] - .24, 2.75), (TL[0] + .40, TL[1] - .24, 1.98)], .004, mat('kawat', (.1, .09, .08), .5), None, 6)
    def u(t, d): q = max(0, min(1, (t - tk) / .50)); f = q * q; e.location = (p0.x - .16 * q, p0.y - .02 * q, z0 + (.045 - z0) * f + (.04 * abs(sin((t - tk - .5) * 9)) * math.exp(-(t - tk - .5) * 5) if q >= 1 else 0)); e.rotation_euler = (0, -1.45 * q ** 1.5, .3 * q); lp.api(t) if hasattr(lp, 'api') else None; AP_.nyala(t, ease((t - tk - .55) / 1.5)); kam(c, t, d, (-.42, 3.10, 1.12), (-1.74, 5.2, .82), (-.05, .12, .02), .006)
    return u
def s07b():
    S = Kilas(1.0); ls = lastri_m(); pk = PemukulGong(); A = Asap(10, (-1.0, 3.4, 5.0, 7.0, .4, 2.0), .07); isi((.6, 3.8, 2.2), (2.0, 6.6, 1.2), 22, KH, .8); light('POINT', (-2.0, 4.6, 1.0), 40, (1, .42, .12), .3, gl=False); c = Cam(36); tk = .45
    def u(t, d):
        A.update(t); S.G.goyang(t, 0); S.gg.gantung(S, t, .12); q = ease((t - tk - .15) / .55); s_ = max(0, t - tk - .35); jr = 2.3 * max(0, s_ - .12) ** 1.15; rz = pi - .5 + (.95 + .5) * q * -1 if 0 else (pi - .5) * (1 - q) + (.75 * -1) * q; x, y = 1.92 - .68 * min(jr, 3), 6.66 - .74 * min(jr, 3); z = .18 if y > 6.38 else .18 * max(0, 1 - (6.38 - y) / .25)
        if s_ <= .12: siap(ls, t * .5, x, y, rz)
        else: ls.langkah(jr, lari=1); ls.r.location.x, ls.r.location.y = x, y; ls.r.rotation_euler.z = rz; upd()
        ls.r.location.z += z if s_ > .12 else .18; upd(); ls.kepala(z=40 * ease(t / .3) * (1 - q), x=-2); ls.ekspresi(takut=.8, kaget=.7, kedip=0); f = max(0, t - tk)
        if t < tk: pegang_pemukul(ls, 'r', pk, titik(ls, 'upperarm_r', False) + Vector((.02, .22, -.10)), (.35, .5, .7)); ls._p0 = 1
        else:
            k = min(1, f / .42); P0 = Vector((1.92, 6.52, 1.30)); T1 = Vector((1.70, 6.12, .062)); l = P0.lerp(T1, k); l.z = P0.z + (T1.z - P0.z) * k * k + (.10 * abs(sin((f - .42) * 9)) * math.exp(-(f - .42) * 6) if f > .42 else 0); pk.di(l, Vector((.35, .5, .7 * (1 - k))) + Vector((-.9, -.5, .02)) * k)
        ls.sl.ikut(t, {}); ls.rambut(t, .3); kam(c, t, d, (.75, 2.95, 1.36), (1.55, 6.3, 1.02), (-.06, .10, 0), .008)
    return u
def _gong_sepi(cam, tj, lens, penari=False):
    S = Kilas(1.0); A = Asap(9, (-1.0, 3.4, 4.8, 6.6, .3, 2.0), .06); r = ratih_m() if penari else None; isi((1.6, 4.4, 1.3), (2.4, 7.0, 1.4), 12, KH, .6); isi((-.6, 3.6, 2.0), (1.2, 6.4, 1.2), 10, KH, .6); c = Cam(lens)
    def u(t, d):
        A.update(t); S.gg.gantung(S, t + .4, 1.0)
        if r: nari(r, t + .4, .35, 4.35, -.3); r.ekspresi(senyum=.25, takut=.3, kedip=kd(t)); selesai(r, t)
        kam(c, t, d, cam, tj, (.05, .14, .02), .004)
    return u
def s08a(): return _gong_sepi((2.30, 5.10, .46), (2.45, 7.05, 1.22), 34)
def s08b(): return _gong_sepi((-.95, 2.05, 1.15), (1.35, 6.0, 1.10), 33, True)
def s09a():
    S = Kilas(.95); A = Asap(26, (-3.4, 3.4, 3.4, 7.0, .1, 1.8), .11); r = ratih_m(); isi((-1.0, .9, 2.5), (0, 4.3, 1.1), 34, KH, 1.3); c = Cam(26); [S.G.jatuh(9, 0)]
    def u(t, d): A.update(t); S.G.goyang(t, 0); S.gg.gantung(S, t, .3); nari(r, t + .8, 0, 4.1, 0); r.ekspresi(senyum=.2, takut=.4, kedip=kd(t)); selesai(r, t); kam(c, t, d, (.50, -.75, 1.80), (.10, 4.4, 1.02), (-.08, .40, -.03))
    return u
def s09b():
    S = Kilas(.9); A = Asap(16, (-2.6, 2.6, 4.6, 7.0, .05, 1.2), .10); r = ratih_m(); isi((-.8, 2.4, 1.0), (0, 4.0, .3), 8, KH, .5); isi((.9, 2.6, .9), (0, 4.0, .2), 4, BH, .4); S.G.jatuh(9, 0); c = Cam(40)
    def u(t, d): A.update(t); S.gg.gantung(S, t, .3); nari(r, t + 1.2, 0, 4.0, 0, geser=.09); selesai(r, t); kam(c, t, d, (-.45, 2.20, .34), (.04, 4.0, .40), (.04, .05, 0), .003)
    return u
def _pucat(n):
    """Ratih muda perlahan jadi arwah: k 0..1."""
    V = []
    def nilai(q, a): v = q.nt.nodes.new('ShaderNodeValue'); v.outputs[0].default_value = 0; V.append((v, a)); return v.outputs[0]
    _s = DS._sela; _s(n.o['kulit'], (.36, .345, .31), lambda q, v: nilai(q, .66)); z0 = n.m['mz'] - .10; o = n.o['kulit']
    vv = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', vv); vv = vv.reshape(-1, 3); H = n.m; my = vv[(abs(vv[:, 0]) < .02) & (abs(vv[:, 2] - H['mz']) < .012)][:, 1].min()
    def bibir(q, v): X = q.xyz(v); a = q.m('ADD', q.m('POWER', q.m('DIVIDE', X[0], .027), 2), q.m('POWER', q.m('DIVIDE', q.m('SUBTRACT', X[2], H['mz']), .0092), 2)); return q.m('MULTIPLY', q.m('MULTIPLY', q.m('LESS_THAN', a, 1), q.m('LESS_THAN', X[1], float(my) + .022)), nilai(q, .85))
    def rt(q, v):
        N, L = q.nt.nodes, q.nt.links; nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 14; L.new(v, nz.inputs['Vector']); mx = N.new('ShaderNodeMix'); mx.data_type = 'VECTOR'; mx.inputs[0].default_value = .045; L.new(v, mx.inputs[4]); L.new(nz.outputs[1], mx.inputs[5]); vr = N.new('ShaderNodeTexVoronoi'); vr.feature = 'DISTANCE_TO_EDGE'; vr.inputs['Scale'].default_value = 40; L.new(mx.outputs[1], vr.inputs['Vector']); w = N.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value = 26; L.new(v, w.inputs['Vector']); return q.m('MULTIPLY', q.m('MULTIPLY', q.m('LESS_THAN', vr.outputs[0], .028), q.m('GREATER_THAN', w.outputs[0], .40)), q.m('MULTIPLY', q.m('GREATER_THAN', q.xyz(v)[2], z0), nilai(q, -.6)))
    _s(o, (.16, .012, .014), bibir); _s(o, (.055, .045, .038), rt); _s(n.o['baju'], (.008, .024, .018), lambda q, v: nilai(q, .8))
    def set_(k): [setattr(v.outputs[0], 'default_value', float(a * k if a > 0 else -a * max(0, (k - .55) / .45))) for v, a in V]
    return set_
def _s10(t0, k0, k1, lens, maju):
    S = Kilas(.8); A = Asap(6, (-2.6, 2.6, 5.6, 7.0, .2, 1.2), .05); r = ratih_m(); st = _pucat(r); r1 = isi((.7, 2.7, 1.8), (0, 4.0, 1.4), 7, KH, .4); r2 = isi((-.9, 2.8, 1.7), (0, 4.0, 1.4), 7, BH, .4); e1, e2 = r1.data.energy, r2.data.energy; c = Cam(lens)
    def u(t, d): A.update(t); k = k0 + (k1 - k0) * ease(t / (d * .85)); st(k); r1.data.energy = e1 * (1 - .75 * k); r2.data.energy = e2 * (.15 + .85 * k); nari(r, t + t0, 0, 4.0, 0, putar=.15, kuat=.7); r.kepala(z=0, x=2, y=7 * sin((t + t0) * 1.2)); r.ekspresi(senyum=.18 + .77 * k, takut=.35 * (1 - k), kaget=.34 * k, kedip=kd(t) if k < .3 else 0); selesai(r, t); h = kepala_(r, 0); x, z = shake(t, .003); c.at((-.32 + x, h.y * .3 + 2.80 - 1.38 - maju * ease(t / d) * -1, h.z + .02 + z), (h.x * .8, h.y, h.z - .05))
    return u
def s10a(): return _s10(.6, 0, .55, 50, .10)
def s10b(): return _s10(3.2, .55, 1.0, 60, .08)
# ---------- s13 papan gelap
def s13a():
    S = _siang(tanpa=('depan', 'plafon', 'kanan')); S.G.diam(); papan_gelap(S); isi((1.6, 4.4, 2.2), (2.7, 5.7, 0), 9, PG, .7); isi((3.6, 5.0, 1.8), (2.7, 5.7, 0), 6, KG, .5); c = Cam(34)
    def u(t, d): S.G.goyang(t, .5); kam(c, t, d, (2.52, 4.40, 2.75), (2.66, 6.02, .05), (.02, .25, -.12), .003)
    return u
def s13b():
    S = _siang(tanpa=('depan', 'plafon', 'kanan')); S.G.diam(); papan_gelap(S); isi((1.6, 4.6, 1.5), (2.7, 5.6, 0), 6, PG, .5); isi((3.6, 5.0, 1.4), (2.7, 5.7, 0), 4, KG, .4); c = Cam(44)
    def u(t, d): S.G.goyang(t, .5); kam(c, t, d, (2.10, 4.42, 1.25), (2.72, 5.66, .02), (.10, .16, -.08), .003)
    return u
# ---------- s14-s19 malam ketiga
CC4 = .30
def s14a():
    S = Sanggar(tanpa=('depan', 'plafon')); isi((-.9, 5.0, 2.2), (-.9, 6.8, .4), 24, KG, .8); c = Cam(43)
    def u(t, d): S.G.main(t, CC4, kuat=1.45); x, z = shake(t * 2, .006); kam(c, t, d, (-1.55, 5.30, 1.55), (-1.28, 6.74, .40), (.18, .08, -.06), .009)
    return u
RH = dict(ayu=(1.02, 3.35), dinda=(-1.02, 3.40), bagas=(0, 4.10))
def _bertiga(A, t, lemas=1.0, tempo=1.0):
    for k, i in (('ayu', 1), ('dinda', 2)):
        if k in A: n = A[k]; nari(n, t - .1 * i, *RH[k], yaw((*RH[k], 0), (0, 3.95, 0)) * .55, tempo=1.25, kuat=.8, putar=.4, lemas=.15); n.ekspresi(takut=.45, sedih=.25, kedip=kd(t, i)); selesai(n, t)
    if 'bagas' in A: b = A['bagas']; nari(b, t, *RH['bagas'], .05, tempo=tempo, kaku=1, kuat=.8, putar=.4, lemas=lemas); b.kepala(x=16 + 5 * sin(t * 1.4), y=6 * sin(t)); b.ekspresi(sedih=.45, takut=.3, kedip=.4); selesai(b, t)
def s14b():
    S = Sanggar(); A = rombongan(('ayu', 'dinda', 'bagas')); isi((-1.0, .9, 2.5), (0, 3.8, 1.0), 36, KG, 1.2); isi((2.6, 1.4, 2.2), (.4, 4, 1.0), 14, BH, 1.0); c = Cam(28)
    def u(t, d): S.G.main(t, CC4, 1.25); _bertiga(A, t + .4, .8); kam(c, t, d, (.45, -.30, 1.65), (.0, 4.1, 1.0), (-.06, .30, -.03), .006)
    return u
def s14c():
    S = Sanggar(isian=.8, lampu=.8); r = ratih(); isi((-.9, 3.4, 2.0), (-1.9, 5.7, 1.2), 14, KG, .6); isi((-3.4, 3.8, 1.9), (-2.0, 5.7, 1.2), 16, BH, .6); c = Cam(38)
    def u(t, d): S.G.main(t, CC4, 1.25); q = ease((t - .1) / 1.9); nari(r, t + .5, jalur=lambda w: (-2.42 + 1.12 * ease((w - .6) / 1.9), 5.90 - .15 * ease((w - .6) / 1.9), .25), putar=.35, langkah=.36, kuat=.8); wajah_ratih(r); r.kepala(z=10, x=3, y=-8); selesai(r, t); kam(c, t, d, (-1.42, 2.75, 1.42), (-1.82, 5.8, 1.10), (.06, .12, 0), .006)
    return u
def s15a():
    S = Sanggar(); A = rombongan(('bagas', 'dinda')); b, e = A['bagas'], A['dinda']; S1.keringat(b); isi((-1.0, 1.4, 2.2), (0, 3.8, 1.0), 22, KG, .8); isi((1.8, 2.0, 2.0), (0, 3.9, 1), 11, BH, .7); c = Cam(35)
    def u(t, d): S.G.main(t, CC4, 1.25); w = .5 + .5 * sin(t * 2.6); nari(b, t + .6, .30, 3.85, .1, tempo=1.0, kaku=1, kuat=.6, putar=.2, lemas=1.5 + .5 * w, condong=8 + 6 * w); b.kepala(x=22, y=10 * sin(t * 1.7)); b.ekspresi(sedih=.5, takut=.35, kedip=.4); selesai(b, t); nari(e, t + .3, -.62, 3.60, .9, tempo=1.25, kuat=.6, putar=.2); tatap(e, tuple(kepala_(b, 0)), .8); e.ekspresi(sedih=.6, takut=.4, kedip=kd(t)); selesai(e, t); kam(c, t, d, (.40, .95, 1.42), (-.10, 3.8, .98), (-.05, .14, 0), .006)
    return u
def memeluk(b, e, t, q=1.0, y=3.9, jarak=.335):
    """Dinda memeluk Bagas dari depan. Kaki Dinda diam; badan Bagas masih bergoyang menari."""
    nari(b, t, 0, y, .10, tempo=1.0, kaku=1, kuat=.35, putar=.05, geser=.03, lemas=.5, tangan=''); bx, by = b.r.location.x, b.r.location.y; siap(e, .4, -.075, y - jarak - .40 * (1 - q), pi + .10); b.kepala(x=0, z=16, y=-8 + 5 * sin(t * 1.5)); upd(); b.r.location.x += .085 - kepala_(b, 0).x; e.sl.simpul.scale = (.001,) * 3; [setattr(o, 'hide_render', True) for o in e.sl.simpul.children]; e.putar('spine_01', 3); e.putar('spine_02', 5); upd(); p = titik(b, 'spine_02', False); s_ = titik(b, 'spine_03', False)
    for k, g, h, dz in (('r', 1, p, -.02), ('l', -1, s_, .00)): L0 = titik(e, 'upperarm_' + k, False) + Vector((g * .16, .24, -.10)); L1 = h + Vector((-g * .015, .165, dz)); tgn(e, k, L0.lerp(L1, q), (-g * (.4 + .6 * q), 1 - q, .1), (-g * (1 - q), -q, 0), siku=(g * 1.0, .1, -.6)); e.jari(k, 10, 8)
    for k, g in (('l', 1), ('r', -1)): sh = titik(b, 'upperarm_' + k, False); a = t * 1.8 + g; tgn(b, k, sh + Vector((g * (.36 + .03 * sin(a)), -.10, -.02 + .08 * sin(a * .9))), (g * .35, -.15, .9), (g * .6, -.4, -.4), siku=(g * .7, .1, -.7)); DS.lentik(b, k, .5 + .5 * sin(a))
    b.pegang_ = {}; e.sl and e.sl.ikut(.4, {})
def s15b():
    S = Sanggar(); A = rombongan(('bagas', 'dinda')); b, e = A['bagas'], A['dinda']; isi((-1.2, 2.0, 2.0), (0, 3.8, 1.2), 15, KG, .7); isi((1.8, 2.4, 1.9), (0, 3.8, 1.1), 10, BH, .6); c = Cam(36)
    def u(t, d): S.G.main(t, CC4, 1.25); memeluk(b, e, t + .5, ease((t - .1) / .7)); b.ekspresi(sedih=.55, takut=.5, kedip=.3); e.kepala(z=46, x=2, y=4); e.ekspresi(sedih=.6, kedip=1); b.rambut(t, 0); e.rambut(t, 0); kam(c, t, d, (-1.75, 1.75, 1.42), (.02, 3.78, 1.02), (.10, .10, 0), .005)
    return u
def s16a():
    S = Sanggar(); a = ayu(); isi((.8, 2.1, 1.8), (0, 3.8, 1.35), 9, KG, .45); isi((-1.1, 2.5, 1.7), (0, 3.8, 1.3), 7, BH, .4); c = Cam(46)
    def u(t, d): S.G.main(t, CC4, 1.25); nari(a, t + .8, 0, 3.9, -.35, tempo=1.25, kuat=.75, putar=.2, condong=6); tatap(a, (-1.1, 3.0, 1.35), .65); ucap(a, 's16a', t, takut=.55, kaget=.25, teriak=.22); selesai(a, t); h = kepala_(a, 0); x, z = shake(t, .007); c.at((.12 + x, 1.95 + .08 * ease(t / d), 1.45 + z), (h.x * .7, h.y, h.z - .15))
    return u
def s16b():
    S = Sanggar(); A = rombongan(('bagas', 'dinda')); b, e = A['bagas'], A['dinda']; r = ratih(); isi((-.8, 2.4, 1.1), (0, 3.6, .1), 6, KG, .4); isi((1.2, 2.6, 1.0), (.4, 4, .1), 6, BH, .4); c = Cam(42)
    def u(t, d): S.G.main(t, CC4, 1.25); memeluk(b, e, t + 1.5); e.kepala(z=46, x=2, y=4); e.rambut(.3, 0); b.rambut(t, 0); q = lambda w: ease((w - 1.0) / 2.2); nari(r, t + 1, jalur=lambda w: (-1.85 + .98 * q(w), 4.25 - .85 * q(w), .9), langkah=.40, putar=.15, kuat=.7); selesai(r, t); kam(c, t, d, (-.35, 2.02, .20), (-.28, 3.66, .22), (.02, .06, 0), .003)
    return u
def s17a():
    S = Sanggar(); A = rombongan(('bagas', 'dinda')); b, e = A['bagas'], A['dinda']; isi((.7, 2.2, 1.7), (0, 3.6, 1.3), 6, KG, .4); isi((-1.0, 2.4, 1.6), (0, 3.6, 1.3), 6, BH, .4); c = Cam(50)
    def u(t, d): S.G.main(t, CC4, 1.25); memeluk(b, e, t + 1.0); q = ease((t - .25) / .9); e.kepala(z=40 + 40 * q, x=4 - 4 * q, y=6 * q); e.putar('spine_03', 0, 0, 30 * q); e.ekspresi(sedih=.45, takut=.3 * (1 - q), kedip=1 - q if t < 1.2 else 0); e.rambut(t, 0); b.ekspresi(takut=.55, kedip=.3); b.rambut(t, 0); h = kepala_(e, 0); x, z = shake(t, .003); c.at((h.x - 1.35 + x, h.y - 1.05, h.z + .06 + z), (h.x + .02, h.y + .02, h.z - .06))
    return u
def s17b():
    S = Sanggar(isian=.8); e = dinda(); airmata(e); isi((.6, 2.4, 1.7), (0, 3.8, 1.35), 4.5, KG, .4); isi((-1.0, 2.6, 1.6), (0, 3.8, 1.3), 6, BH, .4); c = Cam(60); tk = lambda: W('s17b', 'bibirnya', 1.3)
    def u(t, d): S.G.main(t, CC4, 1.25); siap(e, .3, 0, 3.8, -.30); q = ease((t - tk()) / 1.5); e.kepala(z=-6, x=3, y=3 + 7 * q); e.ekspresi(sedih=.75 - .30 * q, takut=.2, senyum=.95 * q, kaget=.30 * q, kedip=kd(t) if q < .1 else 0); e.sl.ikut(t, {}); e.rambut(t, .05); h = kepala_(e, 0); x, z = shake(t, .002); f = ease(t / d); c.at((h.x - .46 + x, h.y - 1.32 + .16 * f, h.z + .02 + z), (h.x, h.y, h.z - .035))
    return u
def kembar(b, e, r, t, y=3.75, x=.95, tg=0):
    """Bagas dan Dinda berhadapan, gerak sama persis dengan Ratih di antaranya."""
    k = dict(tempo=1.0, kaku=1, putar=.35); b and nari(b, t, x, y, -pi / 2 + .45, **k); e and nari(e, t, -x, y, pi / 2 - .45, **k); r and nari(r, t, tg, y + .55, 0, **k)
def s18a():
    S = Sanggar(isian=1.0); b, e, r = bagas(), dinda(), ratih(); airmata(e); isi((-.4, 1.1, 2.3), (0, 3.9, 1.1), 28, KG, 1.0); isi((2.4, 1.8, 2.2), (0, 3.9, 1.1), 14, BH, .8); c = Cam(29)
    def u(t, d): S.G.main(t, CC4, 1.25); kembar(b, e, r, t + .9); b.ekspresi(takut=.7, sedih=.5, kedip=.15); e.ekspresi(takut=.5, sedih=.6, senyum=.35, kaget=.3, kedip=0); wajah_ratih(r); [selesai(n, t) for n in (b, e, r)]; kam(c, t, d, (.12, .10, 1.55), (0, 4.0, 1.0), (-.04, .22, -.02))
    return u
def s18b():
    S = Sanggar(isian=1.0); b, e, r = bagas(), dinda(), ratih(); isi((-.5, 1.9, 2.0), (0, 4.2, 1.3), 13, KG, .6); isi((1.2, 2.4, 2.0), (0, 4.3, 1.3), 10, BH, .6); c = Cam(43)
    def u(t, d): S.G.main(t, CC4, 1.25); kembar(b, e, r, t + 2.6, x=.80); b.ekspresi(takut=.7, sedih=.5); e.ekspresi(takut=.5, sedih=.6, senyum=.35, kaget=.3, kedip=0); wajah_ratih(r); [selesai(n, t) for n in (b, e, r)]; kam(c, t, d, (-.05, 1.50, 1.50), (0, 4.2, 1.22), (.02, .16, 0))
    return u
AS = (2.42, 4.55)
def s19a():
    S = Sanggar(isian=1.0); papan_gelap(S); a = ayu(); isi((1.2, 2.9, 1.9), (2.4, 4.5, 1.1), 10, KG, .5); isi((3.6, 3.0, 1.9), (2.5, 4.6, 1.1), 8, BH, .5); c = Cam(38)
    def u(t, d): S.G.main(t, CC4, 1.25); nari(a, t + .6, *AS, -.15, tempo=1.25, kuat=.75, putar=.25); q = ease((t - .7) / .6); a.kepala(z=30 * q, x=4 + 16 * q); lirik(a, .0012 * q, -.0012 * q); a.ekspresi(takut=.5, sedih=.35, kedip=kd(t)); selesai(a, t); kam(c, t, d, (2.85, 1.70, 1.45), (2.40, 4.55, 1.05), (.05, .12, 0))
    return u
def s19b():
    S = Sanggar(isian=1.0, tanpa=()); papan_gelap(S); a = ayu(); isi((1.5, 5.9, 1.9), (2.6, 5.0, .4), 13, KG, .5); isi((3.7, 5.9, 1.8), (2.6, 4.9, .6), 10, BH, .5); c = Cam(33)
    def u(t, d): S.G.main(t, CC4, 1.25); nari(a, t + 2.2, 2.46, 4.62, pi + .1, tempo=1.25, kuat=.7, putar=.2); a.kepala(x=24, z=-4); a.ekspresi(takut=.5, sedih=.3, kedip=kd(t)); selesai(a, t); kam(c, t, d, (3.05, 7.0, 1.72), (2.52, 4.95, .72), (-.05, -.10, -.03))
    return u
def s20a():
    S = Sanggar(isian=1.0); a = ayu(); b, e, r = bagas(), dinda(), ratih(); isi((3.0, 2.4, 1.9), (2.2, 4.2, 1.3), 8, KG, .45); isi((1.0, 2.6, 1.8), (2.2, 4.2, 1.3), 7, BH, .4); c = Cam(43)
    def u(t, d): S.G.main(t, CC4, 1.25); nari(a, t + .3, 1.35, 3.35, .2, tempo=1.25, kuat=.6, putar=.2); a.kepala(z=22 - 50 * ease((t - .8) / .8), x=3); a.ekspresi(takut=.6, kaget=.3, sedih=.3, kedip=kd(t)); selesai(a, t); kembar(b, e, r, t + .8, 4.9, .8, .0); b.ekspresi(takut=.6); e.ekspresi(senyum=.4, sedih=.5); wajah_ratih(r); [selesai(n, t) for n in (b, e, r)]; kam(c, t, d, (1.75, 1.15, 1.50), (.95, 3.9, 1.16), (-.03, .12, 0))
    return u
def s20b():
    S = Sanggar(isian=1.1, tanpa=('depan', 'plafon', 'kanan')); papan_gelap(S); a = ayu(); isi((1.7, 4.8, 2.0), (2.7, 5.6, 0), 24, KG, .6); isi((3.7, 5.0, 1.7), (2.7, 5.6, 0), 14, BH, .5); c = Cam(38)
    def u(t, d): S.G.main(t, CC4, 1.25); nari(a, t + 1.4, 2.62, 4.56, pi, tempo=1.25, kuat=.35, putar=.1, tangan=''); [tgn(a, k, titik(a, 'upperarm_' + k, False) + Vector((-g * .22, .02 + .02 * sin(t * 2), -.36)), (-g * .5, .3, -.7), (g, 0, 0), siku=(-g, -.3, -.4)) for k, g in (('l', 1), ('r', -1))]; a.kepala(x=24); kosongkan(a); selesai(a, t); kam(c, t, d, (2.62, 5.02, 2.70), (2.68, 5.52, 0), (0, .06, -.14), .003)
    return u
def s20c():
    H = DS.Lembah(); isi((0, 1.0, 2.4), (0, 6, .4), 9, BH, 1.4); m = bahan('tembok', (.105, .085, .060), rough=1, bump=.6, bscale=14); Y = np.linspace(-2, 7.2, 24); mesh('setapak', [(.10 + .16 * sin(y * .9) + q * (.55 - .02 * y), y, .012) for y in Y for q in (-1, 1)], [(i * 2, i * 2 + 1, i * 2 + 3, i * 2 + 2) for i in range(23)], m); c = Cam(46)
    def u(t, d): H.angin(t, .8); [H.lampu(i, 1 if (t * 3 + i) % 7 > .3 else .7) for i in range(17)]; kam(c, t, d, (.10, -1.3, 2.7), (-.35, 50, -12.5), (.0, .45, .03), .006)
    return u
# ---------- sampul
def s90c():
    S = Sanggar(isian=1.1); b, e, r = bagas(), dinda(), ratih(); airmata(e); isi((-.5, 1.7, 2.0), (0, 4.0, 1.3), 24, KG, .8); isi((1.8, 2.2, 2.1), (0, 4.0, 1.3), 18, BH, .7); c = Cam(37)
    def u(t, d): S.G.main(.4, CC4); kembar(b, e, r, 1.75 * 1.0, 3.75, .64, .02); nari(r, 1.75 * 2, .02, 4.35, 0, putar=0); b.kepala(z=-6, x=2); e.kepala(z=6, x=2); b.ekspresi(takut=.85, kaget=.5, sedih=.4); e.ekspresi(takut=.6, sedih=.7, kaget=.4, senyum=.2, kedip=0); r.kepala(z=4, x=3, y=-6); wajah_ratih(r); [selesai(n, 0) for n in (b, e, r)]; c.at((-.10, .55, 1.52), (.03, 4.1, 1.18))
    return u
SHOTS = {n: f for n, f in list(globals().items()) if n[:1] == 's' and n[1:3].isdigit() and callable(f) and getattr(f, '__module__', '') == __name__}
