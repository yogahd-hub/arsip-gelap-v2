"""Terowongan Casablanca 3D: set, kendaraan, dan 12 shot. Sumbu +Y = arah jalan, satuan meter."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit import *
import bpy
from mathutils import Vector

GREEN = (.42, 1, .72); WARM = (1, .72, .42); RED = (1, .04, .02)
HX = 5.4; H = 5.0; STEP = 6.0     # setengah lebar, tinggi, jarak kolom

class Tunnel:
    def __init__(s, y0=-30, y1=126, lights=(-12, 42), dead=(), power=62, exit_glow=False):
        con = mat('beton', (.15, .155, .15), .72, color2=(.05, .055, .05), nscale=.9, stretch=(1, .5, .28), bump=.5, bscale=9, moss=True)
        ceil = mat('plafon', (.085, .09, .088), .85, color2=(.03, .034, .032), nscale=.7, bump=.4, bscale=7)
        asp = mat('aspal', (.022, .023, .024), .4, color2=(.045, .045, .044), nscale=2.2, bump=.55, bscale=70, wet=True)
        trot = mat('trotoar', (.17, .17, .16), .6, color2=(.07, .075, .065), nscale=2.5, bump=.45, bscale=30)
        yel = mat('kuning', (.50, .32, .03), .55, color2=(.16, .11, .03), nscale=6); wht = mat('putih', (.42, .42, .40), .55, color2=(.12, .12, .11), nscale=6)
        blk = mat('hitam_cat', (.02, .02, .02), .5); met = mat('besi', (.16, .17, .17), .42, metal=.8, color2=(.10, .06, .035), nscale=7, bump=.2)
        L = y1 - y0; cy = (y0 + y1) / 2
        box((0, cy, -.05), (2 * HX, L, .1), asp, bevel=0)
        for sx in (-1, 1):
            box((sx * (HX + .1), cy, H / 2), (.2, L, H), con, bevel=0)
            box((sx * 4.75, cy, .11), (1.3, L, .22), trot, bevel=.02)
        box((0, cy, H + .1), (2 * HX, L, .2), ceil, bevel=0)
        n = int(L / STEP)
        for sx in (-1, 1):       # garis marka tepi
            box((sx * 3.85, cy, .004), (.12, L, .008), yel, bevel=0)
        for i in range(int(L / 4)): box((0, y0 + 4 * i, .004), (.12, 2.0, .008), wht, bevel=0)
        s.tubes = []
        for i in range(n):
            y = y0 + i * STEP
            for sx in (-1, 1):
                box((sx * 5.12, y, H / 2), (.56, .62, H), con, bevel=.05)               # kolom
                box((sx * 4.12, y + STEP / 2, .11), (.05, STEP / 2, .222), yel if i % 2 else blk, bevel=0)     # kanstin belang
                for k in range(1, 4): box((sx * (HX - .004), y + STEP / 2, k * 1.25), (.02, STEP - .7, .03), blk, bevel=0)   # alur panel
            box((0, y, H - .16), (2 * HX, .42, .34), ceil, bevel=.04)                    # balok
            for sx in (-1, 1): 
                x = sx * 3.2; yy = y + STEP / 2; dead_ = i in dead or (i * 7 + (sx > 0) * 3) % 11 == 4
                box((x, yy, H - .10), (.20, 1.7, .10), met, bevel=.01)
                tm = mat(f'neon{i}{sx}', (.6, .8, .7), .3, emit=GREEN, power=0 if dead_ else 14)
                t = tube([(x, yy - .75, H - .18), (x, yy + .75, H - .18)], .022, tm)
                if not dead_ and lights[0] <= yy <= lights[1]:
                    a = light('AREA', (x, yy, H - .24), power, GREEN, .10, sy=1.5, target=(x * .8, yy, 0)); s.tubes.append((a, tm, power, i))
        for x, z, r in ((-5.0, 4.45, .07), (-5.05, 4.25, .045), (5.02, 4.4, .09)): tube([(x, y0, z), (x, y1, z)], r, met)
        # selokan & sampah kecil
        rng = random.Random(5)
        for i in range(60):
            sx = rng.choice((-1, 1)); box((sx * rng.uniform(4.2, 5.2), rng.uniform(-8, 50), .235), (rng.uniform(.03, .12), rng.uniform(.03, .12), .012), rng.choice((wht, blk, trot)), bevel=0, rot=(0, 0, rng.uniform(0, 3)))
        box((0, y1 - .5, 2.5), (2 * HX, .1, 5), mat('ujung', (.02, .02, .02), 1), bevel=0)
    def flicker(s, fn):
        for a, m, p, i in s.tubes:
            k = fn(i); a.data.energy = p * k
            next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Emission Strength'].default_value = 14 * k

def motor(parent, rider=True):
    """Motor bebek + pengendara, menghadap +Y, roda menapak z=0."""
    ban = mat('ban', (.015, .015, .015), .7, bump=.3); cat = mat('cat_merah', (.22, .012, .012), .18, coat=1); hit = mat('plastik', (.02, .02, .022), .4)
    krom = mat('krom', (.6, .6, .6), .14, metal=1); jok = mat('jok', (.018, .017, .017), .55, bump=.2, bscale=120)
    s = {}
    s['w'] = []
    for y in (-.62, .62):
        w = empty('roda', (0, y, .29), parent); s['w'].append(w); torus(.245, .045, ban, w); torus(.205, .014, krom, w)
        for k in range(5):
            a = k * 2 * math.pi / 5; tube([(0, 0, 0), (0, .2 * math.cos(a), .2 * math.sin(a))], .011, krom, w)
        ball((0, 0, 0), (.05, .045, .045), krom, w, 3)
    organic([('c', (0, -.55, .62), (0, -.05, .60), .10, .085), ('c', (0, -.62, .70), (0, -.80, .76), .075, .045)], .012, cat, parent, 6)
    organic([('c', (0, -.10, .42), (0, .22, .40), .085, .075), ('c', (0, .22, .42), (0, .44, .82), .075, .06)], .012, hit, parent, 5)
    organic([('c', (0, .40, .55), (0, .47, .92), .11, .085)], .012, cat, parent, 5)
    organic([('c', (0, -.62, .755), (0, -.02, .72), .115, .085)], .012, jok, parent, 6)
    for sx in (-1, 1):
        tube([(.07 * sx, .62, .29), (.07 * sx, .50, .80)], .02, krom, parent); tube([(.09 * sx, -.62, .29), (.11 * sx, -.50, .60)], .018, krom, parent)
        tube([(0, .42, .98), (.14 * sx, .42, 1.02), (.33 * sx, .33, 1.02)], .013, krom, parent); tube([(.24 * sx, .355, 1.02), (.35 * sx, .315, 1.02)], .019, hit, parent)
        tube([(.18 * sx, .40, 1.03), (.25 * sx, .40, 1.22)], .006, hit, parent); m = ball((.27 * sx, .40, 1.25), (.062, .012, .045), hit, parent, 3)
        ball((.27 * sx, .388, 1.25), (.055, .004, .039), krom, parent, 3)
        ball((.115 * sx, -.76, .69), (.03, .03, .02), mat('sen', (.5, .2, .02), .2, emit=(1, .35, .03), power=1.5), parent, 3)
    tube([(.13, .05, .28), (.15, -.3, .27), (.16, -.78, .36)], .038, krom, parent)
    ball((0, .50, .97), (.095, .075, .075), cat, parent); ball((0, .565, .97), (.07, .03, .055), mat('lampu', (1, 1, 1), .1, emit=(1, .9, .7), power=30), parent)
    ball((0, -.835, .755), (.085, .022, .035), mat('stop', (.4, .01, .01), .15, emit=RED, power=16), parent)
    light('POINT', (0, -.95, .74), 2.2, RED, .05, parent)
    box((0, -.86, .60), (.19, .008, .085), mat('plat', (.03, .03, .03), .4), parent, .003, (-.25, 0, 0))
    s['lamp'] = light('SPOT', (0, .62, .97), 900, (1, .86, .62), .05, parent, target=(0, 9, 0), angle=62, blend=.7)
    if rider:
        jk = mat('jaket', (.035, .05, .075), .62, color2=(.02, .028, .045), nscale=9, bump=.5, bscale=16); cel = mat('celana', (.025, .025, .03), .8, bump=.4, bscale=40); sep = mat('sepatu', (.03, .025, .02), .5)
        helm = mat('helm', (.03, .03, .032), .12, coat=1); kul = mat('kulit_manusia', (.30, .17, .11), .5, sss=.1)
        B = [('c', (0, -.24, .84), (0, -.20, 1.12), .145, .165), ('c', (0, -.20, 1.12), (0, -.12, 1.33), .165, .135), ('c', (-.13, -.12, 1.33), (.13, -.12, 1.33), .085, .085), ('c', (0, -.11, 1.36), (0, -.09, 1.45), .07, .06)]
        for sx in (-1, 1):
            B += [('c', (.17 * sx, -.12, 1.32), (.29 * sx, .04, 1.10), .072, .056), ('c', (.29 * sx, .04, 1.10), (.30 * sx, .28, 1.04), .056, .040)]
        organic(B, .014, jk, parent, 7, 'badan')
        C = []
        for sx in (-1, 1): C += [('c', (.09 * sx, -.24, .82), (.155 * sx, .18, .76), .10, .072), ('c', (.155 * sx, .18, .76), (.145 * sx, .06, .36), .070, .045)]
        organic(C, .014, cel, parent, 6, 'kaki')
        for sx in (-1, 1):
            organic([('c', (.145 * sx, .02, .31), (.15 * sx, .20, .285), .046, .038)], .01, sep, parent, 4); organic([('c', (.30 * sx, .28, 1.035), (.295 * sx, .34, 1.03), .036, .036)], .01, kul, parent, 4)
        s['head'] = empty('kepala', (0, -.07, 1.56), parent)
        organic([('s', (0, 0, .015), (.128, .15, .135)), ('c', (0, -.03, -.05), (0, .05, -.06), .115, .10)], .01, helm, s['head'], 6)
        box((0, .125, .02), (.19, .06, .085), mat('visor', (.01, .012, .014), .05, coat=1), s['head'], .03); torus(.129, .006, mat('strip', (.5, .5, .48), .3), s['head'], (0, 0, .03), 'Z').scale = (1, 1.17, 1)
    return s

def kabin(parent):
    """Kabin mobil (setir kanan), menghadap +Y. Posisi mata supir ±(0.36, 0, 1.15)."""
    das = mat('dasbor', (.022, .022, .024), .55, bump=.3, bscale=220); kain = mat('jok_mobil', (.05, .047, .043), .85, color2=(.032, .03, .028), nscale=20, bump=.4, bscale=180)
    plf = mat('plafon_mobil', (.10, .10, .095), .95, bump=.2, bscale=200); hit = mat('plastik', (.02, .02, .022), .4)
    organic([('c', (-.68, .78, .84), (.68, .78, .84), .13, .13), ('c', (-.68, 1.0, .86), (.68, 1.0, .86), .10, .10), ('c', (.36, .70, .93), (.36, .82, .95), .10, .09), ('c', (-.6, .74, .66), (.6, .74, .66), .12, .12)], .014, das, parent, 8)
    for x, y in ((-.62, .665), (0, .665), (-.12, .665)): box((x, y, .84), (.12, .03, .07), hit, parent, .01)
    box((-.02, .655, .73), (.26, .02, .13), mat('layar', (.01, .01, .01), .1, emit=(.05, .35, .55), power=.5), parent, .012)
    for dx in (-.075, .075): torus(.052, .003, mat('jarum', (0, 0, 0), .3, emit=(.35, .9, 1), power=3), parent, (.36 + dx, .655, 1.00), 'Y', 40, 6)
    st = empty('setir', (.36, .50, .92), parent); st.rotation_euler = (-1.13, 0, 0); torus(.185, .015, das, st, (0, 0, 0), 'Z'); organic([('c', (-.05, 0, -.01), (.05, 0, -.01), .05, .05), ('c', (-.17, 0, 0), (.17, 0, 0), .014, .014), ('c', (0, 0, 0), (0, -.17, 0), .016, .014)], .006, das, st, 4)
    for sx in (-1, 1):
        tube([(.74 * sx, .95, .88), (.62 * sx, .36, 1.42)], .035, plf, parent); tube([(.78 * sx, -.05, .80), (.66 * sx, -.10, 1.44)], .045, plf, parent); tube([(.72 * sx, -1.75, .90), (.58 * sx, -1.25, 1.42)], .06, plf, parent)
        box((.80 * sx, -.2, .48), (.08, 2.6, .76), das, parent, .03)
        # jok depan
        organic([('c', (.36 * sx - .17, -.18, .50), (.36 * sx + .17, -.18, .50), .10, .10), ('c', (.36 * sx - .15, -.36, .62), (.36 * sx - .13, -.46, 1.02), .085, .075), ('c', (.36 * sx + .15, -.36, .62), (.36 * sx + .13, -.46, 1.02), .085, .075), ('c', (.36 * sx, -.37, .6), (.36 * sx, -.48, 1.02), .09, .08)], .016, kain, parent, 8)
        organic([('c', (.36 * sx - .08, -.50, 1.20), (.36 * sx + .08, -.50, 1.20), .058, .058)], .01, kain, parent, 6)
        for d in (-.05, .05): tube([(.36 * sx + d, -.49, 1.05), (.36 * sx + d, -.50, 1.17)], .006, mat('krom', (.6, .6, .6), .14, metal=1), parent)
    box((0, -.52, 1.475), (1.36, 1.62, .05), plf, parent, .02)
    box((0, -.3, .24), (1.6, 2.8, .08), das, parent, 0); box((0, .82, .45), (1.6, .1, .7), das, parent, .02)
    organic([('c', (0, -.45, .58), (0, .0, .56), .085, .075), ('c', (0, 0, .50), (0, .62, .62), .085, .11)], .012, das, parent, 6)
    tube([(0, .20, .60), (0, .19, .76)], .009, mat('krom', (.6, .6, .6), .14, metal=1), parent); ball((0, .19, .78), (.024, .024, .03), hit, parent, 3)
    organic([('c', (-.6, -1.32, .55), (.6, -1.32, .55), .12, .12), ('c', (-.6, -1.48, .72), (.6, -1.56, .98), .10, .09), ('c', (-.6, -1.5, .98), (.6, -1.5, .72), .10, .09), ('c', (-.6, -1.55, 1.0), (.6, -1.55, 1.0), .08, .08)], .02, kain, parent, 10)
    return st

def supir(parent):
    baju = mat('kemeja', (.06, .075, .085), .8, bump=.4, bscale=30); kul = mat('kulit_manusia', (.30, .17, .11), .5, sss=.1); rb = mat('rambut_supir', (.008, .007, .006), .6, bump=1, bscale=160)
    B = [('c', (.36, -.26, .62), (.36, -.30, .98), .15, .16), ('c', (.20, -.27, 1.05), (.52, -.27, 1.05), .075, .075)]
    for sx in (-1, 1): B += [('c', (.36 + .18 * sx, -.26, 1.03), (.36 + .235 * sx, -.02, .84), .062, .048), ('c', (.36 + .235 * sx, -.02, .84), (.36 + .16 * sx, .34, .97), .046, .034)]
    organic(B, .012, baju, parent, 7)
    for sx in (-1, 1): organic([('c', (.36 + .16 * sx, .34, .97), (.36 + .165 * sx, .43, .985), .032, .036), ('c', (.36 + .185 * sx, .45, 1.0), (.36 + .16 * sx, .49, 1.0), .018, .016)], .006, kul, parent, 4)
    h = empty('kepala_supir', (.36, -.25, 1.28), parent)
    organic([('c', (0, -.01, -.17), (0, 0, -.06), .052, .052), ('s', (0, .015, 0), (.072, .092, .108)), ('s', (.074, .0, -.01), (.012, .02, .03)), ('s', (-.074, .0, -.01), (.012, .02, .03))], .007, kul, h, 4)
    organic([('s', (0, -.012, .025), (.082, .098, .102)), ('s', (0, -.03, -.03), (.074, .075, .06))], .006, rb, h, 3)
    return h

def spion(parent, loc=(0, .43, 1.345), w=.145, h=.052):
    """Kaca spion tengah; normal dihitung supaya kamera melihat titik target lewat pantulan."""
    s = empty('spion', loc, parent); hit = mat('plastik', (.02, .02, .022), .4)
    kaca = mat('cermin', (.86, .90, .90), .012, metal=1, fog=False)
    def se(a, b, y, n=72, e=3.2):
        r = []
        for i in range(n):
            t = 2 * math.pi * i / n; c, d = math.cos(t), math.sin(t); r.append((a * math.copysign(abs(c) ** (2 / e), c), y, b * math.copysign(abs(d) ** (2 / e), d)))
        return r
    n = 72; mesh('kaca', se(w, h, -.012), [tuple(range(n))], kaca, s, False)
    rings = [se(w, h, -.0125), se(w + .006, h + .006, -.016), se(w + .010, h + .010, -.008), se(w + .006, h + .006, .015), se(w * .7, h * .6, .03)]
    V = [p for q in rings for p in q]; F = [(k * n + i, (k + 1) * n + i, (k + 1) * n + (i + 1) % n, k * n + (i + 1) % n) for k in range(4) for i in range(n)] + [tuple(range(4 * n, 5 * n))]
    mesh('bingkai', V, F, hit, s); tube([(0, .03, .01), (0, .07, .05), (0, .10, .10)], .011, hit, s)
    return s

def aim_mirror(sp, cam_l, tgt_l):
    m = Vector(sp.location); n = ((Vector(cam_l) - m).normalized() + (Vector(tgt_l) - m).normalized()).normalized()
    sp.rotation_euler = n.to_track_quat('-Y', 'Z').to_euler()

# ---------- kamera ----------
class Cam:
    def __init__(s, lens, parent=None, fstop=None):
        d = bpy.data.cameras.new('cam'); d.lens = lens; d.sensor_fit = 'VERTICAL'; d.sensor_height = 36; d.clip_start = .01; d.clip_end = 400
        s.o = bpy.data.objects.new('cam', d); bpy.context.scene.collection.objects.link(s.o); s.o.parent = parent; bpy.context.scene.camera = s.o
        if fstop: d.dof.use_dof = True; d.dof.aperture_fstop = fstop
        s.d = d
    def at(s, loc, tgt, focus=None):
        s.o.location = loc; s.o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); s.o.rotation_euler.y = 0
        s.d.dof.focus_distance = focus or (Vector(tgt) - Vector(loc)).length
def teks(s, size, m, parent, loc):
    c = bpy.data.curves.new('teks', 'FONT'); c.body = s; c.size = size; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.extrude = .004; c.offset = size * .018
    o = link(bpy.data.objects.new('teks', c), parent, m); o.location = loc; o.rotation_euler = (math.pi / 2, 0, 0); return o
def papan(y):
    p = empty('papan', (0, y, 3.92)); hj = mat('papan_hijau', (.008, .10, .045), .38, color2=(.006, .045, .022), nscale=2.5, bump=.1); pt = mat('papan_putih', (.70, .72, .68), .4, color2=(.38, .37, .31), nscale=4)
    box((0, 0, 0), (4.1, .06, 1.15), pt, p, .03); box((0, -.012, 0), (4.0, .06, 1.05), hj, p, .03)
    teks('TEROWONGAN', .36, pt, p, (0, -.048, .24)); teks('CASABLANCA', .46, pt, p, (0, -.048, -.20))
    for x in (-1.6, 1.6): tube([(x, .05, .5), (x, .05, 1.1)], .03, mat('besi', (.16, .17, .17), .42), p)
    light('AREA', (0, y - 1.9, 3.0), 42, (.75, 1, .88), 1.4, sy=.3, target=(0, y, 3.95), gl=False)
def shake(t, a): return (a * noise1(t * 1.6, 1), a * noise1(t * 1.4, 2))
def mix(a, b, k): return tuple(p + (q - p) * k for p, q in zip(a, b))
def kedip(t, seed=0, p=.22):
    r = random.Random(int(t * 15) * 31 + seed).random(); return .15 if r < p * .5 else .5 if r < p else 1

# ---------- shot: fungsi mengembalikan update(t, d) dengan t detik, d durasi ----------
def s02a():      # meluncur di sepanjang dinding & marka kuning
    T = Tunnel(); papan(15.2); c = Cam(27)
    def u(t, d):
        y = t * 1.35; a, b = shake(t, .012); c.at((1.9 + a, y - 1, 1.05 + b), (.35, 15, 2.55)); T.flicker(lambda i: kedip(t, i) if i == 8 else 1)
    return u
def s02b():      # motor sendirian dari belakang
    T = Tunnel(lights=(-12, 66)); m = empty('motor', (0, 0, 0)); M = motor(m); c = Cam(34)
    def u(t, d):
        y = 7.5 * t; m.location = (.55 + .10 * math.sin(t * 1.1), y, .008 * abs(noise1(t * 9, 3))); m.rotation_euler.y = .02 * math.sin(t * 1.1 + 1.5)
        for w in M['w']: w.rotation_euler.x = -y / .29
        M['head'].rotation_euler = (0, 0, .30 * ease((t - 1.2) / .5) - .30 * ease((t - 2.4) / .5))
        a, b = shake(t, .02); c.at((1.15 + a, y - 3.5 + .28 * t, 1.10 + b), (.35, y + 2.5, 1.18), 3.6)
    return u
def s02c():      # close-up ibu jari menekan klakson
    T = Tunnel(lights=(-12, 66)); r = empty('stang', (0, 0, 0)); hit = mat('plastik', (.02, .02, .022), .4); krom = mat('krom', (.6, .6, .6), .14, metal=1); kart = mat('karet', (.016, .016, .016), .75, bump=.6, bscale=300)
    kul = mat('sarung', (.16, .075, .035), .58, bump=.14, bscale=130, color2=(.085, .038, .018), nscale=22); jk = mat('jaket', (.035, .05, .075), .62, color2=(.02, .028, .045), nscale=9, bump=.5, bscale=16)
    # stang kiri, tangan menggenggam dari belakang (kamera di sisi pengendara)
    tube([(-.24, 0, 0), (-.05, 0, 0)], .0175, kart, r); torus(.018, .006, kart, r, (-.055, 0, 0), 'X', 40, 10); ball((-.245, 0, 0), (.012, .021, .021), hit, r, 3); tube([(-.05, 0, 0), (.09, .005, 0), (.20, .03, -.01)], .012, krom, r)
    organic([('c', (-.030, 0, -.004), (.030, 0, -.004), .026, .026), ('c', (-.02, -.012, -.016), (.02, -.012, -.016), .017, .017)], .003, hit, r, 4)
    btn = ball((-.018, -.030, -.014), (.0095, .006, .0095), mat('tombol', (.55, .32, .02), .35, emit=(1, .5, .05), power=.25), r, 4); ball((.012, -.030, .006), (.008, .006, .006), mat('tombol2', (.4, .4, .4), .4), r, 3); box((.012, -.030, -.016), (.018, .012, .007), mat('tombol2', (.4, .4, .4), .4), r, .002)
    tube([(-.03, .03, .004), (-.10, .075, .0), (-.22, .080, -.004)], .006, krom, r)
    P = [('c', (-.135, -.085, .004), (-.130, -.030, .016), .029, .034), ('c', (-.165, -.032, .016), (-.090, -.030, .016), .022, .024)]
    for k in range(4):
        x = -.082 - k * .0235; q = [.0108, .0112, .0106, .0094][k]
        P += [('c', (x, -.026, .024), (x, .012, .0315), q + .001, q), ('c', (x, .012, .0315), (x, .033, .012), q, q * .95), ('c', (x, .033, .012), (x - .001, .024, -.018), q * .95, q * .85)]
    organic(P, .0022, kul, r, 5, 'tangan')
    th = empty('jempol', (-.092, -.040, .014), r)
    organic([('c', (-.012, .002, .0), (.024, -.004, .000), .0155, .0125), ('c', (.024, -.004, .000), (.060, .000, -.010), .0122, .0098)], .0018, kul, th, 4, 'jempol')
    organic([('c', (-.140, -.105, .0), (-.17, -.30, -.05), .036, .052)], .006, jk, r, 5)
    r.location = (-.55, 0, 1.03); light('AREA', (-.2, -.35, 1.45), 3.2, GREEN, .25, target=(-.62, -.02, 1.03)); light('AREA', (-.95, .4, 1.35), 5, WARM, .2, target=(-.62, 0, 1.03)); light('POINT', (-.42, .12, 1.06), .35, (.3, .8, 1), .02)
    c = Cam(47, fstop=2.2); world = [o for o in bpy.context.scene.objects if o.parent is None and o not in (r, c.o) and not (o.type == 'LIGHT' and o.location.z < 2)]
    y0 = [o.location.y for o in world]
    def u(t, d):
        y = 6 * t
        for o, q in zip(world, y0): o.location.y = q - (y % 24)
        p = max(math.exp(-((t - k) / .10) ** 2) for k in (1.35, 1.95, 2.55)) if t else 0      # "klakson" ± detik 1,35
        th.rotation_euler = (0, .05 + .13 * p, -.20 + .30 * p); btn.location.y = -.030 + .003 * p
        a, b = shake(t, .0016); k = t / d; c.at((-.52 + a, -.47 + .06 * k, 1.20 + b), (-.612, 0, 1.020), .47 - .05 * k)
    return u
def s02d():      # dari atas: motor lewat
    T = Tunnel(lights=(-12, 30)); m = empty('motor'); M = motor(m); c = Cam(25); light('AREA', (.6, .6, 4.2), 60, GREEN, .8, m, target=(0, -.1, 1), gl=False)
    def u(t, d):
        y = 5.2 + 3.6 * t; m.location = (-.5 + .06 * math.sin(t * 2), y, 0)
        for w in M['w']: w.rotation_euler.x = -y / .29
        c.at((.15, 1.6 + 2.7 * t, 4.5), (-.25, 7.0 + 3.1 * t, 0))
    return u
def s05a():      # POV motor maju ke sudut gelap
    T = Tunnel(lights=(-12, 26), dead=range(9, 30)); c = Cam(24); k = Kunti((4.4, 25.5, .28), -.15, eye=4, hair=5000); kl = light('AREA', (3.4, 23.6, 3.6), 0, GREEN, .5, target=(4.4, 25.5, 1.1)); L = light('SPOT', (0, 0, 1), 5200, (1, .86, .62), .06, angle=48, blend=.8)
    def u(t, d):
        y = 4.6 * t; a, b = shake(t, .03); c.at((1.2 + a, y, 1.45 + b), (1.9, y + 12, 1.45)); L.location = (1.2, y + .5, .95); L.rotation_euler = (Vector((1.6, y + 14, .3)) - Vector(L.location)).to_track_quat('-Z', 'Y').to_euler(); T.flicker(lambda i: kedip(t, i, .3) if i in (7, 8) else 1); k.update(t); kl.data.energy = 70 * (kedip(t, 4, .5) if t > 1.5 else 0)
    return u
def s05b():      # dari balik tiang: sosok di trotoar
    T = Tunnel(lights=(-6, 22), dead=(9, 10), power=50); k = Kunti((4.55, 9.6, .30), -.22, wind=.8, eye=3); c = Cam(34)
    light('AREA', (3.1, 8.6, 4.2), 46, GREEN, .5, target=(4.55, 9.6, 1.1)); light('AREA', (4.2, 11.6, 2.6), 26, (.6, .85, 1), .4, target=(4.55, 9.6, 1.2), gl=False)
    def u(t, d):
        k.update(t + 1); a, b = shake(t, .01); q = ease(t / d); c.at((4.45 - .62 * q + a, 4.35 + .35 * q, 1.42 + b), (4.50 - .1 * q, 9.6, 1.18), 5.2); T.flicker(lambda i: kedip(t, i, .3) if i == 6 else 1)
    return u
def s05c():      # medium: mendekat, kepala menyentak, tangan terangkat
    T = Tunnel(lights=(-6, 28), dead=(9, 10), power=50); k = Kunti((4.3, 9.6, .26), -.10, wind=1.2, eye=3); c = Cam(40, fstop=2.8)
    light('AREA', (2.9, 7.8, 3.3), 40, GREEN, .5, target=(4.3, 9.6, 1.3)); light('AREA', (4.4, 11.6, 2.7), 36, (.6, .85, 1), .35, target=(4.3, 9.6, 1.4)); light('AREA', (3.6, 7.2, .5), 4, WARM, .6, target=(4.3, 9.6, 1.2))
    def u(t, d):
        tw = math.exp(-((t - 1.7) / .07) ** 2) - .8 * math.exp(-((t - 1.95) / .08) ** 2) + .9 * math.exp(-((t - 3.6) / .07) ** 2)
        k.update(t + 1, tw, .62 * ease((t - 1.9) / 2.6), .16 * ease((t - 1) / 3)); q = ease(t / d); a, b = shake(t, .006)
        k.root.location.y = 9.6 - .35 * q; c.at((4.05 + a, 7.15 + .35 * q, 1.48 + b), (4.27, 9.5, 1.38), 2.25 - .6 * q)
    return u
def s05d():      # wajah menerjang
    T = Tunnel(lights=(-6, 28), dead=(9, 10), power=40); k = Kunti((4.2, 9.6, .2), 0, wind=1.4, mouth=1.25, eye=4.5, reach=.0); c = Cam(46, fstop=4)
    light('AREA', (3.4, 8.5, 2.5), 11, GREEN, .35, target=(4.2, 9.6, 1.65)); light('AREA', (4.7, 10.9, 2.3), 22, (.6, .85, 1), .3, target=(4.2, 9.6, 1.7)); light('AREA', (4.3, 8.7, 1.05), 1.6, (1, .5, .35), .3, target=(4.2, 9.5, 1.65))
    def u(t, d):
        z = 1 - math.exp(-t * 9); sh = .010 * math.exp(-t * 2.2); k.update(t * 1.5 + 1, .35 * math.sin(t * 38) * math.exp(-t * 3), None, .06 * math.sin(t * 1.3)); k.hd.rotation_euler.x += .06
        dist = 1.15 - .52 * z - .05 * t; c.at((4.2 + sh * math.sin(t * 71), 9.59 - .09 - dist, 1.69 + sh * math.cos(t * 63)), (4.2, 9.5, 1.645), dist)
    return u
def _mobil(lights=(-12, 60), v=7, **kw):
    T = Tunnel(lights=lights, **kw); car = empty('mobil'); kabin(car); L = light('SPOT', (.0, 1.6, .7), 1400, (1, .88, .68), .1, car, target=(0, 14, .1), angle=70, blend=.8)
    light('AREA', (0, .5, 1.05), .35, (.4, .85, 1), .3, car, target=(0, -.5, 1.1), gl=False)
    return T, car
def s06a():      # kabin dari kursi belakang
    T, car = _mobil(); h = supir(car); sp = spion(car); c = Cam(25, car)
    aim_mirror(sp, (-.06, -1.05, 1.22), (.1, -1.6, 1.0))
    light('AREA', (-.3, -.7, 1.40), .9, GREEN, .3, car, target=(.36, 0, 1.1), gl=False)
    def u(t, d):
        car.location = (-.2, 6.5 * t, .02 * abs(noise1(t * 5))); a, b = shake(t, .004); h.rotation_euler = (0, 0, .22 * ease((t - 4.2) / .8))
        c.at((-.06 + a, -1.12 + .12 * t / d, 1.22 + b), (.17, 1, 1.085))
    return u
def _spion(ghost):
    T, car = _mobil(lights=(-34, 40)); sp = spion(car); c = Cam(43, car, 8)
    light('AREA', (0, .15, 1.0), .22, GREEN, .25, car, target=(0, .43, 1.34), gl=False)
    # tasbih menggantung
    ks = mat('kayu', (.09, .035, .015), .35, coat=.5); g = empty('tasbih', (0, .47, 1.30), car)
    for i in range(33):
        t = i / 33 * 2 * math.pi; ball((.028 * math.sin(t), 0, -.10 + .085 * math.cos(t)), .0052, ks, g, 2)
    tube([(0, 0, -.185), (0, 0, -.215)], .005, ks, g)
    return T, car, sp, c, g
def s06b():      # spion: jalan belakang kosong
    T, car, sp, c, g = _spion(False)
    light('AREA', (0, -.8, 1.42), 1.6, GREEN, .5, car, target=(0, -1.5, .9), gl=False)
    def u(t, d):
        car.location = (-.2, 30 + 6 * t, .012 * abs(noise1(t * 5))); a, b = shake(t, .0015); cl = (.10 + a, -.12 + .06 * t / d, 1.27 + b); g.rotation_euler = (.12 * math.sin(t * 2.4), .10 * math.sin(t * 2), .5 * math.sin(t * .7))
        aim_mirror(sp, cl, (0, -1.65, 1.13)); c.at(cl, (0, .43, 1.318), 1.7)
    return u
def s06c():      # spion: pocong di kursi belakang
    T, car, sp, c, g = _spion(True); p = Pocong((.02, -1.20, -.36), math.pi, car, eye=8)
    a1 = light('AREA', (.35, -.72, 1.36), 2.6, GREEN, .25, car, target=(.02, -1.2, 1.12), gl=False); light('AREA', (-.4, -1.55, 1.38), 2.0, (.6, .85, 1), .2, car, target=(.02, -1.2, 1.1), gl=False)
    def u(t, d):
        car.location = (-.2, 40 + 6 * t, .012 * abs(noise1(t * 5))); a, b = shake(t, .0022); q = ease(t / d); cl = (.085 + a, -.12 + .15 * q, 1.285 + b); g.rotation_euler = (.12 * math.sin(t * 2.4), .10 * math.sin(t * 2), .5 * math.sin(t * .7))
        p.update(t, .05 * math.sin(t * 1.5)); a1.data.energy = 2.6 * kedip(t, 5, .25); aim_mirror(sp, cl, (.02, -1.29, 1.15)); c.at(cl, (0, .43, 1.332), 1.5)
    return u
def s06d():      # menghadap belakang: pocong di antara jok, makin dekat
    T, car = _mobil(lights=(-40, 20)); p = Pocong((0, -1.16, -.38), math.pi, car, eye=9); c = Cam(30, car, 4)
    a1 = light('AREA', (.45, -.10, 1.40), 2.6, GREEN, .25, car, target=(0, -1.0, 1.1), gl=False); light('AREA', (-.45, -1.5, 1.38), 3.2, (.6, .85, 1), .2, car, target=(0, -1.1, 1.15), gl=False); a2 = light('AREA', (0, .1, .80), .5, (1, .55, .35), .3, car, target=(0, -1, 1.1), gl=False)
    def u(t, d):
        car.location = (-.2, 50 + 7 * t, .015 * abs(noise1(t * 5))); off = .85 < t < 1.02; k = 0 if off else 1 if t < .85 else 1.15
        p.root.location = (0, -1.16 if t < .95 else -.74 + .06 * (t - .95), -.38 if t < .95 else -.36); p.update(t, .06 * math.sin(t * 2.1))
        a1.data.energy = 2.6 * k * kedip(t, 3, .2); a2.data.energy = .5 * k; T.flicker(lambda i: .05 if off else 1); a, b = shake(t, .004); c.at((.04 + a, .30, 1.20 + b), (0, -1, 1.13), 1.35 if t < .95 else .93)
    return u

SHOTS = {f.__name__: f for f in (s02a, s02b, s02c, s02d, s05a, s05b, s05c, s05d, s06a, s06b, s06c, s06d)}
