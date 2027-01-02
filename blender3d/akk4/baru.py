"""Angkat Kakimu Part 4-5: gerakan dan tempat baru. Dipakai akk4 dan akk5.
bangkit(g, t, x, y, rz, q) = suster ngesot dari berlutut (q 0) ke berdiri miring (q 1). dudukan(x, y, putar, tinggi) = tempat duduk tak terlihat untuk naik()/di_kasur() (kasur, meja). di_kasur(n, t, k, maju) = duduk di kasur, lutut setengah menekuk.
sila_roda(n, t, k) = bersila di kursi roda. putar_roda(n, k, t) = dua tangan mendorong roda. rok_pendek(n, k) = rok tersingkap di atas lutut (close-up lutut).
RGenset (C: x -1.5..1.5, y 0..3.6; pintu y=0 x=.72; tuas merah di dinding kanan y=.98; mesin di tengah dengan kolong). seragam_kosong(x, y, rz). pasang_sandal(n) = sandal kuning Vina di kaki n. Gerbang (D)."""
import sys; from dasar_akk import *; import dasar_akk as DS; from dasar_akk import _baca_W, _tulis_W, _letak_W, _QX, _QY, _QZ, _sela, _badan_duduk, _lurus
def bangkit(g, t, x, y, rz, q):
    q = klem(q); d = V((sin(rz), -cos(rz), 0))
    if q > .999: berdiri_miring(g, t, (x, y), rz); return
    g.r.rotation_euler = (0, 0, rz); berlutut(g, t, (x, y), tegak=1, bungkuk=10 + 26 * sin(pi * q)); A = PO._potret(g)
    if q <= .001: return
    berdiri_miring(g, t, (x, y), rz); B_ = PO._potret(g); campur_sikap(g, A, B_, ease(q)); upd(); lo = min(titik(g, b + x, False).z - h for b, h in (('ball_', .018), ('foot_', .045), ('calf_', .065)) for x in 'lr'); g.r.location.z += max(0, -lo); upd()
def dudukan(x, y, putar, tinggi, sandar=.25, tepi=.31): return Benda('dudukan', x, y, 0, putar, None, atas=tinggi, kotak=(.5, .6), duduk=tinggi, tepi=tepi, gaya='kayu', sandar=sandar, ukuran=(.5, .6, tinggi))
def di_kasur(n, t, k, maju=.44, sp=(-20, -12, 0, 8, 10, 4), lebar=.085):
    """Duduk di kasur: dua telapak di kasur, maju = jarak mata kaki dari tengah dudukan."""
    W = _badan_duduk(n, t, k, None, 0, sp); z = n.r.scale.z; H = n.gerak_siap['kepala']['foot_l'][2] * z + .006; K = {}; A = {}
    for q, s in (('l', 1), ('r', -1)): K[q], A[q] = kaki_W(n, W, q, ke_badan(n, k.titik(s * lebar, -maju - .03 * (s > 0), k.duduk + H)), (.10 * s, -.55, 1), (.10 * s, -1, .15))
    _tulis_W(n, W); upd(); n.lutut_ = {q: dari_badan(n, K[q]) for q in 'lr'}; n.mata_kaki = {q: dari_badan(n, A[q]) for q in 'lr'}
def sila_roda(n, t, k, condong=8):
    """Kaki disilangkan di dudukan kursi roda, lutut agak naik di antara sandaran tangan."""
    z = n.r.scale.z; W = _badan_duduk(n, t, DS.Benda_(k), None, 0, (-6, 2, 4 + condong * .5, 6 + condong, 5 + condong * .5, 0)); H = .060 + n.m['sol'] * z
    for q, s in (('l', 1), ('r', -1)): kaki_W(n, W, q, ke_badan(n, k.titik(-.050 * s, -.205 - .050 * (s > 0), k.duduk + H + .012 * (s > 0))), (.62 * s, -.62, .80), (-.55 * s, -.80, -.05), (.10 * s, -.10, 1))
    _tulis_W(n, W); upd()
def putar_roda(n, k, t, T=.95, kiri=True, kanan=True):
    """Dua tangan mendorong gelang roda ke depan lalu kembali. Panggil sesudah k.di_ dan pose badan."""
    f = (t / T) % 1.; p = ease(f / .58); b = ease((f - .58) / .42); ph = math.radians(-16 + 74 * (p - b)); upd()
    for q, s in (('l', 1), ('r', -1)):
        if not (kiri if s > 0 else kanan): continue
        r = .300 + .045 * sin(pi * klem((f - .58) / .42)); c = k.titik(s * .322, .14 - r * sin(ph), .305 + r * cos(ph)); tgn(n, q, c, k.arah(-.10 * s, -cos(ph), -sin(ph) - .1), k.arah(-.35 * s, .6 * sin(ph), -cos(ph)), siku=arah(n, (.75 * s, .7, -.1))); n.jari(q, 46 - 26 * sin(pi * klem((f - .58) / .42)), 30)
def dorong_sendiri(n, k, t, x, y0, v, ke=1, condong=8, tangan=True):
    """Vina bersila di kursi roda, memutar roda sendiri searah y. Kembalikan y."""
    s = v * (t + .10 * sin(2 * pi * t / .95) / (2 * pi) * .95 * 3); y = y0 + ke * s; k.di_(x, y, 180 if ke > 0 else 0, s); sila_roda(n, t, k, condong + 5 * sin(2 * pi * t / .95)); tangan and putar_roda(n, k, t); return y
def rok_pendek(n, k=.62):
    for nm in ('bawahan', 'baju'):
        if nm not in n.o: continue
        v = V3(n.o[nm]); zp = n.r.data.bones['pelvis'].head_local.z - .04; m = v[:, 2] < zp; v[m, 2] = zp + (v[m, 2] - zp) * k; tulis(n.o[nm], v)
def gemetar_kaki(n, t, kuat=1.0):
    W = _baca_W(n)
    for q, s in (('l', 1), ('r', -1)): a = kuat * (1.5 * sin(t * 27 + s) + .9 * sin(t * 41 + 2 * s)); W['calf_' + q] = _QX(a) @ W['calf_' + q]; W['thigh_' + q] = _QX(-a * .6) @ W['thigh_' + q]
    _tulis_W(n, W); upd()
# ---------- ruang genset
class RGenset:
    def __init__(s, terang=0., tanpa=(), bulan=1.0, buka=0, luar=False):
        s.R = R = P_R.Ruang(3.0, 3.6, 2.8, dinding='dua warna', warna=(.235, .225, .190), warna2=(.095, .125, .115), lantai='semen', warna_lantai=(.17, .165, .15), plafon='polos', warna_kayu=(.13, .15, .15), pintu=[dict(di='depan', pos=.72, gaya='besi', warna=(.13, .15, .15), ukuran=(.95, 2.05), buka=buka, gelap=not luar)], jendela=[dict(di='belakang', pos=-.75, gaya='kotak', ukuran=(.60, .42), sengkang=2.05, warna=(.16, .17, .16), cahaya='malam')], lampu='neon', posisi_lampu=[(-.1, 1.7)], kuat=.75, hari='malam', tanpa=tanpa); s.pt = R.pintu[0]; s.mesin(); s.tuas(); s.bulan = [light('AREA', (-.75, 3.35, 2.25), 9 * bulan, BM, .5, target=(.5, .9, .4), gl=False), light('AREA', (-1.3, .4, 2.3), 3.2 * bulan, BM, .6, target=(.6, 1.2, .6), gl=False)]; P.ember(-1.20, .45, 0, 20, warna=(.10, .12, .13), air=False); PR.drum(1.12, 3.15, 0, 0, warna=(.14, .09, .04)); s.nyala(terang)
    def nyala(s, k): [l.nyala(k) for l in s.R.lampu]; s.R.cahaya.data.energy = s.R.__dict__.setdefault('_e0', s.R.cahaya.data.energy) * (.10 + .9 * k); DS.SD.__dict__; terang(s.mi, .05 + 2.2 * k)
    def mesin(s):
        x, y = -.38, 1.78; e = s.ms = empty('genset', (x, y, 0)); K = Rakit(e); h = bahan('besi', (.050, .115, .075), metal=.25); a = bahan('besi', (.11, .115, .115), metal=.5); g = bahan('besi', (.025, .027, .028), metal=.4); kr = bahan('krom', 'krom'); mm = bahan('besi', (.085, .075, .065), metal=.4)
        [K.k(g, px, q * .29, .30, 1.0 * 1.56 if px == 0 else .1, .09, .09, bv=.008) for q in (-1, 1) for px in (0,)]; [K.k(g, px, q * .29, .128, .085, .085, .256) for px in (-.70, .70) for q in (-1, 1)]; [K.k(g, px, 0, .30, .07, .58, .07) for px in (-.70, 0, .70)]
        K.k(h, -.30, 0, .62, .62, .46, .54, bv=.025); K.k(h, -.30, 0, .95, .50, .34, .13, bv=.03); [K.p(a, [(-.52 + .145 * i, -.235, .80), (-.52 + .145 * i, -.285, .76), (-.52 + .145 * i, -.285, .52)], .020) for i in range(4)]; K.k(a, -.30, -.262, .50, .58, .05, .07, bv=.01); [K.o(a, (-.50 + .135 * i, 0, 1.03), (.050, .070, .035), 14) for i in range(4)]
        K.p(h, [(.06, 0, .60), (.66, 0, .60)], .225, halus=False, n=28); [K.p(a, [(u, 0, .60), (u + .03, 0, .60)], .238, halus=False, n=28) for u in (.08, .34, .60)]; K.p(g, [(.66, 0, .60), (.71, 0, .60)], .12, halus=False, n=20); K.k(h, .36, 0, .86, .30, .26, .14, bv=.012)
        K.k(a, -.69, 0, .66, .09, .52, .62, bv=.012); [K.k(g, -.742, 0, .40 + .050 * i, .012, .46, .018) for i in range(11)]; K.p(mm, [(-.15, .12, 1.0), (-.15, .12, 1.45), (-.15, .22, 1.62), (-.15, 1.0, 1.95), (-.15, 1.80, 1.95)], .045); K.k(mm, .36, .02, 1.02, .46, .36, .16, bv=.03); K.p(g, [(.44, .02, 1.10), (.44, .02, 1.14)], .035, halus=False, n=14); K.p(g, [(.10, -.20, .55), (-.02, -.30, .46), (.20, -.30, .40), (.36, -.20, .50)], .014)
        K.k(bahan('besi', (.10, .105, .10)), .36, -.245, .80, .30, .05, .24, bv=.006); [K.p(kr, [(.28 + .085 * i, -.262, .85), (.28 + .085 * i, -.276, .85)], .028, halus=False, n=18) for i in range(3)]; K.jadi('genset'); s.mi = mat('lampu_genset', (.10, .5, .12), .4, emit=(.15, 1, .25), power=.05, fog=False); ball((.28, -.276, .745), (.010, .006, .010), s.mi, e, 3)
    def getar(s, t, k=1): s.ms.location = (-.38 + .0016 * k * sin(t * 95), 1.78 + .0012 * k * sin(t * 83 + 1), .001 * k * sin(t * 101))
    PV = V((1.385, .98, 1.56)); LT = .215
    def tuas(s):
        K = Rakit(empty('kotak_tuas')); b = bahan('besi', (.16, .17, .165), metal=.3); K.k(b, 1.468, .98, 1.585, .065, .26, .46, bv=.01); K.k(bahan('besi', (.30, .25, .03)), 1.434, .98, 1.365, .006, .18, .05); K.k(bahan('besi', (.05, .05, .05), metal=.4), 1.415, .98, 1.56, .075, .065, .085, bv=.01); K.p(bahan('besi', (.05, .05, .05)), [(1.47, .98, 1.81), (1.47, .98, 2.80)], .018, halus=False); K.jadi('kotak_tuas'); s.tu = empty('tuas', tuple(s.PV)); K = Rakit(s.tu); m = bahan('catkayu', (.50, .018, .014)); K.p(m, [(0, 0, 0), (0, 0, s.LT - .03)], .013, halus=False, n=14); K.p(m, [(0, -.055, s.LT), (0, .055, s.LT)], .019, halus=False, n=18); [K.o(m, (0, q * .055, s.LT), (.019, .012, .019), 14) for q in (-1, 1)]; [o.__setitem__('tempel', 1) for o in K.jadi('tuas')]; s.tarik(0)
    def tarik(s, q):
        """q 0 = mati (tuas ke atas), 1 = nyala (ke bawah). Kembalikan titik gagangnya."""
        a = math.radians(-14 - 128 * q); s.tu.rotation_euler = (0, a, 0); return s.PV + V((sin(a), 0, cos(a))) * s.LT
def raih_tuas(n, p, q=1.0, k='l', genggam=1.0):
    """Tangan k menggenggam gagang tuas (melintang searah y) di p."""
    tgn(n, k, V(p) + V((-.006, 0, .030)), (.90, .0, .35), (.25, 0, -1), siku=(-.4, .8, -.5)); n.jari(k, 18 + 52 * genggam, 10 + 30 * genggam)
def seragam_kosong(x, y, rz=0):
    """Seragam suster tergeletak kempis di lantai, dengan topinya."""
    g = ngesot(loc=(0, -12, 0)); L = []; A = np.concatenate([V3(g.o[k]) for k in ('baju', 'bawahan') if k in g.o]); c = (A[:, 2].min() + A[:, 2].max()) / 2; e = empty('seragam', (x, y, 0)); e.rotation_euler.z = rz; yb = (A[:, 1].min() + A[:, 1].max()) / 2; rg = np.random.default_rng(3)
    for k in ('baju', 'bawahan'):
        if k not in g.o: continue
        o = g.o[k]; me = o.data.copy(); w = bpy.data.objects.new('seragam_' + k, me); bpy.context.scene.collection.objects.link(w); v = V3(o); X, Y, Z = v[:, 0] * 1.10, v[:, 2] - c, v[:, 1] - yb; kr = .010 * np.sin(Y * 26 + X * 19) + .007 * np.sin(X * 47 - Y * 13) + .006 * np.sin(Y * 61 + 2 * X); N = np.stack([X + .03 * np.sin(Y * 7) + .12 * np.clip(-Y - .1, 0, 1) ** 1.3 * np.sign(X + .01) * .4, Y + .02 * np.sin(X * 15), np.clip(.020 - Z * .085 + np.abs(kr), .004, .10)], -1); tulis(w, N); w.parent = e; w['tempel'] = 1; L.append(w)
    for o in bpy.data.objects:
        if o.name.startswith('topi_s') and o.parent: o.parent.parent = None
    tp = next((o for o in bpy.data.objects if o.type == 'EMPTY' and o.name.startswith('topi_s')), None)
    [setattr(o, 'hide_render', True) for o in g.o.values()]; [setattr(h['ob'], 'hide_render', True) for h in g.hr]
    for o in list(bpy.data.objects):
        if o.name.startswith(('ngesot', 'kuku', 'helai', 'poni')) and o.type != 'EMPTY': o.hide_render = True
    K = Rakit(empty('topi_lepas', (.16, .78, .01), e)); m = bahan('kain', (.43, .43, .40)); K.k(m, 0, 0, .025, .135, .060, .045, (-14, 0, 20), .012); K.k(m, 0, -.02, .040, .155, .010, .060, (-30, 0, 20), .004); K.k(bahan('kain', (.035, .065, .16)), .002, -.028, .050, .150, .006, .009, (-30, 0, 20), .001); K.jadi('topi_l'); return e
def pasang_sandal(n):
    """Sandal kuning Vina di dua kaki n (telanjang). Badan n naik setebal sol: n.sol_s."""
    S = DS.acuan_sandal(); z = n.r.scale.x; D = DS._sol_data(n); n.sandal_ = S
    for q in 'lr':
        a = D[q]['v']; b = a[a[:, 2] < .012]; e = S[q]; e['tempel'] = 1; E = empty('ikat_' + q); E['tempel'] = 1; e.parent = E; e.scale = (1 / z,) * 3; e.location = ((b[:, 0].min() + b[:, 0].max()) / 2, (D[q]['y0'] + D[q]['y1']) / 2, -.019 / z); [o.__setitem__('tempel', 1) for o in e.children]; S['i' + q] = E
    n.sol_s = .019
    def di(): [tempel(n, 'foot_' + q, S['i' + q]) for q in 'lr']
    return di
