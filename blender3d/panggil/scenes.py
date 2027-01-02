"""Jangan Menoleh: bapak pulang tahlilan dipanggil suara istrinya. 17 shot."""
import os, sys, math, random, importlib.util
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, B)
import kit, bpy, numpy as np
from kit import *
from mathutils import Vector
_s = importlib.util.spec_from_file_location('pn', os.path.join(B, 'penumpang', 'scenes.py')); pn = importlib.util.module_from_spec(_s); _s.loader.exec_module(pn)
Cam, shake, kedip, waktu, Jalan, BLUE, WARM = pn.Cam, pn.shake, pn.kedip, pn.waktu, pn.Jalan, pn.BLUE, pn.WARM
sin, cos, pi = math.sin, math.cos, math.pi

def wajah(h, kl, kumis=True, kaget=0):
    organic([('c', (0, .01, -.17), (0, 0, -.06), .050, .050), ('s', (0, -.005, .01), (.073, .092, .105)), ('c', (0, -.055, -.075), (0, -.035, -.05), .032, .045), ('c', (0, -.094, .012), (0, -.112, -.018), .009, .014), ('c', (-.034, -.078, .036), (.034, -.078, .036), .013, .013), ('c', (-.040, -.066, -.02), (.040, -.066, -.02), .020, .020), ('c', (-.016, -.092, -.048), (.016, -.092, -.048), .009, .009), ('s', (.074, .005, 0), (.011, .02, .03)), ('s', (-.074, .005, 0), (.011, .02, .03))], .0045, kl, h, 4)
    pt = mat('mata_orang', (.62, .60, .56), .15, coat=1); ir = mat('iris_orang', (.012, .006, .004), .1); rb = mat('rambut_orang', (.010, .009, .008), .6)
    for q in (-1, 1): ball((.030 * q, -.083, .012), (.0125, .0085, .0075 + .003 * kaget), pt, h, 3); ball((.030 * q, -.0912, .012), (.0052, .002, .0052), ir, h, 3); tube([(.014 * q, -.094, .033 + .004 * kaget), (.032 * q, -.092, .038 + .006 * kaget), (.050 * q, -.078, .031)], .0036, rb, h, 8, [1, 1, .4])
    if kumis: organic([('c', (0, -.106, -.035), (.024, -.096, -.041), .006, .004), ('c', (0, -.106, -.035), (-.024, -.096, -.041), .006, .004)], .002, rb, h, 2)
    if kaget: ball((0, -.098, -.052), (.012, .005, .013 * kaget), mat('mulut', (.03, .006, .005), .5), h, 3)

class Bapak:
    """Bapak berbaju koko, bersarung, berpeci; menghadap -Y sebelum diputar."""
    def __init__(s, loc, rz=pi, senter=True, kaget=0):
        s.e = empty('bapak', loc); s.e.rotation_euler.z = rz; kl = mat('kulit_bapak', (.27, .155, .10), .5, sss=.1, bump=.15, bscale=140); bj = mat('koko', (.20, .25, .27), .85, color2=(.13, .17, .19), nscale=7, bump=.45, bscale=22); sr = mat('sarung_bapak', (.085, .022, .028), .85, color2=(.022, .028, .050), nscale=11, stretch=(1, 1, .25), bump=.3, bscale=60); sd = mat('sandal', (.05, .035, .025), .7)
        s.b = empty('badan_atas', (0, 0, .92), s.e)
        organic([('c', (0, .005, .0), (0, .012, .30), .150, .158), ('c', (-.125, .01, .385), (.125, .01, .385), .078, .078), ('c', (0, .01, .42), (0, 0, .485), .066, .058)], .012, bj, s.b, 6)
        s.h = empty('kepala', (0, -.022, .635), s.b); wajah(s.h, kl, False, kaget * .7); organic([('c', (0, .008, .052), (0, .012, .092), .083, .076)], .006, mat('peci', (.012, .012, .015), .75, bump=.2, bscale=300), s.h, 3)
        s.a = []
        for q in (-1, 1):
            p = empty('lengan', (.185 * q, 0, .405), s.b); s.a.append(p); organic([('c', (0, 0, 0), (.02 * q, .02, -.25), .062, .052), ('c', (.02 * q, .02, -.25), (.01 * q, -.05, -.45), .052, .050)], .009, bj, p, 5); organic([('c', (.01 * q, -.05, -.45), (.005 * q, -.065, -.53), .026, .036), ('c', (.005 * q, -.065, -.53), (-.01 * q, -.09, -.60), .030, .022)], .006, kl, p, 3)
        s.f = []
        for q in (-1, 1):
            f = empty('kaki', (.085 * q, 0, 0), s.e); s.f.append(f); organic([('c', (0, .02, .07), (0, .02, .20), .038, .042), ('c', (0, .03, .045), (0, -.12, .032), .038, .034), ('c', (-.018, -.12, .032), (.02, -.12, .032), .02, .018)], .007, kl, f, 3); box((0, -.045, .012), (.095, .27, .024), sd, f, .012); tube([(-.045, -.07, .02), (0, -.09, .078), (.045, -.07, .02)], .008, sd, f)
        s.fy = [0, 0]; s.sr = lathe('sarung', lambda S, T: s._sr(S, T), 90, 40, sr, s.e, .004); s.L = None
        if senter:
            g = empty('senter', (.0, -.085, -.565), s.a[1]); g.rotation_euler.x = 0; k = mat('besi_senter', (.35, .35, .36), .3, metal=1); tube([(0, .03, .06), (0, -.0, -.09)], .017, k, g); tube([(0, 0, -.085), (0, -.005, -.125)], .026, k, g); s.lens = mat('lensa', (1, .9, .7), .2, emit=(1, .82, .5), power=14); ball((0, -.005, -.127), (.022, .022, .006), s.lens, g, 3)
            s.L = light('SPOT', (0, -.006, -.15), 420, (1, .80, .50), .02, g, target=(0, -.02, -2), angle=44, blend=.6)
    def _sr(s, S, T):
        c, d = np.cos(T), np.sin(T); rx = np.interp(S, [0, .2, 1], [.140, .165, .205]); ry = np.interp(S, [0, .2, 1], [.125, .150, .165]); w = S ** 1.4; fy = np.where(c > 0, s.fy[1], s.fy[0]) * np.clip(np.abs(c) * 1.6, 0, 1)
        k = 1 + .05 * S * np.sin(7 * T + 1) + .03 * S * np.sin(13 * T + S * 3); return np.stack([rx * k * c, ry * k * d + .72 * w * fy, .96 - .78 * S + .02 * S * np.sin(3 * T)], -1).reshape(-1, 3)
    def langkah(s, jarak, A=.24, ayun=.40, condong=.0, angkat=.07):
        """jarak = meter yang sudah ditempuh."""
        ph = jarak / (A * 4) * 2 * pi
        for i, f in enumerate(s.f): q = ph + i * pi; s.fy[i] = -A * sin(q); f.location.y = s.fy[i]; f.location.z = angkat * max(0, cos(q)); f.rotation_euler.x = .45 * max(0, -sin(q)) * (A > .02)
        s.b.location.z = .92 + .022 * abs(cos(ph)) * min(1, A * 5); s.b.rotation_euler = (condong, 0, .07 * sin(ph) * min(1, A * 5)); lathe_update(s.sr.data, s._sr, 90, 40)
        s.a[0].rotation_euler.x = ayun * sin(ph + pi) * -1 if ayun else 0; s.a[1].rotation_euler.x = -.95 + .10 * sin(ph) if s.L else ayun * sin(ph)
    def nyala(s, k): s.L.data.energy = 420 * k; next(n for n in s.lens.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Emission Strength'].default_value = 14 * k

def lompat(p, t, x, y, per=.62, T=.22):
    """Pocong melompat; kembalikan fase 0..1."""
    f = (t / per) % 1; u = max(0, (f - .25) / .75); z = T * 4 * u * (1 - u); sq = .05 * math.exp(-(f / .10) ** 2); p.root.location = (x, y, z); p.root.scale = (1 + sq, 1 + sq, 1 - sq); p.update(t, .04 * sin(t * 5)); return f

class Rumah:
    """Rumah kampung menghadap -Y, pintu di x=0."""
    def __init__(s, y, buka=0):
        tb = mat('tembok_r', (.20, .21, .18), .85, color2=(.10, .10, .08), nscale=1.8, bump=.3, bscale=20); ky = mat('kayu_pintu', (.13, .06, .025), .55, color2=(.07, .03, .014), nscale=5, stretch=(1, 1, .12), bump=.3); lt = mat('ubin', (.16, .10, .07), .35, color2=(.09, .06, .045), nscale=4); gt = mat('genteng', (.10, .035, .02), .8, bump=.5, bscale=25); jd = mat('jendela', (.2, .1, .03), .5, emit=(1, .5, .16), power=1.6)
        s.y = y
        for q in (-1, 1): box((q * 2.02, y, 1.4), (3.0, .16, 2.8), tb, bevel=.01); box((q * 2.0, y - .09, 1.45), (1.15, .06, 1.1), ky, bevel=.01); box((q * 2.0, y - .115, 1.45), (.98, .03, .92), jd, bevel=0); box((q * 2.0, y - .135, 1.45), (.05, .03, .95), ky, bevel=0); box((q * 2.0, y - .135, 1.45), (1.0, .03, .05), ky, bevel=0); box((q * .52, y - .02, 1.07), (.09, .24, 2.14), ky, bevel=.008); tube([(q * 3.2, y - 1.9, 0), (q * 3.2, y - 1.9, 2.55)], .07, ky)
        box((0, y, 2.47), (1.1, .16, .68), tb, bevel=.01); box((0, y - .02, 2.17), (1.13, .24, .09), ky, bevel=.008); box((0, y - 1.05, .06), (7.2, 2.1, .12), lt, bevel=.02)
        mesh('atap', [(-4.2, y - 2.5, 2.45), (4.2, y - 2.5, 2.45), (4.2, y + 2, 4.5), (-4.2, y + 2, 4.5)], [(0, 1, 2, 3)], gt, None, False)
        for q, a in ((-1.9, (.16, 4.2, 2.9)), (1.9, (.16, 4.2, 2.9))): box((q, y + 2.15, 1.45), a, tb, bevel=0)
        box((0, y + 4.2, 1.45), (4, .16, 2.9), tb, bevel=0); box((0, y + 2.1, .05), (4, 4.2, .1), lt, bevel=0); box((0, y + 2.1, 2.92), (4, 4.2, .08), tb, bevel=0)
        s.p = empty('engsel', (-.475, y + .02, .0)); box((.475, 0, 1.06), (.94, .045, 2.10), ky, s.p, .006); box((.475, -.026, 1.55), (.62, .012, .75), ky, s.p, .02); box((.475, -.026, .6), (.62, .012, .75), ky, s.p, .02); ball((.86, -.05, 1.02), .026, mat('gagang', (.5, .4, .2), .25, metal=1), s.p, 3); s.p.rotation_euler.z = buka
        ball((0, y - 1.0, 2.52), .055, mat('bohlam_r', (1, .8, .5), .3, emit=WARM, power=20)); s.t = light('POINT', (0, y - 1.0, 2.42), 34, WARM, .06); s.d = light('AREA', (.3, y + 2.2, 2.7), 42, (1, .60, .28), .3, target=(.2, y + 2, 0))
        s.meja = empty('meja', (.1, y + 2.35, .1)); box((0, 0, .60), (1.0, .55, .04), ky, s.meja, .008)
        for a in (-1, 1):
            for b in (-1, 1): box((a * .44, b * .22, .29), (.05, .05, .58), ky, s.meja, .004)
        ball((.24, -.10, .655), (.036, .036, .038), mat('gelas', (.55, .54, .5), .25), s.meja, 3); [box((x, 1.02, .55), (.05, .05, 1.1), ky, s.meja, .008) for x in (-.24, .24)]; [box((0, 1.02, z), (.44, .03, .09), ky, s.meja, .008) for z in (.65, .82, 1.0)]; box((0, .80, .42), (.52, .46, .05), ky, s.meja, .01)
def istri(loc, rz=0):
    e = empty('istri', loc); e.rotation_euler.z = rz; ds = mat('daster', (.24, .07, .10), .85, color2=(.13, .035, .07), nscale=14, bump=.35, bscale=30); kr = mat('kerudung', (.035, .075, .065), .85, color2=(.02, .045, .04), nscale=5, bump=.35, bscale=40); kl = mat('kulit_istri', (.36, .22, .15), .5, sss=.12)
    organic([('c', (0, 0, .12), (0, 0, .82), .19, .145), ('c', (0, 0, .82), (0, 0, 1.18), .145, .135), ('c', (-.12, 0, 1.26), (.12, 0, 1.26), .062, .062), ('c', (.165, 0, 1.24), (.215, .0, 1.0), .055, .048), ('c', (-.165, 0, 1.24), (-.215, .0, 1.0), .055, .048)], .013, ds, e, 7)
    organic([('c', (.215, 0, 1.0), (.10, -.17, .98), .034, .028), ('c', (.10, -.17, .98), (.03, -.19, 1.00), .028, .020), ('c', (-.215, 0, 1.0), (-.10, -.17, .97), .034, .028), ('c', (-.10, -.17, .97), (-.03, -.19, .985), .028, .020)], .007, kl, e, 3)
    h = empty('kepala_istri', (0, -.01, 1.46), e); wajah(h, kl, False, 1); organic([('s', (0, .022, .018), (.090, .096, .118)), ('c', (0, .02, -.10), (0, .005, -.20), .088, .14), ('c', (-.062, -.035, -.10), (.062, -.035, -.10), .036, .036)], .007, kr, h, 5); return e, h

def malam(lampu=(0,), **k): waktu(); return Jalan(lampu, **k)
def isi(e, k=1, sy=1): light('AREA', (-1.3, 1.2 * sy, 2.4), 24 * k, BLUE, .6, e, target=(0, 0, 1.1), gl=False); light('AREA', (1.3, -.9 * sy, 2.2), 7 * k, WARM, .5, e, target=(0, 0, 1.2), gl=False)

def s01a():
    malam((0, 26)); b = Bapak((.4, 0, 0)); isi(b.e); c = Cam(32)
    def u(t, d): y = 2 + 1.05 * t; b.e.location.y = y; b.langkah(1.05 * t); a, e = shake(t, .012); c.at((1.3 + a, y - 4.6 + .25 * t, 1.35 + e), (.25, y + 2, 1.35))
    return u
def s01b():
    malam((3,)); b = Bapak((.4, 0, 0)); c = Cam(44, fstop=3.5); light('AREA', (1.2, -1.2, .8), 7, WARM, .4, b.e, target=(0, 0, .15), gl=False); light('AREA', (-1.2, 1.0, .9), 9, BLUE, .4, b.e, target=(0, 0, .15), gl=False)
    def u(t, d): j = 1.0 * min(t, 1.05); q = 1 - ease((t - .85) / .35); y = 1 + j; b.e.location.y = y; b.langkah(j, .24 * q + .03); a, e = shake(t, .004); c.at((1.5 + a, 2.95 + .1 * t, .33 + e), (.35, 1.75, .30), 1.65)
    return u
def s02a():
    malam((0, -14)); b = Bapak((.3, 0, 0)); isi(b.e, .9); c = Cam(42); light('AREA', (-.7, -1.6, 1.2), 5, WARM, .4, b.e, target=(0, 0, 1.4), gl=False)
    def u(t, d): y = 1.0 * t; b.e.location.y = y; b.langkah(y); b.h.rotation_euler.z = .12 * sin(t * 1.4); a, e = shake(t, .010); c.at((1.0 + a, y + 2.9, 1.42 + e), (.27, y, 1.18))
    return u
def s02b():
    malam((0, 20)); b = Bapak((.3, 0, 0)); isi(b.e, .8); c = Cam(78, fstop=3)
    def u(t, d):
        y = 1.0 * t; b.e.location.y = y; b.langkah(y); b.nyala(max(.04, (1 - .75 * ease(t / d)) * kedip(t, 3, .5))); a, e = shake(t, .005); c.at((-1.15 + a, y - .25, 1.33 + e), (.02, y + .50, 1.05), 1.35)
    return u
def s03a():
    malam((0, -14)); b = Bapak((.3, 2, 0), kaget=.5); isi(b.e, .9); c = Cam(50); light('AREA', (-.7, -1.6, 1.2), 5, WARM, .4, b.e, target=(0, 0, 1.4), gl=False)
    def u(t, d): j = .9 * min(t, .8); b.e.location.y = 2 + j; b.langkah(j, .24 * (1 - ease((t - .6) / .4)) + .01, .3); b.h.rotation_euler = (0, 0, -.45 * ease((t - 1.3) / .5)); a, e = shake(t, .006); c.at((.75 + a, 5.0 - .3 * t / d, 1.55 + e), (.27, 2.6, 1.36))
    return u
def s03b():
    malam((-3, -20)); b = Bapak((.55, 2, 0)); isi(b.e, .6, -1); b.nyala(.3); b.langkah(0, .01); c = Cam(34)
    def u(t, d): b.h.rotation_euler.z = -.5 * ease(t / 1.2); a, e = shake(t, .008); c.at((1.05 + a, 3.55 - .12 * t, 1.72 + e), (-.6, -6, 1.35))
    return u
def s04a():
    malam((8, 26)); b = Bapak((.3, 2, 0), kaget=1); b.nyala(.4); b.langkah(0, .01); c = Cam(62, fstop=4); light('AREA', (-.9, -.3, 2.0), 0, BLUE, .3); light('AREA', (-.5, .9, 1.9), 9, BLUE, .4, None, target=(.3, 2, 1.55), gl=False); light('AREA', (1.2, 1.1, 1.8), 6, WARM, .3, None, target=(.3, 2, 1.55), gl=False)
    def u(t, d): q = ease((t - .35) / 1.3); b.h.rotation_euler = (0, 0, 1.25 * q); b.b.rotation_euler.z = .55 * q; a, e = shake(t, .004); c.at((-.35 + a, .75 + .08 * t, 1.60 + e), (.27, 2, 1.545), 1.35)
    return u
def s04b():
    J = malam((0, 24)); p = Pocong((-1.5, .3, 0), .05, eye=5); c = Cam(38); light('AREA', (-.3, -1.6, 2.2), 16, BLUE, .5, target=(-1.5, .3, 1.2), gl=False)
    def u(t, d): J.kedip(kedip(t, 6, .25)); p.update(t, .05 * sin(t * 1.4)); a, e = shake(t, .010); q = ease(t / d); c.at((.7 + a, -6.6 + 1.7 * q, 1.5 + e), (-1.15, .3, 1.75 - .2 * q))
    return u
def s05a():
    malam((-4, -22)); b = Bapak((.45, 0, 0), kaget=.6); isi(b.e, .9); p = Pocong((-.5, -5, 0), pi, eye=6); c = Cam(44); K = light('AREA', (-1.6, -2, 2.6), 26, BLUE, .5); K.visible_glossy = False
    def u(t, d):
        y = 1.75 * t; b.e.location.y = y; b.langkah(y, .30, .55, .10); b.h.rotation_euler.z = .14 * sin(t * 2.5); py = y - 4.6 + .45 * t; lompat(p, t, -.55, py); K.location = (-1.6, py + 1.7, 2.5); K.rotation_euler = (Vector((-.5, py, 1.2)) - K.location).to_track_quat('-Z', 'Y').to_euler(); a, e = shake(t, .016); c.at((.35 + a, y + 2.9, 1.45 + e), (.05, y - .5, 1.22))
    return u
def s05b():
    malam((2, 24)); p = Pocong((0, 0, 0), pi); c = Cam(42, fstop=4); light('AREA', (1.1, -.9, 1.1), 9, WARM, .4, p.root, target=(0, 0, .25), gl=False); light('AREA', (-1.2, 1.0, 1.0), 14, BLUE, .4, p.root, target=(0, 0, .25), gl=False); air = mat('air', (.5, .6, .65), .05, coat=1); rng = random.Random(2); D = [(ball((0, 0, -1), rng.uniform(.005, .011), air, None, 2), rng.uniform(0, 6.28), rng.uniform(.5, 1.3), rng.uniform(.9, 2.0)) for _ in range(26)]
    def u(t, d):
        P = .72; n = int(t / P); f = (t / P) % 1; y = 1 + .55 * n + .55 * max(0, min(1, (f - .25) / .75)); lompat(p, t, .1, y, P, .20)
        for o, th, v, w in D: s = f * P; z = w * s - 4.9 * s * s; o.location = (.1 + cos(th) * (.13 + v * s), 1 + .55 * n + sin(th) * (.12 + v * s), max(z, -.1)); o.hide_render = z < 0 or n == 0
        a, e = shake(t, .004); Y = 1.1 + .55 * t / P; c.at((1.5 + a, Y - 1.15, .34 + e), (.1, Y, .33), 1.8)
    return u
def s06a():
    malam((-3, -20)); b = Bapak((.2, 0, 0), kaget=.9); p = Pocong((-.16, -.8, .05), pi, eye=8); p.root.parent = b.e; p.root.scale = (.92,) * 3; p.root.rotation_euler.z = 0; c = Cam(54, fstop=5); light('AREA', (-.8, -1.1, 2.0), 9, BLUE, .4, b.e, target=(0, 0, 1.55), gl=False); light('AREA', (.9, -.7, 1.8), 5, WARM, .3, b.e, target=(0, 0, 1.55), gl=False); light('AREA', (.9, .9, 2.1), 13, BLUE, .3, b.e, target=(.15, .3, 1.55), gl=False)
    def u(t, d):
        y = 1.5 * t; b.e.location.y = y; b.langkah(y, .28, .4, .04); q = ease(t / 1.7); p.update(t, .05 * sin(t * 3)); p.root.location = (.165, .85 - .57 * q, .08 + .05 * abs(sin(t * 5)) * (1 - q)); a, e = shake(t, .007); c.at((.10 + a, y + 1.75 - .15 * t / d, 1.62 + e), (.09, y, 1.555), 1.7)
    return u
def s06b():
    waktu(); Jalan((-6,), y1=30, rumah=False); Rumah(19); b = Bapak((.35, 0, 0)); isi(b.e, 1.1); c = Cam(36)
    def u(t, d): y = 3 + 3.1 * t; b.e.location.y = y; b.langkah(3.1 * t, .42, .9, .20, .14); a, e = shake(t, .035); c.at((1.0 + a, y - 3.7, 1.45 + e), (.25, y + 3, 1.40))
    return u
def s07a():
    waktu(); Jalan((-6,), y1=30, rumah=False); r = Rumah(9); b = Bapak((.12, 8.25, .12)); b.nyala(.5); b.langkah(0, .01); isi(b.e, .7); c = Cam(32)
    def u(t, d): b.a[0].rotation_euler.x = -2.0 - .28 * max(0, sin(t * 17)); b.b.rotation_euler = (.06, 0, .05 * sin(t * 17)); b.h.rotation_euler.z = .5 * sin(t * 2.2); a, e = shake(t, .012); c.at((.95 + a, 3.6 + .3 * t, 1.5 + e), (.05, 9, 1.55))
    return u
def _pintu():
    waktu(); Jalan((-6,), y1=30, rumah=False); r = Rumah(9); e, h = istri((.02, 9.42, .1)); light('AREA', (-.6, 7.6, 2.1), 5, WARM, .4, target=(0, 9.4, 1.4), gl=False); light('AREA', (.9, 10.4, 2.3), 16, (1, .62, .3), .3, target=(0, 9.4, 1.4), gl=False); return r, e, h
def s07b():
    r, w, h = _pintu(); b = Bapak((.66, 8.1, .12), senter=False); b.langkah(0, .01, 0); isi(b.e, .5); c = Cam(42)
    def u(t, d): r.p.rotation_euler.z = 1.75 * ease(t / 1.1); h.rotation_euler.x = .04 * sin(t * 2); a, e = shake(t, .006); c.at((.10 + a, 6.75 + .12 * t, 1.62 + e), (.10, 9.3, 1.42))
    return u
def s08a():
    r, w, h = _pintu(); r.p.rotation_euler.z = 1.75; c = Cam(58, fstop=4); light('AREA', (.6, 8.2, 1.7), 3.5, BLUE, .3, target=(0, 9.4, 1.5), gl=False)
    def u(t, d): q = ease((t - d + 1.3) / .9); h.rotation_euler = (.03 * sin(t * 3), .03 * sin(t * 1.3), .9 * q); a, e = shake(t, .004); c.at((.20 + a, 7.75 + .12 * t / d, 1.60 + e), (.02, 9.4, 1.50), 1.6)
    return u
def s08b():
    waktu(); r = Rumah(9, 1.75); r.t.data.energy = 6; r.d.data.energy = 22; p = Pocong((.1, 11.98, -.50), 0, eye=9); c = Cam(36); K = light('AREA', (-.6, 10.6, 2.5), 34, (1, .62, .30), .3, target=(.1, 12, 1.0), gl=False); light('AREA', (1.3, 12.8, 2.3), 16, BLUE, .3, target=(.1, 12, 1), gl=False)
    def u(t, d): k = 0 if .12 < t < .22 else kedip(t, 9, .3); K.data.energy = 34 * k; r.d.data.energy = 22 * k; p.update(t, .05 * sin(t * 1.2)); a, e = shake(t, .005); q = ease(t / d); c.at((.0 + a, 8.75 + .75 * q, 1.45 + e), (.08, 12, 1.13))
    return u
def s09a():
    waktu(); r = Rumah(9, 1.75); r.d.data.energy = 5; p = Pocong((.1, 11.98, -.50), 0, eye=9); c = Cam(52, fstop=5); light('AREA', (-.7, 11.0, 1.9), 8, BLUE, .35, target=(.1, 12, 1.05), gl=False); light('AREA', (.9, 12.6, 1.7), 13, WARM, .3, target=(.1, 12, 1.05), gl=False); light('AREA', (.2, 10.9, .72), 1.0, WARM, .3, target=(.1, 12, 1.0), gl=False)
    def u(t, d):
        q = ease((t - .5) / 1.2); p.update(t, .04 * sin(t * 1.1)); p.root.rotation_euler.z = .95 * (1 - q); g = ease((t - d * .55) / (d * .4)); a, e = shake(t, .004); y = 10.55 + .52 * ease(t / d); c.at((.1 + a, y, 1.06 + e), (.1, 11.9, 1.0 - .02 * g), 11.88 - y)
    return u
SHOTS = {n: f for n, f in list(globals().items()) if len(n) == 4 and n[0] == 's' and n[1:3].isdigit() and callable(f)}
