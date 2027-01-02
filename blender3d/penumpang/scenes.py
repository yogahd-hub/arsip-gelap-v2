"""Penumpang Terakhir: jalan desa, gerbang makam, 26 shot. +Y = arah jalan, meter."""
import os, sys, math, random, importlib.util
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, B)
import kit, bpy, numpy as np
from kit import *
from mathutils import Vector
_s = importlib.util.spec_from_file_location('casa', os.path.join(B, 'casablanca', 'scenes.py')); casa = importlib.util.module_from_spec(_s); _s.loader.exec_module(casa)
Cam, shake, kedip, motor, aim_mirror, spion, teks = casa.Cam, casa.shake, casa.kedip, casa.motor, casa.aim_mirror, casa.spion, casa.teks
BLUE = (.50, .72, 1); WARM = (1, .56, .24); casa.GREEN = BLUE
sin, cos, pi = math.sin, math.cos, math.pi

# ---------- lingkungan ----------
def waktu(pagi=False):
    kit.FOG.update(color=(.17, .20, .23) if pagi else (.010, .020, .036), k=.045 if pagi else .030)
    bg = next(n for n in bpy.context.scene.world.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (.20, .24, .28, 1) if pagi else (.010, .019, .034, 1)
    d = bpy.data.lights.new('bulan', 'SUN'); d.energy = .8 if pagi else .16; d.color = (.85, .92, 1) if pagi else BLUE; d.angle = .3 if pagi else .03
    if not pagi: ball((10, 88, 30), 1.5, mat('bulan', (0, 0, 0), 1, emit=(1, .93, .78), power=2.6, fog=False))
    o = bpy.data.objects.new('bulan', d); bpy.context.scene.collection.objects.link(o); o.rotation_euler = (.75, .35, .4)

def helai(name, base, h, w, m, rng, lean=.35):
    """Rumput: segitiga dalam satu mesh."""
    n = len(base); a = rng.uniform(0, 2 * pi, n); d = np.stack([np.cos(a), np.sin(a), 0 * a], 1); q = np.stack([-d[:, 1], d[:, 0], 0 * a], 1); h = h * rng.uniform(.5, 1.3, n)[:, None]
    tip = base + np.array([0, 0, 1]) * h + q * h * rng.normal(0, lean, n)[:, None]
    V = np.stack([base - d * w, base + d * w, tip], 1).reshape(-1, 3); return mesh(name, V, np.arange(3 * n).reshape(-1, 3), m, None, False)

def pohon(seed, m, dm, tinggi=7, daun=2600):
    rng = random.Random(seed); nr = np.random.default_rng(seed); e = empty('pohon'); ujung = []
    def cab(p, d, L, r, lv):
        pts = [Vector(p)]
        for i in range(4): d = (d + Vector((rng.gauss(0, .16), rng.gauss(0, .16), .05))).normalized(); pts.append(pts[-1] + d * L / 4)
        tube([tuple(q) for q in pts], r, m, e, 8, [1, .88, .75, .64, .5 if lv < 2 else .1])
        if lv == 2: ujung.append(pts[-1]); ujung.append(pts[2]); return
        for k in range(3 if lv else 5): 
            a = rng.uniform(0, 2 * pi); cab(pts[-1] if k < 2 else pts[3], (d + Vector((cos(a), sin(a), .25)) * .8).normalized(), L * .62, r * .5, lv + 1)
    cab((0, 0, -.1), Vector((0, 0, 1)), tinggi * .5, .17, 0)
    if daun:
        U = np.array([tuple(q) for q in ujung]); c = U[nr.integers(0, len(U), daun)] + nr.normal(0, .42, (daun, 3)); u = nr.normal(0, 1, (daun, 3)); u /= np.linalg.norm(u, axis=1)[:, None]; v = np.cross(u, nr.normal(0, 1, (daun, 3))); v /= np.linalg.norm(v, axis=1)[:, None]
        l = nr.uniform(.07, .15, daun)[:, None]; V = np.stack([c - u * l, c + v * l * .45, c + u * l, c - v * l * .45], 1).reshape(-1, 3); mesh('daun', V, np.arange(4 * daun).reshape(-1, 4), dm, e, False)
    return e
def salin(e, loc, rz, sc):
    n = empty('salin', loc); n.rotation_euler.z = rz; n.scale = (sc,) * 3
    for c in e.children: o = c.copy(); bpy.context.scene.collection.objects.link(o); o.parent = n
    return n

class Jalan:
    def __init__(s, lampu=(0,), y0=-26, y1=74, pohon_=True, rumah=True):
        asp = mat('aspal', (.024, .025, .028), .4, color2=(.048, .048, .048), nscale=2.2, bump=.55, bscale=70, wet=True); tnh = mat('tanah', (.035, .030, .020), .9, color2=(.016, .022, .010), nscale=1.3, bump=.6, bscale=16)
        rmp = mat('rumput', (.030, .052, .018), .7, color2=(.055, .055, .022), nscale=3); klt = mat('kulit_kayu', (.055, .042, .030), .85, color2=(.022, .018, .014), nscale=6, bump=.6, bscale=22); dn = mat('daun', (.018, .040, .015), .55, color2=(.035, .050, .018), nscale=2)
        met = mat('besi', (.16, .17, .17), .42, metal=.8, color2=(.10, .06, .035), nscale=7, bump=.2); wht = mat('putih', (.36, .36, .34), .55, color2=(.10, .10, .095), nscale=6)
        L = y1 - y0; cy = (y0 + y1) / 2; box((0, cy, -.05), (5.2, L, .1), asp, bevel=0); box((0, cy, -.09), (120, L + 60, .1), tnh, bevel=0)
        for i in range(int(L / 5)): box((0, y0 + 5 * i, .003), (.10, 1.8, .006), wht, bevel=0)
        nr = np.random.default_rng(2); n = 15000; x = nr.choice([-1, 1], n) * (2.55 + nr.exponential(1.5, n)); helai('rumput', np.stack([x, nr.uniform(y0, y1 * .6, n), np.full(n, -.04)], 1), .20, .008, rmp, nr)
        if pohon_:
            P = [pohon(i, klt, dn) for i in range(3)]
            for p in P: p.location = (0, -400, 0)
            rng = random.Random(4)
            for i in range(26):
                sx = -1 if i % 2 else 1; salin(P[i % 3], (sx * rng.uniform(4.6, 7.5), y0 + 6 + i * 3.4 + rng.uniform(-1, 1), 0), rng.uniform(0, 6), rng.uniform(.85, 1.35))
        if rumah:
            tb = mat('tembok', (.16, .15, .13), .85, color2=(.08, .075, .06), nscale=2); gt = mat('genteng', (.10, .035, .02), .8, bump=.5, bscale=25); jd = mat('jendela', (.2, .1, .03), .5, emit=(1, .5, .16), power=1.6)
            for x, y in ((-11, 14), (12, 31)):
                box((x, y, 1.4), (6, 5, 2.8), tb); v = [(x - 3.6, y - 3.1, 2.7), (x + 3.6, y - 3.1, 2.7), (x + 3.6, y + 3.1, 2.7), (x - 3.6, y + 3.1, 2.7), (x - 2, y, 4.3), (x + 2, y, 4.3)]; mesh('atap', v, [(0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4)], gt, None, False)
                sg = 1 if x < 0 else -1; box((x + sg * 3.01, y - .5, 1.5), (.04, .9, .9), jd, bevel=0)
        s.lamp = []
        for i in range(-1, 4): tube([(-3.6, i * 22, 0), (-3.6, i * 22, 7)], .09, mat('tiang', (.10, .095, .09), .8, bump=.3), taper=[1, .7])
        for dz in (0, .35): tube([(-3.6 + 0, -22 + 2.75 * j, 6.8 - dz - .8 * (1 - ((j % 8) / 4 - 1) ** 2)) for j in range(33)], .012, mat('kabel', (.01, .01, .01), .6))
        for y in lampu:
            tube([(-3.05, y, 0), (-3.05, y, 4.6), (-2.7, y, 5.0), (-1.9, y, 5.05)], .05, met); box((-1.65, y, 5.04), (.55, .22, .10), met, None, .03)
            em = mat(f'bohlam{y}', (1, .8, .5), .3, emit=WARM, power=22); box((-1.65, y, 4.985), (.40, .15, .02), em, bevel=0); a = light('AREA', (-1.65, y, 4.95), 210, WARM, .4, target=(-1.5, y, 0), sy=.15)
            k = light('SPOT', (-1.65, y, 4.9), 380, WARM, .1, target=(-1.5, y, 0), angle=105, blend=1); s.lamp.append((a, k, em))
    def kedip(s, k):
        for a, b, m in s.lamp: a.data.energy = 210 * k; b.data.energy = 380 * k; next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Emission Strength'].default_value = 22 * k

def makam(y):
    """Gerbang pemakaman menghadap -Y di ujung jalan."""
    bt = mat('bata', (.15, .14, .125), .85, color2=(.045, .05, .038), nscale=2.6, bump=.6, bscale=20); met = mat('besi_gerbang', (.03, .03, .032), .5, metal=.7, color2=(.09, .045, .02), nscale=9); ns = mat('nisan', (.26, .26, .24), .8, color2=(.09, .10, .075), nscale=5, bump=.4, bscale=30); pt = mat('papan_putih', (.70, .72, .68), .4, color2=(.38, .37, .31), nscale=4)
    for sx in (-1, 1):
        box((sx * 1.75, y, 1.6), (.62, .62, 3.2), bt, bevel=.03); box((sx * 1.75, y, 3.27), (.80, .80, .16), bt, bevel=.03); box((sx * 7.2, y, .75), (10.3, .24, 1.5), bt, bevel=.02)
        g = empty('daun_pintu', (sx * 1.42, y, 0)); g.rotation_euler.z = sx * -.75 if sx > 0 else .28
        for i in range(8): tube([(-sx * i * .19, 0, .12), (-sx * i * .19, 0, 2.05 + .25 * sin(i / 7 * pi / 2))], .014, met, g)
        for z in (.25, 1.1, 1.95): tube([(0, 0, z), (-sx * 1.33, 0, z)], .018, met, g)
    box((0, y, 3.62), (4.3, .34, .62), bt, bevel=.03); teks('PEMAKAMAN UMUM', .30, pt, None, (0, y - .18, 3.62))
    rng = random.Random(8)
    for i in range(46):
        x, yy = rng.uniform(-8, 8), y + rng.uniform(2, 15); 
        if abs(x) < .7: continue
        z = rng.uniform(.45, .8); box((x, yy, z / 2), (.32, .08, z), ns, bevel=.04, rot=(rng.uniform(-.12, .12), rng.uniform(-.12, .12), rng.uniform(-.2, .2))); box((x, yy + .8, .08), (.55, 1.5, .16), ns, bevel=.03)
    k = pohon(21, mat('kulit_kayu', (.055, .042, .030), .85), mat('daun', (.018, .040, .015), .55), 6, 500); k.location = (-3.4, y + 3, 0); k = pohon(22, mat('kulit_kayu', (.055, .042, .030), .85), mat('daun', (.018, .040, .015), .55), 7, 300); k.location = (3.9, y + 4, 0)

# ---------- motor & penumpang ----------
def tukang(y=0, x=.6, penumpang=False, isi=1.0, **k):
    m = empty('motor', (x, y, 0)); M = motor(m); M['m'] = m
    light('AREA', (-1.5, -1.3, 2.5), 26 * isi, BLUE, .7, m, target=(0, -.3, 1), gl=False); light('AREA', (1.5, .9, 2.0), 11 * isi, WARM, .6, m, target=(0, -.2, 1.1), gl=False)
    if penumpang: M['k'] = KuntiDuduk((.02, -.60, -.01), -pi / 2, wind=.6, eye=2.5, reach=.30, hair=6000, **k); M['k'].root.parent = m
    return M
def jalan(M, t, v, x=.6, y=0):
    M['m'].location = (x + .05 * sin(t * 1.1), y + v * t, .006 * abs(noise1(t * 9, 3))); M['m'].rotation_euler.y = .012 * sin(t * 1.1 + 1.5)
    for w in M['w']: w.rotation_euler.x = -(v * t) / .29
    if 'k' in M: M['k'].update(t + 1, 0, None, 0)
    return M['m'].location.y

# ---------- shot ----------
def s01a():
    waktu(); Jalan((0, 30)); M = tukang(); c = Cam(30)
    def u(t, d):
        y = jalan(M, t, 4.5, .5, 3); a, b = shake(t, .015); c.at((1.5 + a, y - 5.6 + .5 * t, 1.25 + b), (.3, y + 3, 1.30))
    return u
def s01b():
    waktu(); Jalan((8,)); M = tukang(isi=1.4); m = M['m']; c = Cam(42, fstop=2.8); light('AREA', (1.4, -1.5, .6), 9, WARM, .4, m, target=(0, -.62, .25), gl=False); w = M['w'][0]
    def u(t, d):
        y = jalan(M, t, 2.2); q = ease((t - .15) / .5); m.location.z = -.045 * q + .008 * sin(t * 26) * math.exp(-t * 3); w.location.z = .29 + .030 * q; w.scale = (1 + .16 * q, 1, 1 - .05 * q)
        a, b = shake(t, .005); c.at((1.42 + a, y - 1.75, .30 + b), (.55, y - .55, .37), 1.45)
    return u
def s02a():
    waktu(); Jalan(); M = tukang(1.0, -.9, isi=.5); M['lamp'].data.energy = 0; c = Cam(38)
    def u(t, d):
        M['head'].rotation_euler = (.06 * sin(t * .8), 0, .5 * sin(t * .9)); a, b = shake(t, .008); q = ease(t / d); c.at((1.75 - .25 * q + a, 3.9 - .3 * q, 1.35 + b), (-.75, .9, 1.13))
    return u
def s02b():
    waktu(); Jalan(); M = tukang(1.0, -.9, isi=.4); M['lamp'].data.energy = 0; c = Cam(30)
    def u(t, d): a, b = shake(t, .01); c.at((1.3 + a, -11 + .55 * t, 1.9 + b), (-.5, 4, 2.0))
    return u
def s03a():
    waktu(); J = Jalan(); c = Cam(32); ng = [ball((0, 0, 0), (.018, .010, .012), mat('ngengat', (.5, .42, .3), .8), None, 2) for _ in range(7)]
    def u(t, d):
        k = .04 if .95 < t < 1.12 or 1.2 < t < 1.42 else kedip(t, 2, .12); J.kedip(k)
        for i, o in enumerate(ng): o.location = (-1.62 + .42 * noise1(t * 3.1 + i, i), .42 * noise1(t * 2.7 + 2 * i, i + 3), 4.72 + .2 * noise1(t * 3.3 + i, i + 5))
        a, b = shake(t, .01); c.at((.25 + a, -2.3 + .15 * t, 1.35 + b), (-1.55, .05, 4.55))
    return u
def s03b():
    waktu(); J = Jalan((0, 11)); M = tukang(.6, -1.0, isi=.5); M['lamp'].data.energy = 0; k = Kunti((2.45, 8.6, .0), -.25, wind=.7, eye=2); c = Cam(52); light('AREA', (1.6, 7.6, 3.4), 80, BLUE, .5, target=(2.45, 8.6, 1.1), gl=False)
    def u(t, d):
        J.kedip(.1 if t < .12 else 1); M['head'].rotation_euler.z = -.45 * ease((t - .3) / .7); k.update(t); a, b = shake(t, .01); c.at((-1.15 + a, -1.5 + .16 * t, 1.62 + b), (1.15, 6, 1.28))
    return u
def s04a():
    waktu(); Jalan((0, 9)); k = Kunti((2.2, 8, 0), -.1, wind=.9, eye=2); c = Cam(40, fstop=4); light('AREA', (.9, 6.0, 3.1), 34, BLUE, .5, target=(2.2, 8, 1.2), gl=False); light('AREA', (3.2, 9.6, 2.6), 30, WARM, .4, target=(2.2, 8, 1.3), gl=False)
    def u(t, d):
        k.update(t + 1, 0, 0, .10 * sin(t * .8)); k.hd.rotation_euler.x += .30; a, b = shake(t, .006); q = ease(t / d); c.at((1.95 + a, 5.0 + .5 * q, 1.30 + b), (2.2, 8, 1.05))
    return u
def s04b():
    waktu(); Jalan((0, 9)); k = Kunti((2.2, 8, 0), 0, wind=.9, eye=2, tunjuk=True); c = Cam(46, fstop=2.8); light('AREA', (1.6, 6.3, 2.2), 13, BLUE, .4, target=(2.3, 7.3, 1.3), gl=False); light('AREA', (3.2, 8.1, 2.0), 12, WARM, .3, target=(2.3, 7.3, 1.3), gl=False)
    def u(t, d):
        q = ease(t / .9); k.update(t + 1, 0, 0); k.arms[1].rotation_euler = (-1.52 * q - .02 * sin(t * 5), 0, -.30); a, b = shake(t, .004); c.at((1.35 + a, 6.55, 1.42 + b), (2.20, 7.50, 1.30), 1.25)
    return u
def s05a():
    waktu(); Jalan((0,)); M = tukang(1.0, .3, True, 1.1); c = Cam(38); light('AREA', (-2.0, .2, 1.8), 18, BLUE, .6, target=(.3, .4, 1), gl=False)
    def u(t, d):
        M['k'].update(t + 1); M['head'].rotation_euler.z = .5 * ease((t - .8) / .8); q = ease(t / d); a, b = shake(t, .006); c.at((-3.15 + .35 * q + a, .95, 1.22 + b), (.3, .72, .98))
    return u
def s05b():
    waktu(); Jalan((0,)); M = tukang(1.0, .3, True, 1.2); c = Cam(42, fstop=3.5); light('AREA', (-1.6, -.4, 1.1), 10, BLUE, .4, target=(.2, .4, .4), gl=False)
    def u(t, d): M['k'].update(t + 1); a, b = shake(t, .003); c.at((-1.55 + .12 * t + a, .05, .55 + b), (.2, .42, .50), 1.75)
    return u
def s06a():
    waktu(); Jalan((14,)); M = tukang(penumpang=True, isi=1.6); c = Cam(32)
    def u(t, d): y = jalan(M, t, 3.4 - .25 * t, .4, 2); a, b = shake(t, .012); c.at((.9 + a, y - 2.9, 4.1 + b), (.35, y + .9, .5))
    return u
def s06b():
    waktu(); Jalan((14,)); p = empty('panel', (.6, 6, 1.12)); hit = mat('plastik', (.02, .02, .022), .4); nyala = mat('angka', (.6, .5, .35), .5, emit=(1, .72, .38), power=1.5, fog=False); mr = mat('jarum_merah', (.5, .02, .01), .4, emit=(1, .07, .02), power=5, fog=False); c = Cam(60, fstop=4)
    q = ball((0, .03, 0), (.125, .035, .125), hit, p); torus(.108, .008, mat('krom', (.6, .6, .6), .14, metal=1), p, (0, -.004, 0), 'Y'); disk = ball((0, .0, 0), (.104, .006, .104), mat('muka_spido', (.008, .009, .012), .35), p)
    A = lambda v: math.radians(222 - v / 120 * 264)
    for v in range(0, 121, 10):
        a = A(v); r0 = .086 if v % 20 == 0 else .091; tube([(r0 * cos(a), -.0085, r0 * sin(a)), (.098 * cos(a), -.0085, .098 * sin(a))], .0017 if v % 20 == 0 else .001, nyala, p)
        if v % 20 == 0: teks(str(v), .019, nyala, p, (.069 * cos(a), -.009, .069 * sin(a)))
    teks('km/jam', .011, nyala, p, (0, -.009, -.034)); jr = empty('jarum', (0, -.012, 0), p); tube([(-.016, 0, 0), (.080, 0, 0)], .0021, mr, jr, 8, [1, .4]); ball((0, -.002, 0), (.011, .006, .011), hit, p, 3)
    for sx in (-1, 1): organic([('c', (.12 * sx, .03, -.05), (.42 * sx, .0, -.02), .034, .022)], .006, hit, p, 4)
    light('AREA', (-.35, -.5, .45), 1.6, BLUE, .3, p, target=(0, 0, 0)); light('AREA', (.5, -.2, .3), 1.2, WARM, .2, p, target=(0, 0, 0)); p.rotation_euler.x = -.35
    def u(t, d):
        y = 6 + 3 * t; p.location.y = y; v = 46 - 38 * ease(t / d * 1.05) + 1.6 * sin(t * 17); jr.rotation_euler.y = -A(v); a, b = shake(t, .0025); c.at((.60 + a, y - .52 + .05 * t / d, 1.31 + b), (.60, y, 1.105), .55)
    return u
def s07a():
    waktu(); Jalan((0, 22)); M = tukang(penumpang=True, isi=1.0); c = Cam(44); m = M['m']; light('AREA', (.9, 2.0, 1.9), 15, BLUE, .5, m, target=(0, -.1, 1.35), gl=False); light('AREA', (-.6, -1.7, 2.2), 16, BLUE, .4, m, target=(0, -.6, 1.35), gl=False)
    def u(t, d):
        y = jalan(M, t, 3.0, .4, 2); M['head'].rotation_euler.z = .55 * ease((t - .3) / .5) - .45 * ease((t - 2.2) / .6); a, b = shake(t, .01); c.at((-1.15 + a, y + 2.35, 1.50 + b), (.36, y - .3, 1.20))
    return u
def s07b():
    waktu(); Jalan((0, 22)); M = tukang(isi=.9); m = M['m']; c = Cam(60, fstop=2.8); k = Kunti((-.02, -.47, .08), pi, wind=.4, eye=2.5, mouth=.9); k.root.parent = m
    light('AREA', (-1.0, -.5, 1.9), 9, BLUE, .4, m, target=(0, -.3, 1.5), gl=False); light('AREA', (-.5, .7, 1.7), 5, WARM, .3, m, target=(0, -.3, 1.5), gl=False)
    um = bpy.data.materials.new('uap'); nt = um.node_tree; N = nt.nodes; out = next(n for n in N if n.type == 'OUTPUT_MATERIAL'); tr = N.new('ShaderNodeBsdfTransparent'); em = N.new('ShaderNodeEmission'); em.inputs[0].default_value = (.55, .70, .85, 1); em.inputs[1].default_value = .35; lw = N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .35; pw = N.new('ShaderNodeMath'); pw.operation = 'MULTIPLY_ADD'; pw.inputs[1].default_value = -.060; pw.inputs[2].default_value = .034; pw.use_clamp = True; mx = N.new('ShaderNodeMixShader')
    for a, b in ((lw.outputs['Facing'], pw.inputs[0]), (pw.outputs[0], mx.inputs[0]), (tr.outputs[0], mx.inputs[1]), (em.outputs[0], mx.inputs[2]), (mx.outputs[0], out.inputs[0])): nt.links.new(a, b)
    U = [ball((0, 0, 0), .02, um, m, 3) for _ in range(22)]
    def u(t, d):
        y = jalan(M, t, 2.8, .4, 2); k.update(t + 1, 0, 0, .12)
        for i, o in enumerate(U): q = (t * .55 + i / 22) % 1; o.location = (-.04 - .05 * q + .07 * noise1(i * 3.1, 1) * q, -.34 + .17 * q, 1.52 + .10 * q + .07 * noise1(i * 2.3, 2) * q); r = .012 + .07 * q; o.scale = (r, r, r); o.hide_render = q > .93
        a, b = shake(t, .003); c.at((.40 - 1.02 + a, y - .12, 1.56 + b), (.40, y - .31, 1.50), 1.0)
    return u
def s08a():
    waktu(); Jalan((16,)); M = tukang(penumpang=True, isi=1.3); c = Cam(36); light('AREA', (-1.6, -2.0, 1.4), 16, BLUE, .5, M['m'], target=(0, -.6, .9), gl=False)
    def u(t, d): y = jalan(M, t, 2.6, .4, 2); a, b = shake(t, .01); c.at((-.75 + a, y - 3.9 + .3 * t, 1.30 + b), (.15, y, 1.08))
    return u
def s08b():
    waktu(); Jalan((0, 22)); M = tukang(isi=.9); m = M['m']; c = Cam(56, fstop=3.2); light('AREA', (.9, .6, 1.9), 26, BLUE, .4, m, target=(.16, -.1, 1.35), gl=False); light('AREA', (.7, -.9, 1.7), 7, WARM, .3, m, target=(.16, -.1, 1.35), gl=False)
    n, K = 520, 26; hc = bpy.data.hair_curves.new('helai'); hc.add_curves([K] * n); h = link(bpy.data.objects.new('helai', hc), m, mat('rambut', (.007, .006, .006), .34, coat=.25)); ra = hc.attributes.get('radius') or hc.attributes.new('radius', 'FLOAT', 'POINT'); ra.data.foreach_set('value', np.full(n * K, .0007, np.float32))
    nr = np.random.default_rng(3); j = nr.normal(0, 1, (n, 6)); jl = np.array([[.10, -.50, 1.95], [.135, -.30, 1.62], [.165, -.17, 1.445], [.185, -.05, 1.405], [.205, .035, 1.34], [.215, .065, 1.22], [.215, .075, 1.08], [.21, .08, .94]])
    def u(t, d):
        y = jalan(M, t, 2.6, .4, 2); g = .30 + .70 * ease(t / (d * .75)); s = np.linspace(0, 1, K)[None, :] * g * (1 + .10 * j[:, :1]); s = np.clip(s, 0, 1.08) * 7; i = np.clip(s.astype(int), 0, 6); f = (s - i)[..., None]; P = jl[i] * (1 - f) + jl[i + 1] * f; w = s / 7
        P = P + np.stack([(.013 * j[:, 1:2] + .009 * np.sin(w * 13 + j[:, 2:3]) * w), 0 * w + .006 * j[:, 3:4] + .006 * np.abs(j[:, 4:5]), .006 * np.abs(j[:, 5:6]) + .008 * (1 - w)], -1) + np.stack([.012 * np.sin(t * 2 + w * 5 + j[:, :1]) * w ** 2] + [0 * w] * 2, -1)
        at = hc.attributes['position']; at.data.foreach_set('vector', P.astype(np.float32).ravel()); hc.update_tag(); a, b = shake(t, .003); c.at((.40 + .58 + a, y + .72, 1.60 + b), (.40 + .15, y - .10, 1.36), 1.0)
    return u
def s09a():
    waktu(); asli = casa.Tunnel; casa.Tunnel = lambda **k: Jalan((0, 24)); v = casa.s02c(); casa.Tunnel = asli; r = bpy.data.objects['stang']; r0 = tuple(r.location)
    def u(t, d): v(t + 4.1, 9); r.location = (r0[0] + .0022 * sin(t * 47), r0[1], r0[2] + .0026 * sin(t * 53 + 1)); r.rotation_euler = (.012 * sin(t * 61), .010 * sin(t * 44), 0)
    return u
def s09b():
    waktu(); Jalan((0, -16)); M = tukang(isi=.8); m = M['m']; sp = spion(m, (-.29, .355, 1.262), .085, .060); bpy.data.objects.remove([o for o in sp.children if o.type == 'CURVE'][0]); c = Cam(46, m, 8)
    for o in bpy.data.objects:
        if o.name.startswith(('badan', 'kaki', 'org')) and o.type == 'MESH' and (o.name[0] in 'bk' or o.parent == M['head']): o.visible_glossy = False
    light('AREA', (-.8, -1.3, 1.9), 34, BLUE, .5, m, target=(0, -.6, .75), gl=False); light('AREA', (.6, -1.6, 1.3), 18, WARM, .3, m, target=(0, -.6, .75), gl=False)
    def u(t, d):
        jalan(M, t, 2.4, .4, 2); a, b = shake(t, .0016); q = ease(t / d); cl = (-.235 + a, -.12 + .10 * q, 1.42 + b); aim_mirror(sp, cl, (-.05, -.80, .86)); c.at(cl, (-.29, .355, 1.245), 1.5)
    return u
def s10a():
    waktu(); Jalan((0, 22)); M = tukang(isi=1.0); m = M['m']; c = Cam(46); light('AREA', (.9, 2.0, 1.9), 15, BLUE, .5, m, target=(0, -.1, 1.35), gl=False); bd = [o for o in bpy.data.objects if o.name.startswith('badan')][0]
    def u(t, d):
        y = jalan(M, t, 2.6, .4, 2); q = ease((t - .5) / .8); bd.scale = (1 + .02 * q, 1, 1 - .022 * q); M['head'].location.z = 1.56 - .035 * q; M['head'].rotation_euler.x = -.16 * q; a, b = shake(t, .008); c.at((-.45 + a, y + 2.5 - .2 * t / d, 1.50 + b), (.40, y - .1, 1.22))
    return u
def s10b():
    waktu(); Jalan((0, 22)); M = tukang(isi=.8); m = M['m']; c = Cam(38, m, 4); light('AREA', (.5, .55, 1.75), 5, BLUE, .4, m, target=(0, -.05, 1), gl=False); light('AREA', (-.55, .35, 1.4), 3, WARM, .3, m, target=(0, -.05, 1), gl=False)
    kl = mat('kulit_tangan', (.44, .46, .41), .5, color2=(.16, .13, .12), nscale=14, sss=.1, bump=.25, bscale=120); nl = mat('kuku', (.012, .010, .010), .22); kn = mat('gaun', (.52, .52, .47), .85, color2=(.20, .17, .12), nscale=5, bump=.25, bscale=90); H = []
    for sx, z in ((1, 1.035), (-1, .955)):
        e = empty('peluk', (0, 0, 0), m); H.append((e, sx)); X = lambda x, y, dz=0: (sx * x, y, z + dz)
        P = [('c', X(.235, -.20), X(.150, -.052), .026, .020), ('c', X(.150, -.052), X(.075, -.030), .024, .030), ('c', X(.095, -.034, .020), X(.085, -.032, -.022), .020, .020)]
        for k in range(4):
            dz = (.030, .010, -.011, -.031)[k]; l = (.066, .078, .072, .056)[k]; p = [X(.075, -.026, dz), X(.075 - l * .55, -.016, dz * 1.35), X(.075 - l * 1.05, -.018, dz * 1.6), X(.075 - l * 1.45, -.028, dz * 1.75)]
            P += [('c', p[0], p[1], .0088, .0076), ('c', p[1], p[2], .0078, .0064), ('c', p[2], p[3], .0064, .0050)]; tube([p[3], X(.075 - l * 1.62, -.026, dz * 1.8), X(.075 - l * 1.98, -.036, dz * 1.85)], .0046, nl, e, 8, [1, .75, .08])
        P += [('c', X(.10, -.03, .030), X(.065, -.012, .062), .0105, .0080), ('c', X(.065, -.012, .062), X(.038, -.012, .074), .0080, .0056)]; organic(P, .0028, kl, e, 3); tube([X(.038, -.012, .074), X(.026, -.012, .078), X(.008, -.018, .080)], .0044, nl, e, 8, [1, .75, .08])
        organic([('c', X(.33, -.46), X(.205, -.135), .060, .052)], .008, kn, e, 6)
    def u(t, d):
        jalan(M, t, 2.4, .4, 2); q = 1 - ease(t / .45); s = .004 * sin(t * 3)
        for e, sx in H: e.location = (sx * (.12 * q + s), -.10 * q, .004 * sin(t * 2 + sx)); 
        a, b = shake(t, .004); c.at((.02 + a, .62 - .06 * t / d, 1.42 + b), (0, -.10, 1.03), .72)
    return u
def s11a():
    waktu(); Jalan((-4,), y1=26, rumah=False); makam(12); M = tukang(5.2, .2, isi=1.0); M['lamp'].data.energy = 1500; c = Cam(28); light('AREA', (1.5, 8.6, 5.2), 260, BLUE, 1, target=(0, 12, 2.4), gl=False); light('AREA', (0, 19, 5), 420, BLUE, 2, target=(0, 13, .5), gl=False)
    def u(t, d):
        M['m'].location = (.2, 5.2 + 1.1 * (1 - (1 - min(1, t / 1.6)) ** 2), 0); M['lamp'].data.energy = 1500 * (1 if t < 1.3 else .3 if t < 1.5 else .0); a, b = shake(t, .01); c.at((1.0 + a, .2 + .25 * t, 1.65 + b), (.1, 10, 1.95))
    return u
def s11b():
    waktu(); Jalan((-4,), y1=26, rumah=False); M = tukang(6.2, .2, isi=.5); M['lamp'].data.energy = 0; k = Kunti((.47, 6.02, .06), pi + .35, wind=.7, mouth=1.1, eye=4); c = Cam(58, fstop=4); light('AREA', (1.0, 7.3, 1.9), 26, BLUE, .35, target=(.4, 6.1, 1.55), gl=False); light('AREA', (-.5, 5.2, 2.1), 14, WARM, .3, target=(.3, 6.1, 1.6), gl=False)
    def u(t, d):
        z = 1 - math.exp(-t * 8); k.update(t + 1, .25 * sin(t * 34) * math.exp(-t * 4), 0, -.16); k.root.location = (.47 + .10 * (1 - z), 6.02 - .30 * (1 - z), .06); M['head'].rotation_euler = (0, 0, .10 * z); sh = .008 * math.exp(-t * 2.5)
        c.at((.40 + sh * sin(t * 70), 7.32 - .10 * t / d, 1.585 + sh * cos(t * 61)), (.345, 6.1, 1.52), 1.2)
    return u
def orang(x, y, rz, warna, nm):
    e = empty('warga', (x, y, 0)); e.rotation_euler.z = rz; bj = mat('baju' + nm, warna, .85, bump=.3, bscale=30); sr = mat('sarung' + nm, (.10, .06, .05), .85, color2=(.04, .05, .08), nscale=9); kl = mat('kulit_manusia', (.30, .17, .11), .5, sss=.1)
    organic([('c', (0, 0, .95), (0, 0, 1.28), .135, .15), ('c', (-.13, 0, 1.36), (.13, 0, 1.36), .07, .07), ('c', (.18, 0, 1.33), (.23, -.03, 1.06), .055, .045), ('c', (.23, -.03, 1.06), (.20, -.16, .86), .043, .034), ('c', (-.18, 0, 1.33), (-.23, -.03, 1.06), .055, .045), ('c', (-.23, -.03, 1.06), (-.20, -.16, .86), .043, .034)], .015, bj, e)
    organic([('c', (0, 0, .22), (0, 0, .92), .155, .15), ('c', (0, 0, .10), (0, 0, .3), .15, .15)], .015, sr, e); [organic([('c', (.07 * q, .03, .035), (.075 * q, -.12, .03), .036, .032)], .008, kl, e) for q in (-1, 1)]; organic([('c', (0, 0, 1.40), (0, 0, 1.52), .05, .05), ('s', (0, -.01, 1.60), (.076, .092, .112))], .01, kl, e); organic([('s', (0, .005, 1.665), (.082, .097, .062))], .008, mat('peci', (.012, .012, .014), .8), e, 3)
def s12a():
    waktu(True); Jalan((), y1=26, rumah=False); makam(12); M = tukang(6.2, .1, isi=.3); M['lamp'].data.energy = 0; orang(1.15, 4.7, 2.7, (.20, .20, .19), 'a'); orang(-.95, 5.0, -2.6, (.10, .14, .20), 'b'); c = Cam(32); M['head'].rotation_euler.x = -.22
    def u(t, d): a, b = shake(t, .008); c.at((.55 + a, -.4 + .28 * t, 1.55 + b), (.1, 8, 1.65))
    return u
def s12b():
    waktu(True); Jalan((), y1=20, pohon_=False, rumah=False); c = Cam(50, fstop=4); light('AREA', (-.8, -.4, 1.9), 9, (.9, .95, 1), .6, target=(0, 0, 1), gl=False); light('AREA', (.7, .5, 1.5), 4, WARM, .4, target=(0, 0, 1), gl=False)
    r = empty('tangan', (0, 0, 1.0)); kl = mat('kulit_telapak', (.42, .25, .17), .5, sss=.15, bump=.2, bscale=160, color2=(.33, .18, .12), nscale=22); jk = mat('jaket', (.035, .05, .075), .62, color2=(.02, .028, .045), nscale=9, bump=.5, bscale=16)
    P = [('c', (0, -.13, -.004), (0, -.055, 0), .029, .034), ('c', (-.026, -.045, 0), (-.032, .035, .002), .022, .020), ('c', (.026, -.045, 0), (.032, .035, .002), .022, .020), ('c', (0, -.04, -.004), (0, .035, -.002), .024, .022)]
    for k in range(4):
        x = (k - 1.5) * .0225; l = (.066, .078, .074, .056)[k]; s = (k - 1.5) * .10; P += [('c', (x, .036, .003), (x + s * l * .55, .036 + l * .55, .008), .0112, .0100), ('c', (x + s * l * .55, .036 + l * .55, .008), (x + s * l, .036 + l * .92, .022), .0100, .0092), ('c', (x + s * l, .036 + l * .92, .022), (x + s * l * 1.3, .036 + l * 1.18, .040), .0092, .0078)]
    P += [('c', (-.034, -.05, .002), (-.064, -.012, .012), .017, .0135), ('c', (-.064, -.012, .012), (-.076, .030, .024), .0130, .0100)]; organic(P, .0024, kl, r, 5); organic([('c', (0, -.15, -.005), (0, -.42, -.04), .045, .06)], .007, jk, r, 5)
    rng = random.Random(6); D = []; dm = [mat(f'kering{i}', q, .75, color2=(.05, .025, .01), nscale=60, bump=.4, bscale=300) for i, q in enumerate(((.24, .12, .035), (.17, .075, .025), (.28, .17, .05)))]
    for i in range(11):
        L, W = rng.uniform(.030, .044), rng.uniform(.010, .015); cu, pl = rng.uniform(8, 16), rng.uniform(-9, 9); V = []; F = []
        for a in range(13):
            s = a / 12 * 2 - 1; w = W * (1 - s * s) ** .7 * (1 + .1 * sin(a * 2.7))
            for b in range(7): q = b / 3 - 1; V.append((s * L, q * w, cu * (s * L) ** 2 + 26 * (q * w) ** 2 + pl * s * L * q * w * 2 + .0012 * sin(a * 2 + b * 1.7)))
        F = [(a * 7 + b, (a + 1) * 7 + b, (a + 1) * 7 + b + 1, a * 7 + b + 1) for a in range(12) for b in range(6)]; o = mesh('kering', V, F, dm[i % 3], r); tube([(L, 0, cu * L * L), (L + .012, .001, cu * L * L + .004)], .0009, dm[1], o)
        o.location = (rng.uniform(-.026, .026), rng.uniform(-.035, .055), .026 + .0035 * i); o.rotation_euler = (rng.uniform(-.25, .25), rng.uniform(-.25, .25), rng.uniform(0, 6)); D.append((o, tuple(o.location), tuple(o.rotation_euler)))
    def u(t, d):
        for i, (o, l, e) in enumerate(D):
            f = max(0, t - .7 - (10 - i) * .55) if i > 7 else 0; o.location = (l[0] + .16 * f + .12 * f * f, l[1] + .10 * f, l[2] + .05 * f + .02 * sin(f * 7)); o.rotation_euler = (e[0] + .05 * sin(t * 5 + i) + 3 * f, e[1] + 4 * f, e[2] + f)
        a, b = shake(t, .003); r.location = (.002 * sin(t * 9), 0, 1 + .002 * sin(t * 7)); c.at((.02 + a, -.20 + .02 * t, 1.56 + b), (0, .005, 1.02), .55)
    return u
def s13a():
    waktu(); J = Jalan(); k = Kunti((-1.5, .4, 0), .1, wind=1, eye=2.5); c = Cam(32)
    def u(t, d): J.kedip(kedip(t, 4, .15)); k.update(t); a, b = shake(t, .01); c.at((.9 + a, -7.6 + .75 * t, 1.55 + b), (-1.2, .4, 2.0))
    return u
def s13b():
    waktu(); J = Jalan(); k = Kunti((-1.5, .4, 0), 0, wind=1.1, mouth=.75, eye=3.5); c = Cam(50, fstop=4); light('AREA', (-2.3, -.7, 2.2), 11, BLUE, .35, target=(-1.5, .4, 1.5), gl=False); light('AREA', (-.8, 1.2, 2.2), 16, WARM, .3, target=(-1.5, .4, 1.5), gl=False); light('AREA', (-1.4, -.6, .9), 1.4, WARM, .3, target=(-1.5, .3, 1.45), gl=False)
    def u(t, d):
        q = ease((t - .25) / 1.3); k.root.rotation_euler.z = 1.25 * (1 - q) + .06; k.update(t + 1, .8 * math.exp(-((t - d * .72) / .07) ** 2), 0, .16 * ease((t - 1.8) / 1.5)); a, b = shake(t, .004); dist = 1.55 - .75 * ease(t / d); c.at((-1.5 + a, .30 - dist, 1.50 + b), (-1.5, .3, 1.44), dist)
    return u
SHOTS = {n: f for n, f in list(globals().items()) if len(n) == 4 and n[0] == 's' and n[1:3].isdigit()}
