"""Jangan Berhenti Nari Part 2. Memakai jbn1. Baru di sini: Ratih terlihat jelas, desa di lembah, jalan hutan, HP tanpa sinyal."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__)); _B = os.path.dirname(_D)
import importlib.util as _iu
def _muat_(nm, f):
    if nm not in sys.modules: q = _iu.spec_from_file_location(nm, f); m = _iu.module_from_spec(q); sys.modules[nm] = m; q.loader.exec_module(m)
    return sys.modules[nm]
S1 = _muat_('jbn1_s', _B + '/jbn1/scenes.py'); from jbn1_s import *; from jbn1_s import _pejam, _tidur; from dasar_jbn import *; import dasar_jbn as DS; isi = S1.isi; W = S1.W
muat(_D); DUR = rencana('jbn2')
XY = dict(dinda=(-1.02, 4.15), ayu=(.10, 4.30), bagas=(1.12, 4.15), lastri=(-.35, 3.0)); BD = {'dinda': dinda, 'ayu': ayu, 'bagas': bagas, 'lastri': lastri}
def rombongan(kk=('dinda', 'ayu', 'bagas', 'lastri')): return {k: BD[k]() for k in kk}
def menari(A, t, lemas=0, muka_=True, geser=.045, **posisi):
    """Semua tokoh yang sadar menari serempak (sedikit tertinggal dari Mbah Lastri)."""
    for i, (k, n) in enumerate(A.items()):
        x, y = posisi.get(k, XY[k]); nari(n, t - (0 if k == 'lastri' else .10 + .07 * i), x, y, 0, lemas=lemas * (.6 + .2 * i), kuat=1 if k == 'lastri' else .88, geser=geser); muka_ and (n.ekspresi(kedip=1) if k == 'lastri' else n.ekspresi(takut=.42, sedih=.15, kedip=kd(t, i))); selesai(n, t)
# ---------- s01-s03 ikut menari
def s01a():
    S = Sanggar(); A = rombongan(); isi((-1.0, .8, 2.5), (0, 3.9, 1.1), 46, KG, 1.4); isi((2.6, 1.2, 2.2), (.6, 4, 1.0), 16, BH, 1.0); c = Cam(26)
    def u(t, d): S.G.main(t, .60); menari(A, t + .4); kam(c, t, d, (.50, -.75, 1.62), (.02, 4.0, 1.02), (-.10, .40, -.03))
    return u
def s02a():
    S = Sanggar(); A = rombongan(('ayu', 'lastri')); isi((1.0, 1.8, 2.1), (0, 3.9, 1.2), 17, KG, .7); isi((-1.6, 3.0, 2.0), (0, 4, 1.2), 9, BH, .6); c = Cam(36)
    def u(t, d): S.G.main(t, .60); menari(A, t + .9, lastri=(-.62, 3.35), ayu=(.18, 4.10)); a = A['ayu']; a.kepala(z=-22, x=8); lirik(a, -.0012, 0); a.ekspresi(takut=.35, kedip=kd(t)); a.rambut(t, .1); kam(c, t, d, (.62, 1.30, 1.45), (-.10, 4.0, 1.02), (-.06, .12, 0))
    return u
def s02b():
    S = Sanggar(); A = rombongan(('ayu',)); isi((.9, 3.2, 1.8), (.1, 4.2, 1.4), 7, KG, .4); isi((-1.0, 3.6, 1.8), (.1, 4.2, 1.4), 6, BH, .4); c = Cam(50)
    def u(t, d): S.G.main(t, .60); a = A['ayu']; nari(a, t + 2.6, .1, 4.3, .55, putar=.5); q = ease((t - .4) / .6) * (1 - ease((t - 2.0) / .5)); a.kepala(z=10 + 26 * q, x=4); lirik(a, .0018 * q, 0); a.ekspresi(takut=.4, kaget=.1 * q, kedip=kd(t)); selesai(a, t); h = kepala_(a, 0); x, z = shake(t, .004); c.at((h.x - .55 + x, h.y - 1.45, 1.52 + z), (h.x + .02, h.y, h.z - .10))
    return u
def s03a():
    S = Sanggar(); A = rombongan(); isi((-1.0, 2.0, 1.0), (0, 3.9, .1), 14, KG, .6); isi((1.8, 2.6, .9), (0, 3.9, .1), 9, BH, .5); c = Cam(25)
    def u(t, d): S.G.main(t, .60); menari(A, t + .2, muka_=False, geser=.13, lastri=(-.98, 3.70), dinda=(-.36, 4.15), ayu=(.30, 3.80), bagas=(.92, 4.20)); kam(c, t, d, (-.20, 1.62, .24), (-.12, 4.0, .30), (.30, .05, 0), .003)
    return u
def s03b():
    S = Sanggar(); A = rombongan(('ayu', 'bagas')); isi((-.6, 2.9, .9), (0, 3.9, .1), 7, KG, .4); isi((1.2, 3.2, .8), (0, 3.9, .1), 5, BH, .4); c = Cam(40)
    def u(t, d): S.G.main(t, .60); menari(A, t + 1.9, muka_=False, geser=.13, ayu=(-.05, 3.85), bagas=(.85, 4.35)); kam(c, t, d, (-.55, 2.35, .24), (.10, 3.90, .15), (.06, .10, 0), .003)
    return u
# ---------- s04-s06 Ratih. Ia di depan mereka: y 1.4, dilihat dari arah rombongan (kamera menghadap -y)
RT = (.05, 1.45)
def _depan(isian=.9): S = Sanggar(tanpa=(), isian=isian); light('AREA', (1.6, 3.2, 2.7), 30, KG, 1.0, target=(0, 1.3, 1.0), gl=False); light('AREA', (-2.8, .5, 2.6), 46, BH, 1.0, target=(0, 1.5, 1.1), gl=False); return S
def s04a():
    S = Sanggar(); A = rombongan(('ayu', 'dinda')); isi((.9, 3.1, 1.8), (.1, 4.2, 1.4), 7, KG, .4); isi((-.8, 3.2, 1.6), (.1, 4.2, 1.4), 7, BH, .4); c = Cam(54)
    def u(t, d): S.G.main(t, .60); menari({'dinda': A['dinda']}, t + 1.2); a = A['ayu']; nari(a, t + 1.0, .10, 4.3, 0, putar=.35, kuat=.7); q = ease((t - .5) / .5); a.kepala(z=-4, x=12 - 14 * q); a.ekspresi(takut=.45, kaget=.50 * q, kedip=0); selesai(a, t); h = kepala_(a, 0); x, z = shake(t, .004); c.at((h.x + 1.10 + x, h.y - .92, h.z + .05 + z), (h.x - .03, h.y, h.z - .06))
    return u
def s04b():
    S = _depan(); r = ratih(); A = rombongan(('dinda', 'bagas')); c = Cam(38)
    def u(t, d): nari(r, t + .6, *RT, 0, tempo=.9); wajah_ratih(r); selesai(r, t); menari(A, t, muka_=False, dinda=(-1.15, 4.0), bagas=(1.25, 4.15)); kam(c, t, d, (-.12, 6.15, 1.62), (.02, 1.6, 1.12), (.05, -.45, -.03))
    return u
def s05a():
    S = _depan(); r = ratih(); isi((.5, 3.0, 1.7), (0, 1.5, 1.3), 9, KG, .5); c = Cam(38); T = 1.7
    def u(t, d): nari(r, t + .4, jalur=lambda q: (*RT, pi * 1.0 * ease((q - .5) / T)), tempo=.9, putar=.5, langkah=.40); wajah_ratih(r); selesai(r, t); kam(c, t, d, (.62, 4.05, 1.48), (.04, 1.45, 1.10), (-.08, -.18, .02))
    return u
def s05b():
    S = _depan(.55); r = ratih(); isi((.7, 2.6, 1.7), (0, 1.5, 1.5), 2.6, KG, .35); isi((-.8, 2.3, 1.5), (0, 1.5, 1.5), 3.2, BH, .35); c = Cam(56)
    def u(t, d): nari(r, t + 1.2, *RT, pi, tempo=.9, putar=.25); P_ = pose_tari(t + 1.2, 0, .9)[0]; r.kepala(z=P_['kep'][2] * .45 + 6, x=-2, y=P_['kep'][1] * 1.0); wajah_ratih(r); selesai(r, t); h = kepala_(r, .01); x, z = shake(t, .003); e = ease(t / d); c.at((h.x + .52 + x, h.y + 1.30 - .22 * e, h.z + .02 + z), (h.x, h.y, h.z - .035))
    return u
def s06a():
    S = Sanggar(tanpa=('depan', 'plafon'), isian=.9); A = rombongan(('dinda', 'ayu', 'bagas')); r = ratih(); isi((-.6, 2.2, 3.2), (0, 3.9, .6), 40, KG, 1.2); kn = Kain((.42, .012, .016), 'ekor6', 60, 9); c = Cam(29); C0 = (0, 3.95); w_ = .62
    def jl(q): a = -.9 - w_ * q; x, y = C0[0] + 1.32 * cos(a), C0[1] + 1.32 * sin(a); return x, y, yaw((x, y, 0), (*C0, 0))
    def u(t, d):
        S.G.main(t, .60); menari(A, t + .3, muka_=False, dinda=(-.45, 3.70), ayu=(.10, 4.30), bagas=(.52, 3.68)); [n.ekspresi(takut=.45) for n in A.values()]; q0 = t; nari(r, t, jalur=jl, tempo=1.0, putar=.3, langkah=.42); wajah_ratih(r); selesai(r, t); T_ = []
        for i in range(9): x, y, _ = jl(q0 - .30 * i); v = Vector((x - C0[0], y - C0[1], 0)).normalized(); T_.append(Vector((x, y, 0)) + v * (.16 + .03 * sin(i * 1.7 + t)) + UP * (.62 * (1 - i) if i < 1 else .014))
        kn.set(T_, [(a.x - C0[0], a.y - C0[1], .02) for a in T_], .24, t, rapat=([0, .10, .9, 1], [.35, .8, 1, .8])); kam(c, t, d, (.05, 1.70, 5.05), (0, 3.95, .15), (0, .22, -.25), .003)
    return u
# ---------- s07-s09 Dinda goyah
def s07a():
    S = Sanggar(); A = rombongan(('dinda', 'ayu')); e = A['dinda']; muka(e, 6, (.5, -.8, .2), KG, .35); isi((-.2, 3.0, 1.6), (-1, 4.1, 1.2), 7, BH, .4); c = Cam(44)
    def u(t, d): S.G.main(t, .60); nari(A['ayu'], t + .7, *XY['ayu'], 0, kuat=.8); A['ayu'].ekspresi(takut=.4); selesai(A['ayu'], t); nari(e, t + .8, *XY['dinda'], .10, kuat=.6, putar=.4, lemas=.55); tatap(e, (.10, 4.2, 1.45), .55); ucap_tokoh(e, 'DINDA', 's07a', t, sedih=.55, takut=.40); selesai(e, t); kam(c, t, d, (-.20, 2.30, 1.34), (-.92, 4.12, 1.12), (.06, .10, 0))
    return u
def s07b():
    S = Sanggar(); e = dinda(); isi((-1.9, 3.0, 1.3), (-1, 4.1, .7), 9, KG, .5); isi((.2, 3.1, 1.3), (-1, 4.1, .7), 7, BH, .5); c = Cam(38)
    def u(t, d): S.G.main(t, .60); q = ease((t - .2) / .6); g = q * (.5 + .5 * sin(t * 7)); nari(e, t + 2.0, -1.02, 4.15, .1, kuat=.55, putar=.3, lemas=.6 + .5 * q + .15 * g, condong=6 * g); e.ekspresi(sedih=.6, takut=.5, kedip=.2); selesai(e, t); kam(c, t, d, (-1.75, 2.10, .95), (-1.0, 4.12, .74), (.05, .10, 0), .006)
    return u
def s08a():
    S = Sanggar(isian=.9); r = ratih(); isi((-1.2, 2.6, .9), (-.2, 3.4, .1), 8, KG, .4); isi((.9, 2.7, .8), (-.2, 3.4, .1), 8, BH, .4); c = Cam(46); T = max(2.0, DUR('s08a'))
    def u(t, d): S.G.main(t, .60); nari(r, t, jalur=lambda q: (.45 - .55 * q, 3.35 - .02 * q, -pi / 2 - .15), tempo=1.0, putar=.15, langkah=.40, geser=0); selesai(r, t); x, z = shake(t, .003); y0 = .45 - .55 * t; c.at((y0 - .18 + x, 1.95, .20 + z), (y0 - .04, 3.35, .17))
    return u
RD = (-1.04, 3.28)
def s08b():
    S = Sanggar(); A = rombongan(); r = ratih(); isi((.6, 2.0, 2.3), (-.6, 3.8, 1.1), 28, KG, .9); isi((-3.0, 2.4, 2.2), (-1, 3.7, 1.1), 16, BH, .8); c = Cam(30)
    def u(t, d): S.G.main(t, .60); menari({k: A[k] for k in ('ayu', 'bagas', 'lastri')}, t + .5, lastri=(1.15, 2.95), ayu=(.12, 4.55), bagas=(1.05, 4.5)); [tatap(A[k], (*RD, 1.4), .7) for k in ('ayu', 'bagas')]; [A[k].rambut(t, .1) for k in ('ayu', 'bagas')]; e = A['dinda']; nari(e, t + .5, -1.02, 4.12, 0, kuat=.5, putar=.2, lemas=.6); e.ekspresi(takut=.6, kaget=.5, kedip=0); selesai(e, t); nari(r, t + .5, *RD, pi, putar=.35); wajah_ratih(r); selesai(r, t); kam(c, t, d, (1.45, .75, 1.55), (-.55, 3.75, 1.05), (-.12, .22, 0))
    return u
def _hadap(t, e, r, jarak=.56):
    """Ratih sejengkal di depan wajah Dinda, dua-duanya terus mengalun."""
    nari(e, t + .5, -1.02, 4.12, 0, kuat=.42, putar=0, lemas=.35, tangan=''); nari(r, t + .5, -1.02, 4.12 - jarak, pi, kuat=.55, putar=0, condong=13, tangan='')
    for k, g in (('l', -1), ('r', 1)): b = titik(r, 'upperarm_' + k, False); w = .03 * sin(t * 2.3 + g); tgn(r, k, b + Vector((g * (.36 + w), -.08, -.10 + w + .10 * (k == 'l'))), (g * .5, -.05, .86), (g * .8, .1, -.5), siku=(g * .8, -.3, -.6)); DS.lentik(r, k, .9 * (k == 'r'))
    r.pegang_ = {'r': 1, 'l': 0}
    for k, g in (('l', 1), ('r', -1)): b = titik(e, 'upperarm_' + k, False); tgn(e, k, b + Vector((g * (.10 + .02 * sin(t * 2.6)), .02, -.36 + .02 * sin(t * 2.6 + g))), (g * .4, -.3, -.8), (-g, 0, 0), siku=(g * .8, .5, -.3)); DS.lentik(e, k, .3); e.pegang_ = {}
    hr, he = kepala_(r, 0), kepala_(e, 0); r.kepala(z=0, x=4, y=9 * sin(t * 1.9)); e.kepala(z=0, x=-7); r.r.location.x += (he.x - hr.x) * .8; hr, he = kepala_(r, 0), kepala_(e, 0); r.r.location.y += he.y - hr.y - .245; upd()
def s09a():
    S = Sanggar(); e, r = dinda(), ratih(); isi((-.1, 3.0, 1.9), (-1.0, 3.85, 1.35), 7, KG, .4); isi((-.2, 4.9, 1.7), (-1.0, 3.85, 1.35), 8, BH, .4); c = Cam(56)
    def u(t, d): S.G.main(t, .60); _hadap(t, e, r); e.ekspresi(takut=.65, kaget=.45, kedip=0); wajah_ratih(r); selesai(e, t, 0); selesai(r, t, 0); kam(c, t, d, (.62, 3.62, 1.42), (-1.02, 3.86, 1.35), (-.10, .02, 0), .003)
    return u
def s09b():
    S = Sanggar(); e, r = dinda(), ratih(); isi((-.1, 3.7, 1.8), (-1.0, 4.1, 1.35), 5, KG, .35); isi((-1.8, 3.6, 1.6), (-1.0, 4.1, 1.35), 5, BH, .4); c = Cam(50)
    def u(t, d): S.G.main(t, .60); _hadap(t + 2, e, r, .60); lirik(e, .0010 * sin(t * 1.2), 0); e.ekspresi(takut=.7, kaget=.45, sedih=.3, kedip=0); wajah_ratih(r); selesai(e, t, 0); selesai(r, t, 0); kam(c, t, d, (.30, 3.22, 1.46), (-.98, 4.02, 1.35), (-.04, .10, -.01), .003)
    return u
# ---------- s10-s12 dipegangi
def s10a():
    S = Sanggar(); m = lastri(); DS_k = S1.keringat(m); isi((-1.0, 1.5, 1.9), (-.3, 3.0, 1.3), 15, KG, .4); isi((1.1, 2.2, 1.7), (-.3, 3.0, 1.3), 6, BH, .4); c = Cam(42)
    def u(t, d): S.G.main(t, .60); nari(m, t + 1.0, -.35, 3.0, -.30, tempo=1.1, putar=.5); tatap(m, (-1.02, 4.1, 1.2), .30); ucap_tokoh(m, 'MBAH LASTRI', 's10a', t, marah=.5, takut=.2, teriak=.12); selesai(m, t); kam(c, t, d, (-.95, 1.20, 1.36), (-.32, 3.0, 1.12), (.05, .10, 0), .006)
    return u
def s10b():
    S = Sanggar(); A = rombongan(('dinda', 'ayu', 'lastri')); r = ratih(); isi((.5, 2.0, 2.0), (-.6, 3.7, 1.0), 19, KG, .8); isi((-2.8, 2.6, 2.0), (-1, 3.7, 1.0), 12, BH, .7); c = Cam(33)
    def u(t, d):
        S.G.main(t, .60); m = A['lastri']; nari(m, t + 2.2, .55, 2.75, -.75, tempo=1.1, putar=.4); ucap_tokoh(m, 'MBAH LASTRI', 's10b', t, marah=.5, teriak=.1); selesai(m, t); e = A['dinda']; g = .5 + .5 * sin(t * 7); nari(e, t + .5, -1.02, 4.12, 0, kuat=.3, putar=0, lemas=.9 + .2 * g); e.ekspresi(sedih=.6, takut=.6, kedip=.3); selesai(e, t); nari(r, t + .5, -1.02, 3.30, pi, putar=.2); wajah_ratih(r); selesai(r, t); a = A['ayu']; q = ease((t - .5) / 1.0); nari(a, t + .4, jalur=lambda p: (.10 - .55 * ease((p - .9) / 1.0), 4.35, -.2), putar=.2, kuat=.8, tangan='l' if q > .02 else 'lr')
        if q > .02: b = titik(e, 'upperarm_l', False); w = titik(a, 'upperarm_r', False); tgn(a, 'r', w.lerp(b + Vector((.05, .02, -.04)), .35 + .65 * q) - UP * .20 * (1 - q), (-.9, -.2, -.1), (-.2, .2, -1), siku=(-.1, .8, -.7))
        a.ekspresi(takut=.5, kaget=.3); selesai(a, t); kam(c, t, d, (1.50, .95, 1.50), (-.42, 3.70, 1.02), (-.08, .15, 0), .006)
    return u
def _rangkul(A, t, y=4.1, lemas=.4):
    """Ayu di kiri badan Dinda, Bagas di kanannya; bertiga mengayun dengan irama yang sama."""
    e, a, b = A['dinda'], A['ayu'], A['bagas']; k = dict(kuat=.45, putar=0, geser=.06); nari(e, t, 0, y, 0, lemas=.8, tangan='', **k); nari(a, t, .47, y + .05, 0, lemas=lemas * .6, tangan='l', **k); nari(b, t, -.50, y + .05, 0, lemas=lemas, tangan='r', **k); p = titik(e, 'spine_02', False); s_ = titik(e, 'spine_03', False); sh = {q: titik(e, 'upperarm_' + q, False) for q in 'lr'}
    tgn(a, 'r', p + Vector((-.055, .150, .02)), (-1, -.05, .05), (0, -1, 0), siku=(.2, 1, -.6)); tgn(b, 'l', s_ + Vector((.06, .165, .03)), (1, -.05, .05), (0, -1, 0), siku=(-.2, 1, -.5))
    for q, g in (('l', 1), ('r', -1)): tgn(e, q, sh[q] + Vector((g * .02, -.14, -.34)), (-g * .5, -.7, -.3), (-g * .5, .2, -.8), siku=(g * .8, .2, -.6)); e.pegang_ = {}
    e.kepala(z=8 * sin(t * .9), x=16, y=10)
def s11a():
    S = Sanggar(); A = rombongan(('dinda', 'ayu', 'bagas')); r = ratih(); isi((-1.0, 1.4, 2.4), (0, 4.0, 1.0), 30, KG, 1.0); isi((2.2, 2.2, 2.2), (0, 4, 1), 14, BH, .8); c = Cam(33)
    def u(t, d): S.G.main(t, .60); _rangkul(A, t + .4); [n.ekspresi(takut=.45, sedih=.3 * (k == 'dinda'), kedip=kd(t, i)) for i, (k, n) in enumerate(A.items())]; [selesai(n, t) for n in A.values()]; nari(r, t + .4, -1.75, 5.05, -.4, putar=.4); wajah_ratih(r); selesai(r, t); kam(c, t, d, (.42, .75, 1.50), (-.12, 4.1, 1.02), (-.06, .20, 0))
    return u
def s11b():
    S = Sanggar(); e, b = dinda(), bagas(); isi((-.9, 3.0, 1.6), (-.2, 4.1, 1.15), 5, KG, .35); isi((.6, 3.1, 1.5), (-.2, 4.1, 1.1), 5, BH, .35); c = Cam(56)
    def u(t, d):
        S.G.main(t, .60); k = dict(kuat=.45, putar=0, geser=.06); nari(e, t + 2.4, 0, 4.1, 0, lemas=.7, tangan='l', **k); nari(b, t + 2.4, -.56, 4.12, .35, lemas=.3, tangan='', **k); sr, bl = titik(e, 'upperarm_r', False), titik(b, 'upperarm_l', False); tgn(e, 'r', sr + Vector((-.06, -.15, -.33)), (.2, -.8, -.4), (.6, .2, -.7), siku=(-.8, .3, -.6)); upd(); el = titik(e, 'lowerarm_r', False); p = sr.lerp(el, .62) + Vector((-.045, -.022, .0)); w_ = .010 * sin(t * 5); tgn(b, 'l', p + Vector((0, 0, w_)), (.55, -.72, .30), (.80, .55, -.10), siku=(-.2, .3, -1)); b.jari('l', 50, 34); tgn(b, 'r', titik(b, 'upperarm_r', False) + Vector((-.10, -.20, -.30)), (.4, -.8, .2), (.3, -.2, -.9), siku=(-.8, .3, -.6)); selesai(e, t, 0); selesai(b, t, 0); kam(c, t, d, (-.72, 2.80, 1.28), (-.22, 4.02, 1.08), (.03, .08, 0), .003)
    return u
def s12a():
    S = Sanggar(); A = rombongan(('dinda', 'ayu', 'bagas')); isi((-.8, 2.6, .9), (0, 4, .1), 9, KG, .5); isi((1.0, 2.8, .8), (0, 4, .1), 7, BH, .5); c = Cam(46); [noda_kaki(n) for n in A.values()]
    def u(t, d): S.G.main(t, .60); _rangkul(A, t * 1.2 + 3.0); [selesai(n, t) for n in A.values()]; kam(c, t, d, (-.50, 2.05, .24), (0, 4.0, .22), (.10, .05, 0), .003)
    return u
def noda_kaki(n): DS._sela(n.o['kulit'], (.075, .055, .038), lambda q, v: q.m('MULTIPLY', q.m('LESS_THAN', q.xyz(v)[2], .055), .62))
def s12b():
    S = Sanggar(); A = rombongan(('dinda', 'ayu', 'bagas')); S1.keringat(A['bagas']); isi((-.9, 2.8, 1.9), (-.4, 4.1, 1.4), 8, KG, .4); isi((.9, 2.9, 1.7), (0, 4.1, 1.3), 7, BH, .4); c = Cam(42)
    def u(t, d):
        S.G.main(t, .60); _rangkul(A, t + 1.0, lemas=.7); b = A['bagas']; q = ease((t - .2) / 1.1) * (1 - ease((t - 1.75) / .16)); b.kepala(x=4 + 30 * q - 8 * (1 - ease((t - 2.1) / .4)) * (t > 1.75), y=-10 * q); b.ekspresi(kedip=q if t < 1.75 else 0, kaget=.4 * (1 - ease((t - 2.2) / .5)) * (t > 1.75), sedih=.25); A['dinda'].ekspresi(sedih=.5, kedip=.7); A['ayu'].ekspresi(sedih=.3, takut=.3, kedip=kd(t, 2)); [selesai(n, t) for n in A.values()]; kam(c, t, d, (-.95, 1.75, 1.50), (-.30, 4.1, 1.24), (.05, .10, 0))
    return u
# ---------- s13-s15 pagi
def s13a():
    S = Sanggar(hari='pagi', lampu=.35, isian=.8); r = ratih(); A = rombongan(('ayu', 'dinda')); isi((2.2, .4, 3.0), (-.6, 5.2, .8), 95, (.50, .72, 1.0), 1.6); c = Cam(29); T = max(2.4, DUR('s13a') * .9)
    def u(t, d): S.G.main(t, .60 + .0 * t, kuat=1 - .8 * ease(t / d)); f = lambda q: ease(max(0, min(1, q / T))); nari(r, t, jalur=lambda q: (.55 - 2.78 * f(q), 4.7 + 1.35 * f(q), -.25), tempo=1.0, putar=.3, langkah=.42); wajah_ratih(r); r.r.location.z -= 9 * (t > T); selesai(r, t); menari(A, t + .2, muka_=False, ayu=(1.62, 3.5), dinda=(1.12, 2.55)); kam(c, t, d, (.75, .15, 1.62), (-.10, 4.9, 1.08), (-.05, .25, 0))
    return u
def s14a():
    S = Sanggar(hari='pagi', lampu=.3, isian=.8); m = lastri(); S1.keringat(m); isi((-.9, 2.0, 1.7), (-.35, 3.0, 1.35), 6, PG, .4); isi((.9, 2.2, 1.7), (-.35, 3.0, 1.35), 3, KG, .4); c = Cam(54)
    def u(t, d): S.G.diam(t); nari(m, t + .6, -.35, 3.0, .15, kuat=.6, putar=.3); q = ease((t - .7) / .35); m.kepala(z=-18 * q, x=-3, y=6 * q); lirik(m, -.0012 * q, 0); m.ekspresi(kedip=1 - q, sedih=.2, takut=.1 * q); selesai(m, t, 0); h = kepala_(m, .0); x, z = shake(t, .003); c.at((h.x + .70 + x, h.y - 1.22, h.z + .04 + z), (h.x, h.y, h.z - .05))
    return u
def s14b():
    S = Sanggar(hari='pagi', lampu=.3, isian=.8); m = lastri(); isi((-1.4, 1.6, 2.1), (-.3, 3.1, .8), 18, PG, .8); c = Cam(33)
    def u(t, d):
        S.G.diam(t); q = max(0, min(1, (t - .55) / .85)); q = q * q * (3 - 2 * q); w = ease((t - 1.35) / .7)
        if q <= 0: nari(m, .6 + min(t, .55), -.35, 3.0, .15, kuat=.6 * (1 - ease(t / .55) * .6), putar=.3, lemas=.6 * ease(t / .55))
        else: sikap(m, 'berdiri', t, di=(-.35, 3.0), rz=.35, lanjut=('berlutut', q, dict())); [m.putar(s_, a * w) for s_, a in (('spine_01', 16), ('spine_02', 20), ('spine_03', 14))]; upd()
        if q > .3: [tgn(m, k, Vector((-.35 + g * .20 + .10, 2.60, .035 + .55 * (1 - ease((q - .3) / .7)))), (g * .25, -1, -.05), (0, 0, -1), siku=(g * .8, .3, .3)) for k, g in (('l', 1), ('r', -1))]
        m.kepala(x=14 * w + 6, z=0); m.ekspresi(sedih=.5, kedip=.6 * w); m.rambut(t, .1); kam(c, t, d, (.72, .75, 1.10), (-.28, 2.95, .62), (-.05, .10, -.08), .005)
    return u
LS, AY = (-.35, 3.05), (.42, 2.62)
def duduk_lastri(m, t, x=LS[0], y=LS[1], rz=.55):
    """Mbah Lastri bersimpuh di lantai, dua tangan memijat pergelangan kaki kanan."""
    sikap(m, 'berlutut', t, di=(x, y), rz=rz); [m.putar(s_, a) for s_, a in (('spine_01', 16), ('spine_02', 16), ('spine_03', 10))]; upd(); k = titik(m, 'calf_l', False).lerp(titik(m, 'foot_l', False), .55); z = .025 * sin(t * 3.2); [tgn(m, q, k + arah(m, (g * .055, -.05, .035 + z * g)), arah(m, (-g * .35, -.4, -.8)), arah(m, (-g, .3, 0)), siku=arah(m, (g * .7, .5, .2))) for q, g in (('l', 1), ('r', -1))]; [m.jari(q, 30, 16) for q in 'lr']
def s15a():
    S = Sanggar(hari='pagi', lampu=.5, isian=.9, tanpa=()); m, a = lastri(), ayu(); isi((-.9, 1.7, 1.7), (.4, 2.7, .9), 5, PG, .5); isi((1.7, 1.9, 1.7), (.3, 2.7, .9), 5, KG, .5); isi((-.5, 3.3, 1.9), (.5, 2.3, .9), 11, PG, .5); c = Cam(40); AY_ = (.55, 2.25)
    def u(t, d): S.G.diam(t); duduk_lastri(m, t, -.35, 3.15, .75); m.rambut(t, 0); sikap(a, 'berlutut', t, di=AY_, rz=yaw((*AY_, 0), (-.35, 3.15, 0))); tatap(a, tuple(kepala_(m, .05)), .85); ucap(a, 's15a', t, sedih=.3, kaget=.12); a.sl.ikut(t, {}); a.rambut(t, 0); kam(c, t, d, (-1.12, 3.95, 1.40), (.40, 2.32, .82), (.05, -.06, 0))
    return u
def s15b():
    S = Sanggar(hari='pagi', lampu=.25, isian=.8); m = lastri(); isi((.5, 1.9, 1.5), (-.35, 3.0, .8), 6, PG, .4); isi((-1.3, 2.1, 1.4), (-.35, 3.0, .8), 4, KG, .4); c = Cam(48)
    def u(t, d): S.G.diam(t); duduk_lastri(m, t); tatap(m, (.55, 2.2, .95), .35 + .35 * ease((t - .4) / .8)); ucap_tokoh(m, 'MBAH LASTRI', 's15b', t, sedih=.40); m.rambut(t, 0); h = kepala_(m, 0); x, z = shake(t, .003); c.at((h.x + .78 + x, h.y - 1.45, h.z + .02 + z), (h.x + .02, h.y, h.z - .14))
    return u
def s15c():
    S = Sanggar(hari='pagi', lampu=.5, isian=.9, tanpa=()); m, a = lastri(), ayu(); isi((-.4, 1.8, 1.6), (.5, 2.3, 1.0), 6, PG, .4); isi((1.6, 2.0, 1.5), (.5, 2.3, 1.0), 4, KG, .4); isi((-.6, 3.2, 1.7), (.5, 2.3, 1.0), 9, PG, .45); c = Cam(56); AY_ = (.55, 2.25)
    def u(t, d): S.G.diam(t); duduk_lastri(m, t, -.35, 3.15, .75); ucap_tokoh(m, 'MBAH LASTRI', 's15c', t, sedih=.4); m.rambut(t, 0); sikap(a, 'berlutut', t, di=AY_, rz=yaw((*AY_, 0), (-.35, 3.15, 0))); q = ease((t - .3) / .6); tatap(a, tuple(kepala_(m, -.05 - .25 * q)), .85); a.ekspresi(sedih=.45 * q, kaget=.25 * (1 - q), kedip=kd(t, 1)); a.sl.ikut(t, {}); a.rambut(t, 0); h = kepala_(a, 0); x, z = shake(t, .003); c.at((h.x - .62 + x, h.y + 1.28, h.z + .16 + z), (h.x, h.y, h.z + .01))
    return u
# ---------- s16 desa
def s16a():
    H = DS.Lembah(); isi((0, 1.0, 2.4), (0, 6, .4), 24, BH, 1.4); c = Cam(56)
    def u(t, d): H.angin(t, .8); [H.lampu(i, 1 if (t * 3 + i) % 7 > .3 else .7) for i in range(17)]; kam(c, t, d, (.35, .4, 3.5), (-.9, 50, -10.0), (-.05, .55, .06), .006)
    return u
def s16b():
    H = DS.Lembah(); r = siluet_ratih(); isi((-1.5, 6.6, 2.6), (.4, 4.9, 1.2), 20, BU, .7); c = Cam(33)
    def u(t, d): H.angin(t, .8); nari(r, t, .52, 5.0, pi, putar=.5); selesai(r, t, .5); q = ease((t - .8) / .4); [H.lampu(i, 1 - q * (i in (3, 8, 12))) for i in range(17)]; kam(c, t, d, (-.25, 1.9, .98), (.22, 5.0, .92), (.05, .22, .02), .006)
    return u
# ---------- s17 kamar Mbah Lastri
def _ranjang(t, m, K): sikap(m, 'tidur', t * .3, kasur=K.ks); upd()
def _bengkak(m):
    """Pergelangan kaki kanan bengkak: hanya bentuk, tanpa luka."""
    o = m.o['kulit']; v = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); c = np.array(m.r.data.bones['foot_r'].head_local) + [0, 0, .008]; d = v - c; w = np.exp(-(np.linalg.norm(d, axis=1) / .055) ** 2); D_ = d * [1, 1, .2]; N_ = D_ / (np.linalg.norm(D_, axis=1)[:, None] + 1e-6); v2 = v + N_ * (w * .015)[:, None]; dv = (v2 - v).astype(np.float32)
    if o.data.shape_keys:
        for k in o.data.shape_keys.key_blocks: a = np.empty(len(v) * 3, np.float32); k.data.foreach_get('co', a); k.data.foreach_set('co', (a.reshape(-1, 3) + dv).ravel())
    else: o.data.vertices.foreach_set('co', v2.astype(np.float32).ravel())
    o.data.update()
def s17a():
    K = KamarT(lastri_=True, hari='siang', tanpa=('depan', 'kiri')); m, a = lastri(), ayu(); _ranjang(0, m, K); S_ = Selimut_([m], .24, 1.32, 1.45, 2.60, .44, (.13, .10, .07), (.26, .20, .13)); isi((-.6, 1.6, 1.9), (.7, 2.9, .7), 9, PG, .6); c = Cam(27); AP = (-.02, 1.90)
    def u(t, d): _ranjang(t, m, K); m.kepala(z=38, x=0); ucap_tokoh(m, 'MBAH LASTRI', 's17a', t, sedih=.35); m.rambut(t, 0); sikap(a, 'berlutut', t, di=AP, rz=yaw((*AP, 0), (.75, 2.95, 0))); tatap(a, (.78, 3.0, .60), .7); a.ekspresi(sedih=.3, kedip=kd(t)); juntai(a, t, 0); kam(c, t, d, (-1.50, 2.62, 1.40), (.62, 2.52, .62), (.06, .08, -.02))
    return u
def s17b():
    K = KamarT(lastri_=True, hari='siang', tanpa=('depan', 'kiri')); m = lastri(); _bengkak(m); _ranjang(0, m, K); S_ = Selimut_([m], .24, 1.32, 2.12, 2.60, .44, (.13, .10, .07), (.26, .20, .13)); isi((.0, .9, 1.4), (.75, 1.6, .5), 6, PG, .5); c = Cam(46)
    def u(t, d): _ranjang(t, m, K); g = .5 + .5 * sin(t * 1.6); m.putar('foot_r', 6 * g, 0, 0); m.kepala(z=20, x=10); ucap_tokoh(m, 'MBAH LASTRI', 's17b', t, sedih=.45); m.rambut(t, 0); kam(c, t, d, (.12, .28, 1.12), (.72, 1.72, .50), (.04, .10, -.02), .003)
    return u
# ---------- s18-s20 siang, jalan keluar
def s18a():
    J = Jalan_('siang'); b, a = bagas((.40, 4.6, 0), 0), ayu((-.42, 4.4, 0), 0, False); J.m.e.location.y = 1.6; isi((1.4, 3.0, 2.2), (.4, 4.6, 1.5), 16, PG, .8); c = Cam(52); r = yaw((.40, 4.6, 0), (-.42, 4.25, 0))
    def u(t, d): J.angin(t, 1); siap(b, t * .8, .40, 4.6, r + .35); tatap(b, (-.42, 4.25, 1.48), .85); ucap_tokoh(b, 'BAGAS', 's18a', t, takut=.40, kaget=.15); w = titik(b, 'upperarm_r', False); q = sin(t * 4); tgn(b, 'r', w + Vector((-.20, -.22, -.24 + .03 * q)), (-.5, -.7, .3), (.1, .1, 1), siku=(-.6, .5, -.8)); b.rambut(t, .3); siap(a, t * .5, -.42, 4.25, yaw((-.42, 4.25, 0), (.40, 4.6, 0))); juntai(a, t, .3); h = kepala_(b, 0); x, z = shake(t, .006); c.at((h.x - .80 + x, h.y - 1.45, h.z + .02 + z), (h.x - .02, h.y, h.z - .08))
    return u
def s18b():
    J = Jalan_('siang'); J.m.e.location.y = 2.0; A = [bagas((.9, 4.9, 0), pi), ayu((.15, 5.1, 0), pi, False)]; isi((-2.5, 2.0, 3.6), (0, 7, 1), 60, PG, 1.6); c = Cam(26)
    def u(t, d): J.angin(t, 1); [(siap(n, t * .5 + i, x, y, pi + o), n.kepala(x=-8, z=6 * sin(t + i)), juntai(n, t, .3)) for i, (n, x, y, o) in enumerate(zip(A, (-1.05, -1.60), (4.5, 5.0), (-.2, .1)))]; kam(c, t, d, (-2.1, -2.6, 2.35), (.35, 6.8, 1.15), (.12, .30, .02), .005)
    return u
def _layar():
    f = _D + '/hp_nosinyal.png'
    if not os.path.exists(f):
        from PIL import Image, ImageDraw, ImageFont
        w, h = 540, 1110; im = Image.new('RGB', (w, h), (22, 30, 42)); d = ImageDraw.Draw(im); F = lambda s: ImageFont.truetype(_B + '/cepat/fonts/Poppins-Bold.ttf', s); [d.rectangle((0, y, w, y + 6), fill=(22 + y // 40, 34 + y // 34, 52 + y // 24)) for y in range(0, h, 6)]; d.text((w / 2, 250), '13.12', font=F(150), fill=(235, 238, 242), anchor='mm'); [d.rectangle((400 + i * 22, 52 - i * 9 + 27, 414 + i * 22, 79), outline=(210, 215, 222), width=3) for i in range(4)]; d.line((392, 34, 492, 88), fill=(240, 70, 60), width=7); d.rounded_rectangle((44, 470, w - 44, 690), 34, fill=(226, 230, 236)); d.text((w / 2, 545), 'Tidak ada', font=F(62), fill=(170, 30, 28), anchor='mm'); d.text((w / 2, 622), 'sinyal', font=F(62), fill=(170, 30, 28), anchor='mm'); im.save(f)
    return f
def _jalan_hutan(hari='siang', seed=6): return TP.hutan(seed=seed, hari=hari)
def s19a():
    L = _jalan_hutan(); x0 = L.jalur(1.0); n = ayu((x0, .9, 0), pi, False); h = P.hp(gambar=_layar()); isi((x0 - 1.2, .2, 2.4), (x0, .9, 1.3), 12, PG, .7); c = Cam(40)
    def u(t, d): L.angin(t); sikap(n, 'memegang hp', t, hp=h, di=(x0, .9), rz=pi, tinggi=.16); q = ease((t - .6) / .6); juntai(n, t, .3); kam(c, t, d, (x0 + .34, .34, 1.68), (x0 + .03, 1.32, 1.24), (-.04, .06, 0), .005)
    return u
def s19b():
    L = _jalan_hutan(); x0 = L.jalur(1.0); n = ayu((x0 + .1, 1.0, 0), pi, False); isi((x0 + 1.4, 0, 2.6), (x0, 1.2, 1.2), 14, PG, .8); c = Cam(30)
    def u(t, d): L.angin(t); siap(n, t * .4, x0 + .30, 1.3, pi - .05); n.kepala(z=5 * sin(t * 1.2), x=-3); juntai(n, t, .35); kam(c, t, d, (x0 - .30, -1.55, 1.62), (L.jalur(9) - .05, 9, 1.25), (0, .25, 0), .005)
    return u
def s19c():
    L = _jalan_hutan(); isi((0, 1.0, 3.0), (0, 5, .4), 26, PG, 1.4); c = Cam(27)
    def u(t, d): L.angin(t, 1.3); y = .5 + .9 * ease(t / d); a, b = shake(t, .010); c.at((L.jalur(y) + a, y, 1.35 + b + .015 * sin(t * 6)), (L.jalur(10), 11, 1.35))
    return u
def s20a():
    S = Sanggar(hari='pagi', lampu=.6); S.G.diam(); n = ayu(); isi((1.0, 1.0, 2.0), (.1, 2.9, 1.2), 14, PG, .7); c = Cam(40)
    def u(t, d): S.G.goyang(t); siap(n, t * .4, .10, 2.9, -.35); n.kepala(x=16 - 10 * ease((t - .8) / .7), z=10); n.ekspresi(sedih=.35, takut=.25, kedip=kd(t)); q = ease((t - .3) / .8); tgn(n, 'r', titik(n, 'pelvis', False) + arah(n, (.02, -.20, .06)), arah(n, (.8, -.3, -.2)), arah(n, (0, 1, .1)), siku=arah(n, (-.8, .2, -.6))); n.jari('r', 34, 20); juntai(n, t, .05); kam(c, t, d, (-.75, .60, 1.36), (.08, 2.95, 1.10), (.06, .12, 0))
    return u
def s20b():
    S = Sanggar(hari='pagi', lampu=.9); S.G.diam(); kn = Kain((.52, .33, .030), 'gletak', 54, 11, .022); isi((-.8, 2.0, 2.2), (0, 3.4, 0), 18, KG, .8); c = Cam(36)
    def u(t, d): S.G.goyang(t); kn.set([(-.42, 3.10, .02), (-.22, 3.34, .05), (.04, 3.20, .035), (.02, 3.46, .06), (-.14, 3.52, .04), (.22, 3.66, .045), (.46, 3.44, .02)], [(.5, .8, .15), (.8, -.4, .3), (.2, .9, .2), (.9, .2, .3), (.3, .9, .2), (.7, -.6, .2), (.4, .9, .1)], .20, 0); kam(c, t, d, (-.25, 1.10, 1.62), (.02, 3.62, .30), (.04, .22, -.08), .003)
    return u
def s20c():
    L = _jalan_hutan('sore', 6); L2 = isi((0, .6, 2.8), (0, 5, .4), 20, BU, 1.4); c = Cam(28)
    def u(t, d): L.angin(t, 1.2); y = -.2 + .7 * ease(t / d); a, b = shake(t, .006); c.at((L.jalur(y) + a, y, 1.45 + b), (L.jalur(10), 11, 1.25))
    return u
# ---------- sampul
def s90c():
    S = Sanggar(); e, r = dinda(), ratih(); isi((-.1, 3.0, 1.9), (-1.0, 3.85, 1.35), 10, KG, .4); isi((-.2, 4.9, 1.7), (-1.0, 3.85, 1.35), 10, BH, .4); c = Cam(52)
    def u(t, d): S.G.main(.3); _hadap(.35, e, r, .60); r.kepala(z=-14, x=3, y=6); e.kepala(z=8, x=-8); e.ekspresi(takut=.8, kaget=.6); wajah_ratih(r); selesai(e, 0, 0); selesai(r, 0, 0); c.at((.72, 3.42, 1.44), (-1.02, 3.90, 1.42))
    return u
SHOTS = {n: f for n, f in list(globals().items()) if n[:1] == 's' and n[1:3].isdigit() and callable(f) and getattr(f, '__module__', '') == __name__}
