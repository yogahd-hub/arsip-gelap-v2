"""Jangan Dihitung: set dasar semua part.
Tokoh: tari, karso, gilang, nia, wahyu, putri, danu, lala(part), ibu_g (berkas jd1/tokoh.blend, jangan dibuat ulang).
Kelas(x -2.4..2.4, y 0..7; papan tulis di y=7; pintu + dua jendela di x=-2.4), Halaman (sekolah muka -y di y=9, bambu di belakang dan kiri), Kamar_ (kamar Tari), Hutan.
Lengan = lengan pucat panjang; Absen = buku absen bergambar; ketukan bambu: bambu.py -> bambu1.wav."""
import os, sys, math, json, random, importlib.util
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); DJ = os.path.join(B, 'jd1'); TJ = DJ + '/tokoh.blend'
def _muat(nama, set_):
    if nama not in sys.modules: sp = importlib.util.spec_from_file_location(nama, f'{B}/{set_}/scenes.py'); m_ = importlib.util.module_from_spec(sp); sys.modules[nama] = m_; sp.loader.exec_module(m_)
    return sys.modules[nama]
_muat('ibu_p5', 'ibupulang5'); from ibu_p5 import W, ucap, ucap_tokoh, lirik, muka, muka_k, arah, cengkeram, isi, kd, yaw, titik, muat, bk, KN, BR, BU
import kit, bpy, bmesh, numpy as np; from kit import *; from alat import *; from manusia import Manusia; from mathutils import Vector, Matrix
import perabot as P, tempat as TP; from orang import orang; from pose import sikap, tatap, wajah, gerak, jalan, lepas, laju; from hantu import poni, topeng_kulit, kuku
from perabot import bahan, Rakit; from ruang import suasana
pi, sin, cos = math.pi, math.sin, math.cos; UP = Vector((0, 0, 1)); PG = (.90, .95, 1.0); SR = (1, .62, .34); NE = (.80, .93, 1.0)
def upd(): bpy.context.view_layer.update()
def rencana(set_):
    p = os.path.join(B, set_, 'rencana.json'); D = {x['id']: x['n'] / 30 for x in json.load(open(p))['shots']} if os.path.exists(p) else {}; return lambda nm, lain=3.0: D.get(nm, lain)
# ---------- tokoh
def _kepang(n, akar, arah_, pj, tebal=.0125, pita=(.02, .02, .022), nk=11):
    """Satu kepang tiga untai, ikut kepala. akar = titik ruang badan diam; arah_ = lengkung ke bawah."""
    e = empty('kepang'); e['tempel'] = 1; c = n.hr[0]['ob'].data.materials[0]; m = mat('kepang_' + n.n, (.012, .010, .009), .42, color2=(.030, .024, .020), nscale=90, stretch=(1, 1, .12), bump=.6, bscale=220); a = Vector(akar); N = 60
    for q in range(3):
        T = []
        for i in range(N): u = i / (N - 1); w = u * nk * pi * .66 + q * 2 * pi / 3; r = tebal * (1 - .45 * u); T.append(tuple(a + Vector(arah_(u)) + Vector((r * 1.15 * cos(w), r * .62 * sin(2 * w), 0)) + Vector((0, 0, -pj * u))))
        tube(T, tebal * .72, m, e, 8, [1 - .42 * i / (N - 1) for i in range(N)])
    b = a + Vector(arah_(1)) + Vector((0, 0, -pj)); torus(tebal * .52, .0045, mat('pita_' + n.n, pita, .6), e, tuple(b), 'Z', 18, 8); ball(tuple(b - UP * .016), (.0085, .0075, .020), m, e, 3); return e
def _ikut_kepala(n, E):
    asli = n.rambut
    def f(t=0, angin=.3): asli(t, angin); upd(); [tempel(n, 'head', e) for e in E]
    n.rambut = f; f(0); return n
def tari(loc=(0, 0, 0), rz=0):
    n = orang('tari', loc, rz, berkas=DJ); H = n.m; e = empty('ikat'); e['tempel'] = 1; m = mat('ikat_t', (.014, .012, .011), .42, color2=(.034, .027, .022), nscale=80, stretch=(1, 1, .1), bump=.5, bscale=200); y = H['cy'] + H['b'] * 1.10; z = H['ez'] + .045
    torus(.013, .0055, mat('karet_t', (.10, .16, .24), .7), e, (0, y + .004, z), 'Y', 20, 8); ball((0, y + .018, z - .012), (.019, .016, .022), m, e, 3); tube([(0, y + .018, z - .010), (0, y + .034, z - .045), (0, y + .034, z - .10), (0, y + .024, z - .165)], .017, m, e, 10, [1, 1.05, .8, .25]); return _ikut_kepala(n, [e])
def karso(loc=(0, 0, 0), rz=0):
    n = orang('karso', loc, rz, berkas=DJ)
    for h in n.hr:
        if h['j'] == 'kumis': o = h['ob']; a = o.data.attributes['radius']; w = np.empty(len(a.data), np.float32); a.data.foreach_get('value', w); w = w.reshape(-1, h['K']); w *= .42; w[::2] = 0; a.data.foreach_set('value', w.ravel())
    return n
def gilang(loc=(0, 0, 0), rz=0, **k): return orang('gilang', loc, rz, berkas=DJ, **k)
def nia(loc=(0, 0, 0), rz=0, **k): return orang('nia', loc, rz, berkas=DJ, **k)
def wahyu(loc=(0, 0, 0), rz=0, **k): return orang('wahyu', loc, rz, berkas=DJ, **k)
def putri(loc=(0, 0, 0), rz=0, **k): return orang('putri', loc, rz, berkas=DJ, **k)
def danu(loc=(0, 0, 0), rz=0, **k):
    n = orang('danu', loc, rz, berkas=DJ, **k); n.nempel = []; poni(n, 900, (.085, .118), 2, 1); asli = n.rambut
    def f(t=0, angin=.3): asli(t, angin); upd(); [tempel(n, b, o) for b, o in n.nempel]
    n.rambut = f; return n
def ibu_g(loc=(0, 0, 0), rz=0):
    n = orang('ibu_g', loc, rz, berkas=DJ); H = n.m; e = empty('gelung'); e['tempel'] = 1; m = mat('gelung_m', (.014, .012, .011), .45, color2=(.032, .026, .022), nscale=60, stretch=(1, 6, 1), bump=.5, bscale=80); y = H['cy'] + H['b'] * .98; z = H['ez'] + .005; ball((0, y, z), (.046, .034, .042), m, e, 4); [torus(.030 + .006 * i, .0085, m, e, (0, y + .012 + .007 * (2 - i), z), 'Y', 28, 10) for i in range(2)]; return _ikut_kepala(n, [e])
def potong_lengan(n, f):
    """Lengan baju berakhir di fraksi f lengan bawah (1 = pergelangan, 0 = siku). Pinggirnya digulung sedikit supaya ada tebalnya."""
    Bn = n.r.data.bones; L = [n.o['baju']] + [q for q in getattr(n, 'tabrak', []) if q.data is not n.o['baju'].data and 'lowerarm_l' in q.vertex_groups]
    for o in L[:1]:
        b = bmesh.new(); b.from_mesh(o.data); dl = b.verts.layers.deform.active; gi = {g.index: g.name for g in o.vertex_groups}
        for k in 'lr':
            a, c = Bn['lowerarm_' + k].head_local, Bn['hand_' + k].head_local; ax = (c - a).normalized(); p = a.lerp(c, f); S = {v for v in b.verts if sum(w for i, w in v[dl].items() if gi.get(i, '').endswith('_' + k) and gi[i].split('_')[0] in ('upperarm', 'lowerarm', 'hand', 'lowerarm', 'upperarm')) > .5 and (v.co - a).dot(ax) > -.12}
            F = [q for q in b.faces if all(v in S for v in q.verts)]; G = list({x for q in F for x in (*q.verts, *q.edges, q)}, ) if F else []
            if G: bmesh.ops.bisect_plane(b, geom=G, plane_co=p, plane_no=ax, clear_outer=True)
        b.to_mesh(o.data); b.free()
def lala(loc=(0, 0, 0), rz=0, part=1, **kw):
    """Lengan bajunya makin pendek tiap part: 1 di atas pergelangan, 2 setengah lengan bawah, 3 di siku, 5 di bahu (kependekan sampai lengan pendek)."""
    n = orang('lala_k', loc, rz, berkas=DJ, **kw); f = {1: .56, 2: .36, 3: .06}.get(part)
    if f is not None:
        with bpy.data.libraries.load(TJ) as (a, b): b.objects = [o for o in a.objects if o == 'lala.baju']
        src = b.objects[0]; o = n.o['baju']; me = src.data; ms = [m for m in o.data.materials]; o.data = me; me.materials.clear(); [me.materials.append(m) for m in ms]; bpy.data.objects.remove(src)
        if len(o.vertex_groups) == 0: raise RuntimeError('bobot baju hilang')
        potong_lengan(n, f)
    H = n.m; hS = H['hS']; E = [_kepang(n, (q * H['a'] * .92, H['cy'] + H['b'] * .42, H['ez'] - .052 * hS), lambda u, q=q: (q * (.012 + .030 * sin(min(1, u * 1.6) * pi / 2)), -.115 * u ** .8, 0), .215) for q in (-1, 1)]; return _ikut_kepala(n, E)
ANAK = dict(gilang=gilang, nia=nia, wahyu=wahyu, putri=putri, danu=danu, lala=lala)
# ---------- sikap ringkas
def siap(n, t, x=None, y=None, rz=None, gaya='biasa'):
    n.r.rotation_euler.x = n.r.rotation_euler.y = 0
    if gaya == 'biasa':
        lepas(n); n.diam(t); n.r.location.z = n.z; [n.rileks(k) for k in 'lr']
        if x is not None: n.r.location.x, n.r.location.y = x, y
        if rz is not None: n.r.rotation_euler.z = rz
        if n.umur >= 60: n.putar('spine_01', 5); n.putar('spine_02', 6); n.putar('spine_03', 5); n.kepala(x=-8)
    else: sikap(n, 'berdiri', t, di=None if x is None else (x, y), rz=rz, gaya=gaya)
    upd()
def pandang(n, tuju, q=1.0): tatap(n, tuisi(tuju), q); upd()
def tuisi(p): return tuple(p) if len(p) == 3 else (*p, 1.2)
def kepala_(n, dz=.08): return titik(n, 'head', False) + UP * dz
def tgn(n, k, p, F, N, siku=None, gaya='rileks', **kw):
    upd(); q = 1 if k == 'l' else -1; m = n.letak(k, p, F, N, siku=siku if siku is not None else arah(n, (.7 * q, .3, -.8))); g = getattr(n, gaya); g(k, **kw) if gaya != 'tunjuk' else g(k); return m
# ---------- lengan pucat
class Lengan:
    """Tangan pucat berjari panjang + lengan mulus sepanjang jalur. letak(M, jalur): M = matriks telapak dunia (kolom F, S, N seperti Tangan.telapak), jalur = titik dunia dari pergelangan sampai ujung jauh."""
    def __init__(s, k='r', besar=1.18, jari=1.42, tebal=.034, nk=140, kuku_=.010):
        s.k = k; h = s.h = orang('tangan', (0, 0, 0), 0, berkas=DJ); s.tb = tebal; h.r.scale = (besar * h.r.scale.x,) * 3; s.sk = h.r.scale.x; [setattr(o, 'hide_render', True) for q, o in h.o.items() if q != 'kulit']; [setattr(q['ob'], 'hide_render', True) for q in h.hr]
        o = h.o['kulit']; g = o.vertex_groups.new(name='sisa'); nm = {q.index: q.name for q in o.vertex_groups}; Bn = h.r.data.bones; a, c = Bn['lowerarm_' + k].head_local, Bn['hand_' + k].head_local; ax = (c - a).normalized(); s.ax = ax; JR_ = ('index', 'middle', 'ring', 'pinky', 'thumb')
        for v in o.data.vertices:
            w = sum(q.weight for q in v.groups if nm[q.group].endswith('_' + k) and nm[q.group].split('_')[0] in JR_ + ('hand', 'lowerarm')); w > .5 and (v.co - c).dot(ax) > -.10 and g.add([v.index], 1, 'REPLACE')
        m = o.modifiers.new('sisa', 'MASK'); m.vertex_group = 'sisa'; o.modifiers.move(len(o.modifiers) - 1, 0)
        for j in JR_:
            for i in ('01', '02', '03'): b = Bn[f'{j}_{i}_{k}']; b.inherit_scale = 'ALIGNED' if i != '01' else 'FULL'
            h.r.pose.bones[f'{j}_01_{k}'].scale = (1, jari if j != 'thumb' else 1.18, 1)
        if kuku_:
            kk = mat('kuku_pucat', (.20, .17, .13), .35, coat=.3)
            for j in JR_:
                b = Bn[f'{j}_03_{k}']; p0, p1 = b.head_local, b.tail_local; d = (p1 - p0).normalized(); e = empty('kuku'); e['tempel'] = 1; tube([(0, -.012, 0), (0, kuku_ * .4, .0004), (0, kuku_, .0002)], .0042 if j != 'pinky' else .0036, kk, e, 8, [1.0, .85, .15]); s.__dict__.setdefault('kk', []).append((b.name, e))
        s.m = o.data.materials[0]; s.nk = nk; s.nu = 18; s.o = mesh('lengan_pucat', np.zeros((nk * s.nu, 3)), [(i * s.nu + j, i * s.nu + (j + 1) % s.nu, (i + 1) * s.nu + (j + 1) % s.nu, (i + 1) * s.nu + j) for i in range(nk - 1) for j in range(s.nu)], mat('lengan_p', (.40, .385, .345), .46, color2=(.33, .32, .29), nscale=16, sss=.12, bump=.14, bscale=120, coat=.08)); s.o['tempel'] = 1; o['tempel'] = 1
        s.c0 = c
    def curl(s, a=30, jempol=20): s.h.jari(s.k, a, jempol)
    def letak(s, M, jalur, q=1.0, ujung=None):
        """q = seberapa jauh lengan sudah terjulur (0..1, dihitung dari pangkal)."""
        h = s.h; h.r.matrix_basis = Matrix.Diagonal((s.sk, s.sk, s.sk, 1)); upd(); T = h.telapak(s.k); T3 = Matrix(T); h.r.matrix_basis = (Matrix(M) @ Matrix(T3).normalized().inverted() if 0 else Matrix(M) @ _kaku(T3).inverted()) @ Matrix.Diagonal((s.sk, s.sk, s.sk, 1)); upd()
        X = h.r.matrix_world @ h.r.pose.bones['hand_' + s.k].matrix; w = h.r.matrix_world @ h.r.pose.bones['hand_' + s.k].head; lb = h.r.matrix_world @ h.r.pose.bones['lowerarm_' + s.k].head; ax = (lb - w).normalized(); sk = s.sk; T_ = [w + ax * .018 * sk, w + ax * .10 * sk] + [Vector(p) for p in jalur]; s.garis = C = _halus(T_, s.nk)
        d = np.gradient(C, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]; u0 = np.array(ax.orthogonal().normalized()); U = np.zeros_like(C); r = u0
        for i in range(len(C)): r = r - d[i] * r.dot(d[i]); r = r / np.linalg.norm(r); U[i] = r
        V = np.cross(d, U); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; z = np.clip(L / (.13 * sk), 0, 1); R = s.tb * (.42 + .60 * z ** .7) * (1 + .10 * np.sin(np.clip((L - .1) / .55, 0, 1) * pi)); R = R * (1 - .0) ; a = np.linspace(0, 2 * pi, s.nu, endpoint=False); K = C[:, None] + R[:, None, None] * (np.cos(a)[None, :, None] * U[:, None] + np.sin(a)[None, :, None] * V[:, None]); s.o.data.vertices.foreach_set('co', K.astype(np.float32).ravel()); s.o.data.update()
        for nm, e in getattr(s, 'kk', []): b = h.r.pose.bones[nm]; m_ = _kaku(h.r.matrix_world @ b.matrix); m_.translation = h.r.matrix_world @ b.tail; e.matrix_world = m_ @ Matrix.Diagonal((s.sk, s.sk, s.sk, 1))
    def sembunyi(s, k=True): s.o.hide_render = s.h.o['kulit'].hide_render = bool(k); [setattr(c, 'hide_render', bool(k)) for nm, e in getattr(s, 'kk', []) for c in e.children]
def _kaku(M): q = Matrix(M); a = q.to_3x3(); a = Matrix([list(r) for r in a]); c = [a.col[i].normalized() for i in range(3)]; r = Matrix((c[0], c[1], c[2])).transposed().to_4x4(); r.translation = q.translation; return r
def _halus(T, n):
    X = np.array([tuple(p) for p in T], float); X = np.vstack([2 * X[0] - X[1], X, 2 * X[-1] - X[-2]]); O = []
    for i in range(1, len(X) - 2):
        a, b, c, d = X[i - 1:i + 3]; ta = np.linalg.norm(b - a) ** .5 + 1e-6; tb = np.linalg.norm(c - b) ** .5 + 1e-6; tc = np.linalg.norm(d - c) ** .5 + 1e-6; m1 = (c - b) - tb * ((c - a) / (ta + tb) - (b - a) / ta) * 1; m1 = tb * ((b - a) / ta - (c - a) / (ta + tb) + (c - b) / tb); m2 = tb * ((c - b) / tb - (d - b) / (tb + tc) + (d - c) / tc)
        for u in np.linspace(0, 1, 40, endpoint=i == len(X) - 3): O.append((2 * u ** 3 - 3 * u ** 2 + 1) * b + (u ** 3 - 2 * u ** 2 + u) * m1 + (3 * u ** 2 - 2 * u ** 3) * c + (u ** 3 - u ** 2) * m2)
    O = np.array(O); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(O, axis=0), axis=1))]; k = np.r_[np.linspace(0, min(.30, L[-1] * .3), 26, endpoint=False), np.linspace(min(.30, L[-1] * .3), L[-1], n - 26)]; return np.stack([np.interp(k, L, O[:, i]) for i in range(3)], 1)
def genggam(L, n, k, luar, dari, jalur, q=.92, rapat=1.0, putar=0, tebal=.040):
    """Tangan pucat menggenggam telapak k milik n. luar = arah dunia punggung tangan pucat, dari = arah dunia datangnya lengan (dari tangan n)."""
    upd(); T = n.telapak(k); p = T.translation; N = -Vector(luar).normalized(); F = -Vector(dari); F = (F - N * F.dot(N)).normalized(); L.curl(12 + 46 * rapat, 34 * rapat); tl(L, p - N * tebal * .9 - F * .035, F, N, jalur)
def tl(L, p, F, N, jalur):
    """Letakkan telapak pucat di titik p, jari ke F, telapak menghadap N."""
    F = Vector(F).normalized(); N = Vector(N); N = (N - F * F.dot(N)).normalized(); t = L.h.tg[L.k]; S = F.cross(N); S = S if t['F'].cross(t['N']).dot(t['S']) > 0 else -S; M = Matrix((F, S, N)).transposed().to_4x4(); M.translation = Vector(p); L.letak(M, jalur)
# ---------- buku absen
NAMA = ('Gilang', 'Nia', 'Wahyu', 'Putri', 'Danu', 'Lala')
def halaman_absen(part=1):
    f = f'{DJ}/absen{part}.png'
    if not os.path.exists(f):
        from PIL import Image, ImageDraw, ImageFont, ImageFilter
        W_, H_ = 900, 1260; im = Image.new('RGB', (W_, H_), (206, 196, 168)); g = np.random.default_rng(4); a = np.asarray(im).astype(np.int16) + g.normal(0, 3, (H_, W_, 1)).astype(np.int16); im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); F = lambda s: ImageFont.truetype(DJ + '/tulis.ttf', s); G = ImageFont.truetype(f'{B}/cepat/fonts/Poppins-Bold.ttf', 44); tn = (34, 38, 66)
        d.text((W_ / 2, 74), 'DAFTAR HADIR MURID', font=G, fill=(58, 48, 40), anchor='mm'); [d.line((60, 150 + i * 112, W_ - 60, 150 + i * 112), fill=(120, 104, 84), width=4) for i in range(8)]; [d.line((x, 150, x, 150 + 7 * 112), fill=(120, 104, 84), width=4) for x in (60, 150, 560, 640, 720, 800, W_ - 60)]; d.text((105, 206), 'No', font=G, fill=(58, 48, 40), anchor='mm'); d.text((355, 206), 'Nama', font=G, fill=(58, 48, 40), anchor='mm')
        for i, nm in enumerate(NAMA if part != 5 else NAMA[:5]):
            y = 206 + (i + 1) * 112; d.text((105, y), str(i + 1), font=F(76), fill=tn, anchor='mm')
            if (part == 2 and i == 0): continue
            d.text((182, y - 4), nm, font=F(104), fill=tn, anchor='lm'); [d.line([(x - 18, y), (x - 5, y + 18), (x + 20, y - 24)], fill=tn, width=6) for x in (600, 680)]
        q = Image.new('RGBA', (W_, 260), (0, 0, 0, 0)); e = ImageDraw.Draw(q); e.text((90, 130), f'Jumlah murid: {5 if part in (1, 5) else 4 if part == 2 else 3}', font=F(134), fill=(92, 26, 22, 255), anchor='lm'); q = q.rotate(2.2, resample=Image.BICUBIC); im.paste(q, (0, 975), q); im.save(f)
    return f
def gbr_mat(nama, f, terang_=.62, rough=.85):
    m = bpy.data.materials.get(nama)
    if m: return m
    m = mat(nama, (.4, .4, .4), rough); nt = m.node_tree; N, L = nt.nodes, nt.links; p = next(q for q in N if q.type == 'BSDF_PRINCIPLED'); t = N.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(f); h = N.new('ShaderNodeHueSaturation'); h.inputs['Value'].default_value = terang_; u = N.new('ShaderNodeUVMap'); L.new(u.outputs[0], t.inputs[0]); L.new(t.outputs[0], h.inputs['Color']); L.new(h.outputs[0], p.inputs['Base Color']); return m
class Absen:
    """Buku absen besar. Terbuka: titik asal = tengah jilid, bidang XY, halaman kanan (+x) = daftar nama, atas halaman = +y, muka +z. Tertutup: Absen(tutup=True)."""
    def __init__(s, part=1, tutup=False, w=.185, h=.26):
        s.e = empty('absen'); s.e['tempel'] = 1; s.w, s.h = w, h; ks = mat('sampul_absen', (.105, .028, .024), .6, color2=(.070, .020, .018), nscale=8, bump=.3, bscale=90); kt = mat('kertas_ab', (.42, .39, .31), .9); K = Rakit(s.e)
        if tutup: K.k(ks, 0, 0, .0135, w, h, .003, bv=.001); K.k(ks, 0, 0, -.0135, w, h, .003, bv=.001); K.k(kt, .002, 0, 0, w - .010, h - .010, .024, bv=.001); K.k(ks, -w / 2, 0, 0, .004, h, .030, bv=.001); K.k(kt, 0, .035, .0153, .110, .050, .0006, bv=.0002); [setattr(o, 'name', 'absen_k') or o.__setitem__('tempel', 1) for o in K.jadi('absen')]; q = teks('ABSENSI', .021, mat('tinta_ab', (.03, .02, .02), .7), s.e, (0, .035, .0160), rot=(0, 0, 0)); q['tempel'] = 1; return
        [K.k(ks, q * w / 2, 0, -.004, w, h + .008, .004, bv=.001) for q in (-1, 1)]; [o.__setitem__('tempel', 1) for o in K.jadi('absen')]; U = np.linspace(0, 1, 14); z = lambda u: .001 + .016 * (1 - (1 - np.minimum(1, u * 3.2)) ** 2) * (1 - .5 * u)
        for q, m in ((1, gbr_mat(f'absen_{part}', halaman_absen(part))), (-1, kt)):
            V = [(q * u * (w - .004), b * h / 2, z(u)) for u in U for b in (-1, 1)]; Fc = [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(13)]; o = mesh('halaman', V, Fc if q > 0 else [f[::-1] for f in Fc], m, s.e); o['tempel'] = 1; me = o.data; uv = me.uv_layers.new(name='uv')
            for l in me.loops: i = l.vertex_index; uv.data[l.index].uv = (U[i // 2], i % 2)
    def di(s, u, v, z=.02): """Titik dunia di halaman kanan, u 0..1 dari jilid, v 0..1 dari atas."""; upd(); return s.e.matrix_world @ Vector((u * s.w, s.h / 2 - v * s.h, z))
# ---------- tempat A: kelas
BGK = dict(lala=(.80, 4.35), gilang=(-.80, 4.35), nia=(-.80, 3.02), wahyu=(.80, 3.02), danu=(-.80, 1.69), putri=(.80, 1.69))      # titik kursi
class Kelas:
    """hari 'siang' | 'sore' | 'malam'. bangku=False = kosong di tengah (Part 3). tanpa: 'kanan', 'depan', 'plafon'."""
    def __init__(s, hari='siang', lampu=1.0, tanpa=(), bangku=True, buka=0, isian=1.0, kaca=None, kabut=None):
        s.hari = hari; ml = hari in ('malam', 'gelap'); kc = {'siang': None, 'sore': None}.get(hari); JD = [dict(di='kiri', pos=y, gaya='kaca', ukuran=(1.35, 1.2), sengkang=1.0, warna='cokelat tua', cahaya={'siang': 'siang', 'sore': 'sore', 'malam': 'malam', 'gelap': 'malam'}[hari]) for y in (1.55, 3.75)]
        s.R = R = P_R.Ruang(4.8, 7.0, 3.0, dinding='dua warna', warna=(.40, .37, .28), warna2=(.075, .135, .150), lantai='semen', warna_lantai=(.150, .145, .130), plafon='polos', warna_kayu='cokelat tua', pintu=[dict(di='kiri', pos=6.02, gaya='panel', warna=(.120, .070, .036), ukuran=(.90, 2.05), ayun='luar', gelap=not buka)], jendela=JD, lampu='neon', posisi_lampu=[(0, 2.2), (0, 5.3)], kuat=(.24 if not ml else .60) * lampu, isian=1.6 * isian, hari=hari, tanpa=tanpa, kabut=kabut)
        [setattr(j.sinar.data, 'energy', j.sinar.data.energy * .45) for j in R.jendela if hasattr(j, 'sinar') and not ml]; s.p = R.pintu[0] if R.pintu else None; s.p and buka and (s.p.buka(buka), s.luar(ml)); s.pp = PR.papan_tulis(0, 6.985, 1.62, 0, warna='hijau tua', ukuran=(2.5, 1.15)); s.mg = P.meja(1.32, 5.72, 0, 0, gaya='belajar', warna='cokelat', ukuran=(1.15, .60, .74)); s.kg = P.kursi(1.32, 6.42, 0, 0, gaya='makan', warna='cokelat'); s.lm = P.lemari(2.12, .62, 0, -90, gaya='kayu', warna='cokelat tua', ukuran=(.9, .42, 1.75)) if 'kanan' not in tanpa else None
        P.jam(.0, 6.985, 2.62, gaya='bulat', pukul='07:10' if hari == 'siang' else '10:00'); [P.bingkai(q * 1.75, 6.985, 2.15, ukuran=(.34, .44), warna_gambar=c) for q, c in ((-1, 'krem'), (1, 'abu'))]; s.k, s.m = {}, {}
        if bangku:
            for nm, (x, y) in BGK.items(): s.k[nm] = P.kursi(x, y, 0, 180, gaya='makan', warna='jati', ukuran=(.38, .36, .34) if nm != 'wahyu' else (.44, .58, .34)); s.m[nm] = P.meja(x, y + .52, 0, 0, gaya='belajar', warna='jati', ukuran=(.86, .40, .60))
        if hari == 'siang': light('AREA', (-1.9, 3.0, 2.6), 22 * isian, PG, 1.6, target=(.6, 3.4, .6), gl=False); light('AREA', (.2, 6.4, 2.85), 10 * isian, PG, 1.2, target=(0, 3.6, .8), gl=False)
        elif hari == 'sore': light('AREA', (-1.9, 3.0, 2.4), 30 * isian, SR, 1.4, target=(.6, 3.4, .6), gl=False)
        else: s.bl = light('AREA', (-2.0, 2.7, 2.3), 26 * isian, BU, 1.2, target=(.9, 3.4, .1), gl=False)
    def luar(s, ml):
        """Halaman dan bambu yang terlihat lewat pintu terbuka."""
        TP._tanah(-16, -2.5, -2, 14, rumput=900, benih=3, dekat=12); a = P.pohon(-9.5, 7.5, gaya='bambu', seed=11, tinggi=8); [P.salin(a, x, y, 0, r) for x, y, r in ((-9.0, 5.2, 40), (-10.2, 9.8, 100), (-9.4, 3.0, 200), (-11.5, 6.4, 260), (-11.8, 8.6, 20), (-9.0, 11.6, 90))]; light('AREA', (-6, 3, 6), 160 if ml else 900, BU if ml else PG, 2.5, target=(-8, 6.5, 1), gl=False)
    def anak(s, *nm, rambut=1.0, part=1): return {k: (lala((0, 0, 0), pi, part, rambut=rambut) if k == 'lala' else ANAK[k]((0, 0, 0), pi, rambut=rambut)) for k in nm}
    def duduk(s, n, k, t, **a): sikap(n, 'duduk', t, kursi=s.k[k], **a); upd()
def tangan_meja(n, K, k, sisi='lr', maju=0):
    """Dua tangan di atas meja murid."""
    m = K.m[k]
    for q in sisi: s_ = 1 if q == 'l' else -1; p = Vector(m.titik(0, 0, 0)) + Vector((-s_ * .115, -.115 + maju, m.atas + .024)); tgn(n, q, p, (s_ * .45, 1, 0), (0, 0, -1), siku=(-s_ * .8, -.4, -.1))
def acung(n, k, tinggi=.34, t=0): b = titik(n, 'upperarm_' + k, False); q = 1 if k == 'l' else -1; tgn(n, k, b + arah(n, (.05 * q, -.06, tinggi + .01 * sin(t * 6))), (0, 0, 1), arah(n, (0, -1, 0)), siku=arah(n, (.8 * q, -.3, 0)))
import ruang as P_R, properti as PR
# ---------- tempat B: halaman sekolah
class Halaman:
    """Sekolah satu kelas muka -Y di y=9 (x -3.6..3.6), teras y 7.4..9, pintu x=-2.2, jendela x=.2 dan 2.2; gerbang y=-3.6; hutan bambu y>13 dan x<-7.5; jalan setapak ke hutan di kiri (x -7, y 6). hari 'siang' | 'sore' | 'malam'."""
    def __init__(s, hari='malam', bambu=1.0, rumput=1, gerbang=True, kuat=1.0, jauh=True, seed=5):
        ml = hari == 'malam'; g = random.Random(seed); s.hari = hari; {'malam': lambda: suasana('malam'), 'sore': lambda: suasana('sore'), 'siang': lambda: suasana('siang')}[hari](); s.bl = TP._bulan(hari, (0, 5, 0)); s.bl.data.energy *= kuat
        TP._tanah(-16, 14, -9, 26, rumput=int(2600 * rumput), bersih=lambda x, y: (abs(x) < 4.2 and -3.4 < y < 9.2) or (x < -4 and abs(y - 6.2 - .12 * (x + 4)) < .7) or (abs(x) < .8 and y < 0) or (abs(x) < 3.8 and y > 8), benih=seed, dekat=13)
        K = Rakit(empty('sekolah')); mt, m2 = bahan('tembok', (.40, .37, .28)), bahan('tembok', (.075, .135, .150)); y0, W_, H = 9.0, 7.2, 3.0
        L = [(-2.2, .98, 0, 2.12), (.20, 1.48, 1.12, 2.44), (2.20, 1.48, 1.12, 2.44)]; X = [-W_ / 2]
        for x, w, z0, z1 in L: X += [x - w / 2, x + w / 2]
        X += [W_ / 2]; z_ = .14; [K.k(mt, (a + b) / 2, y0 + .06, H / 2 + z_, b - a, .12, H) for a, b in zip(X[::2], X[1::2])]
        for x, w, z0, z1 in L: K.k(mt, x, y0 + .06, (z1 + H) / 2 + z_, w, .12, H - z1); z0 and K.k(mt, x, y0 + .06, z0 / 2 + z_, w, .12, z0)
        [K.k(m2, (a + b) / 2, y0 - .004, .50 + z_, b - a, .012, 1.0, bv=.002) for a, b in zip(X[::2], X[1::2])]; [K.k(m2, x, y0 - .004, .50 + z_, w, .012, 1.0, bv=.002) for x, w, z0, z1 in L if z0]; K.k(mt, -W_ / 2 + .06, y0 + 2.6, H / 2 + z_, .12, 5.2, H); K.k(mt, W_ / 2 - .06, y0 + 2.6, H / 2 + z_, .12, 5.2, H); K.k(mt, 0, y0 + 5.2, H / 2 + z_, W_, .12, H)
        K.k(bahan('tembok', (.17, .165, .15), rough=.8), 0, y0 - .85, z_ / 2, W_ + .3, 1.8, z_); K.k(bahan('tembok', (.12, .118, .11)), 0, y0 + 2.6, z_ / 2 - .004, W_, 5.2, z_); mk = bahan('kayu', 'cokelat tua'); [K.k(mk, x, y0 - 1.6, 1.30 + z_, .12, .12, 2.6) for x in (-3.4, -1.15, 1.15, 3.4)]; K.k(mk, 0, y0 - 1.6, 2.66 + z_, W_ + .1, .10, .14); mg = bahan('tembikar', (.130, .058, .040), ('garis', (.070, .032, .024), .22))
        T_ = [(-4.1, y0 - 2.1, 2.66), (4.1, y0 - 2.1, 2.66), (4.1, y0 + 2.6, 4.6), (-4.1, y0 + 2.6, 4.6), (4.1, y0 + 5.8, 3.0), (-4.1, y0 + 5.8, 3.0)]; K.m(mg, T_, [[0, 1, 2, 3], [3, 2, 4, 5]]); [K.m(mt, [(x, y0, H + z_), (x, y0 + 5.2, H + z_), (x, y0 + 2.6, 4.5)], [[0, 1, 2]]) for x in (-3.6, 3.6)]; K.jadi('sekolah')
        s.p = P.pintu(-2.2, y0 + .06, z_, 0, gaya='panel', warna=(.120, .070, .036), ukuran=(.86, 2.02), ayun='luar'); s.j = [P.jendela(x, y0 + .06, z_, 0, gaya='kaca', ukuran=(1.35, 1.2), sengkang=1.0, warna='cokelat tua', cahaya=None if hari != 'malam' else None) for x in (.20, 2.20)]
        balok_([(0, y0 + 1.6, 1.6, W_ - .3, .05, 2.9)], mat('dalam_g', (.020, .024, .026), .95)); s.lt = P.lampu(-1.0, y0 - .85, 2.72, gaya='bohlam', kuat=(.9 if ml else .25)); P.pot(-3.2, y0 - 1.25, z_, tanaman='puring', seed=2); P.pot(3.2, y0 - 1.25, z_, tanaman='lidah mertua', seed=3); PR.papan_nama(3.1, .8, 0, 0, tulisan='SD BAMBU SARI', warna='putih tulang'); PR.tiang_bendera(1.9, 4.6, 0, tinggi=5.2)
        if gerbang: s.pg = P.pagar(0, -3.6, 0, gaya='bambu', panjang=9, tinggi=.95, gerbang=1.6, buka=75)
        s.B = []; a = [P.pohon(-9.6, 15.5, gaya='bambu', seed=11, tinggi=8.6), P.pohon(-1.0, 16.2, gaya='bambu', seed=14, tinggi=9.4), P.pohon(5.0, 16.0, gaya='bambu', seed=17, tinggi=8.2)]; s.a = a; s.B += a; N = int(34 * bambu)
        T = [(-13.5 + 26 * (i + g.uniform(.1, .9)) / N, g.uniform(15.0, 20.5)) for i in range(N)] + [(g.uniform(-14.5, -9.4), 12.5 - 14 * (i + g.uniform(.1, .9)) / (N * .7)) for i in range(int(N * .7))] + [(g.uniform(-8.8, -8.0), y) for y in (9.0, 10.2, 11.8)]
        for i, (x, y) in enumerate(T):
            if x < -7 and ((abs(y - 5.9) < .9) or (x > -13 and -2 < y < 6.6)): continue
            s.B.append(P.salin(a[i % 3], x, y, 0, g.uniform(0, 360), g.uniform(.8, 1.2)))
        s.f = [(q.e, g.uniform(0, 6.28), tuple(q.e.rotation_euler)) if hasattr(q, 'e') else (q, g.uniform(0, 6.28), tuple(q.rotation_euler)) for q in s.B]
        if ml: light('AREA', (-9.0, 8.5, 6.0), 260 * kuat, BU, 2.0, target=(-8, 5.6, 0), gl=False)
    def angin(s, t, k=1.0):
        for e, f, r in s.f: e.rotation_euler = (r[0] + k * .022 * sin(t * 1.5 + f), r[1] + k * (.018 + .034 * sin(t * 1.15 + f * .4)), r[2])
        [a.angin(t, k) for a in s.a]
def balok_(L, m, nama='balok', bv=0): K = Rakit(empty(nama)); [K.k(m, *q, bv=bv or .002) for q in L]; return K.jadi(nama)
HJ = (-7.4, 5.75)      # mulut jalan setapak ke hutan
# ---------- tempat C: kamar Tari
class Kamar:
    """Kamar kecil x -1.5..1.5, y 0..3.4; jendela bergorden di dinding belakang; kasur dipan di kanan, kepala ke +y."""
    def __init__(s, hari='malam', lampu=0, tanpa=(), gorden=0, bulan=1.0):
        s.R = R = P_R.Ruang(3.0, 3.4, 2.7, dinding='cat', warna=(.30, .25, .27), lantai='tegel', warna_lantai=((.24, .20, .15), (.13, .085, .07)), plafon='polos', warna_kayu='cokelat', pintu=[dict(di='kiri', pos=.75, gaya='polos')], jendela=[dict(di='belakang', pos=-.42, gaya='kaca', ukuran=(1.05, 1.15), sengkang=.98, tirai=(.44, .30, .13), cahaya='malam')], lampu='bohlam' if lampu else None, kuat=.5 * lampu or 1, hari=hari, tanpa=tanpa); s.j = R.jendela[0]; s.j.sibak(gorden); s.ks = P.kasur(.92, 2.33, 0, 0, gaya='dipan', ukuran=(1.05, 1.98, .42), sprei=(.30, .33, .40), jumlah_bantal=1); P.meja(-1.18, 2.05, 0, 90, gaya='nakas', warna='jati'); s.lm = P.lampu(-1.18, 2.05, .52, gaya='meja', kuat=.32); P.lemari(-1.22, 1.45 - .1, 0, 90, gaya='kecil', warna='jati', ukuran=(.6, .42, 1.05)) if 0 else None
        light('AREA', (-.42, 3.2, 2.0), 30 * bulan, BU, .8, target=(.6, 1.9, .4), gl=False); light('AREA', (0, 1.2, 2.6), 9 * bulan, BR, 1.0, target=(.3, 1.8, 0), gl=False)
class Selimut_:
    """Selimut kotak-kotak menutup badan yang berbaring. atur(ytop) = tepi atasnya."""
    def __init__(s, N, x0, x1, y0, y1, dasar, warna=(.150, .060, .055), warna2=(.30, .22, .12), atas=1.2):
        from mathutils.bvhtree import BVHTree
        upd(); dg = bpy.context.evaluated_depsgraph_get(); tr = []
        for n in N:
            for k in ('kulit', 'baju', 'celana', 'bawahan', 'sepatu_l', 'sepatu_r'):
                if k in n.o: o = n.o[k].evaluated_get(dg); me = o.to_mesh(); W_ = o.matrix_world; tr.append(BVHTree.FromPolygons([W_ @ v.co for v in me.vertices], [tuple(q.vertices) for q in me.polygons])); o.to_mesh_clear()
        U, V = 46, 60; X, Y = np.linspace(x0, x1, U), np.linspace(y0, y1, V); Z = np.full((U, V), dasar)
        for i, x in enumerate(X):
            for j, y in enumerate(Y):
                for b in tr: h = b.ray_cast(Vector((x, y, dasar + atas)), Vector((0, 0, -1)))[0]; Z[i, j] = max(Z[i, j], h.z if h else dasar)
        for _ in range(14): q = Z.copy(); q[1:-1, 1:-1] = (Z[:-2, 1:-1] + Z[2:, 1:-1] + Z[1:-1, :-2] + Z[1:-1, 2:]) / 4; Z = np.maximum(Z, q)
        for _ in range(3): Z[1:-1, 1:-1] = np.maximum(Z[1:-1, 1:-1], (Z[:-2, 1:-1] + Z[2:, 1:-1] + Z[1:-1, :-2] + Z[1:-1, 2:]) / 4)
        Z += .016 + .004 * np.sin(X[:, None] * 40 + 3 * np.sin(Y[None] * 7)); Z[0] = Z[-1] = dasar + .010; Z[:, 0] = np.minimum(Z[:, 0], Z[:, 0]); A, C = np.meshgrid(X, Y, indexing='ij'); s.Z, s.X, s.Y = Z, X, Y; s.o = mesh('selimut', np.stack([A, C, Z], -1).reshape(-1, 3), [(i * V + j, (i + 1) * V + j, (i + 1) * V + j + 1, i * V + j + 1) for i in range(U - 1) for j in range(V - 1)], bahan('kain', warna, ('kotak', warna2, .11))); s.o['tempel'] = 1; q = s.o.modifiers.new('t', 'SOLIDIFY'); q.thickness = .008; q.offset = 1
    def z(s, x, y): i = int(np.clip(np.searchsorted(s.X, x), 0, len(s.X) - 1)); j = int(np.clip(np.searchsorted(s.Y, y), 0, len(s.Y) - 1)); return float(s.Z[max(0, i - 1):i + 2, max(0, j - 1):j + 2].max())
# ---------- tempat D: hutan bambu
class Hutan:
    """Jalan setapak x~0 sepanjang +y, rumpun dan batang bambu di kiri kanan."""
    def __init__(s, hari='malam', seed=9, kuat=1.0, rapat=1.0, lebar=.95):
        g = random.Random(seed); suasana(hari); s.bl = TP._bulan(hari, (0, 5, 0)); s.bl.data.energy *= .55 * kuat; TP._tanah(-9, 9, -5, 20, rumput=1300, bersih=lambda x, y: abs(x) < .55, benih=seed, tinggi=(.05, .16), warna=(.062, .048, .032), dekat=9); TP._daun(-3, 3, -3, 9, .010, 900, seed); K = Rakit(empty('batang')); M_ = [bahan('kulit', c) for c in ((.100, .125, .045), (.130, .130, .060), (.075, .100, .040))]; mr = bahan('kulit', (.19, .18, .11)); s.t = []
        for i in range(int(120 * rapat)):
            y = g.uniform(-1.5, 15); q = g.choice([-1, 1]); x = q * (lebar + g.uniform(0, 1) ** 1.6 * 5.2); r = g.uniform(.026, .048); a, b = g.uniform(-.35, .35), g.uniform(-.3, .3); s.t.append((x, y, r)); m = g.choice(M_); H = g.uniform(6, 8); f = lambda z: (x + a * (z / H) ** 2, y + b * (z / H) ** 2, z); K.p(m, [f(z) for z in (-.05, 1.6, 3.2, 5, H)], r, r * .7, 9)
            if abs(x) < 3.4 and y < 8: [K.p(mr, [f(z - .009), f(z + .009)], r * 1.16, r * 1.16, 9, False) for z in np.arange(.22 + g.uniform(0, .2), 3.4, .36)]
        K.jadi('batang'); a = P.pohon(-3.4, 8.5, gaya='bambu', seed=21, tinggi=7.5); s.a = [a] + [P.salin(a, x, y, 0, g.uniform(0, 360), g.uniform(.8, 1.2)) for x, y in ((3.6, 7.5), (-4.4, 4.2), (4.6, 3.6), (-2.2, 13), (2.4, 12.4), (0.2, 16.5), (-5.6, 11), (5.6, 11), (-6, 7), (6.2, 7.2))]
# ---------- siluet pemilik tangan
def siluet(x, y, rz=0, tinggi=2.55, z=0):
    """Bayangan tinggi berambut panjang di sela bambu: hanya hitam, tanpa wajah."""
    m = mat('siluet', (.0022, .0026, .0030), 1); e = empty('siluet', (x, y, z)); e.rotation_euler.z = rz; e['tempel'] = 1; k = tinggi / 2.55; e.scale = (k,) * 3
    tube([(0, 0, .02), (0, 0, .9), (0, .01, 1.5), (0, .0, 1.95), (0, -.02, 2.12)], .19, m, e, 20, [.80, .62, .52, 1.10, .20]); ball((0, -.05, 2.32), (.105, .125, .150), m, e, 4); [tube([(q * .20, 0, 1.98), (q * .27, .02, 1.5), (q * .25, -.02, .95)], .045, m, e, 10, [1.1, .8, .6]) for q in (-1, 1)]; g = random.Random(3)
    for i in range(70): a = g.uniform(0, 2 * pi); r = .10 + g.uniform(0, .035); x0, y0 = r * cos(a), -.04 + r * sin(a); L = g.uniform(.35, .85); tube([(x0 * .5, y0 * .6 - .02, 2.45), (x0 * 1.10, y0 * 1.1, 2.32), (x0 * 1.25 + g.uniform(-.04, .04), y0 * 1.3, 2.32 - L * .5), (x0 * 1.35 + g.uniform(-.09, .09), y0 * 1.5, 2.32 - L)], .010, m, e, 5, [1, 1, .8, .2])
    return e
