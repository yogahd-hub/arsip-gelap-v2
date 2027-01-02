"""Buat tokoh manusia baru dengan MPFB (CC0). Jalankan di chat; mesin render tidak butuh MPFB.
python3 buat_tokoh.py tokoh.json   -> tokoh.blend di folder yang sama
Pilihan tiap tokoh ada di references/tokoh.md. "acak": true mengisi sisanya secara acak dari "seed"."""
import sys, os, json, glob, random, subprocess
import bpy, bmesh, numpy as np
from mathutils.bvhtree import BVHTree
MP = os.environ.get('MPFB', '/tmp/mpfb2'); T_ = MP + '/src/mpfb/data/targets/'
RAS = {'indonesia': (.82, .05, .13), 'asia': (1, 0, 0), 'bule': (0, 1, 0), 'afrika': (0, 0, 1), 'latin': (.30, .52, .18), 'india': (.18, .67, .15), 'arab': (.10, .80, .10)}
KULIT = {'indonesia': (.40, .235, .15), 'asia': (.52, .335, .235), 'bule': (.63, .40, .31), 'afrika': (.125, .062, .036), 'latin': (.40, .24, .155), 'india': (.25, .138, .082), 'arab': (.44, .275, .185)}
RAMBUT = {'hitam': (.010, .008, .007), 'coklat': (.065, .032, .016), 'pirang': (.40, .255, .105), 'merah': (.22, .055, .016), 'abu': (.30, .29, .28), 'putih': (.62, .60, .57)}
MATA = {'coklat': (.040, .017, .008), 'hitam': (.012, .007, .005), 'biru': (.10, .22, .38), 'hijau': (.09, .17, .08), 'abu': (.20, .23, .25)}
def L(*n): return [(f'{T_}expression/units/caucasian/{x}.target.gz', w) for x, w in n]
def dua(n, w): return [(n.replace('*', q), w) for q in ('left', 'right')]
EKSPRESI = {'kaget': L(*dua('eye-*-opened-up', 1.0), *dua('eyebrows-*-up', 1.0), ('mouth-open', .55), ('mouth-pursing', .25)),
 'teriak': L(('mouth-open', 1.0), ('mouth-retraction', .35), *dua('eye-*-opened-up', .8), *dua('eyebrows-*-inner-up', .9), *dua('nose-*-dilatation', .8), ('neck-platysma', .8)),
 'takut': L(*dua('eye-*-opened-up', .8), *dua('eyebrows-*-inner-up', 1.0), ('mouth-retraction', .6), ('mouth-parling', .5)),
 'marah': L(*dua('eyebrows-*-down', 1.0), *dua('eye-*-slit', .08), ('mouth-compression', .6), *dua('nose-*-elevation', .6), *dua('nose-*-dilatation', .7)),
 'sedih': L(*dua('eyebrows-*-inner-up', 1.0), ('mouth-depression', .8), *dua('eye-*-slit', .4)),
 'senyum': L(('mouth-corner-puller', .9), *dua('eye-*-slit', .25)), 'tertawa': L(('mouth-corner-puller', 1.0), ('mouth-open', .5), *dua('eye-*-slit', .5)),
 'kedip': L(*dua('eye-*-closure', 1.0)), 'bicara': L(('mouth-open', .32), ('mouth-parling', .3)), 'jijik': L(*dua('nose-*-elevation', 1.0), ('mouth-upward-retraction', .7), *dua('eyebrows-*-down', .5))}
def pasang():
    if not os.path.isdir(MP): subprocess.run(['git', 'clone', '-q', '--depth', '1', 'https://github.com/makehumancommunity/mpfb2', MP], check=True)
    d = bpy.utils.user_resource('EXTENSIONS', path='user_default', create=True); t = os.path.join(d, 'mpfb')
    if not os.path.exists(t): os.symlink(MP + '/src/mpfb', t)
    bpy.ops.preferences.addon_enable(module='bl_ext.user_default.mpfb')
def peta_uv(w, us, f):
    import gzip
    if not hasattr(peta_uv, 'T'):
        vt, T = [], {}
        for l in open(MP + '/src/mpfb/data/3dobjs/base.obj'):
            if l.startswith('vt '): vt.append(tuple(map(float, l.split()[1:3])))
            elif l.startswith('f '): q = [x.split('/') for x in l.split()[1:]]; T[frozenset(int(x[0]) - 1 for x in q)] = {int(x[0]) - 1: vt[int(x[1]) - 1] for x in q if len(x) > 1 and x[1]}
        FF = [list(q) for q in T]; peta_uv.T = T; peta_uv.L = {k: {v for i in json.load(gzip.open(f'{MP}/src/mpfb/data/uv_layers/{n}.json.gz')) for v in FF[int(i)]} for k, n in (('bibir', 'lips_solid'), ('kelopak', 'eyelids_solid'))}
    u = w.uv_layers.new(name='mh'); D = [peta_uv.T.get(frozenset(int(i) for i in q), {}) for q in f]
    for p, q, d in zip(w.polygons, f, D):
        for li, i in zip(p.loop_indices, q): u.data[li].uv = d.get(int(i), (0, 0))
    for k, L_ in peta_uv.L.items(): a = w.attributes.new(k, 'FLOAT', 'POINT'); a.data.foreach_set('value', np.array([float(int(i) in L_) for i in us], np.float32))
def lengkapi(s, nama):
    """Isi pilihan yang kosong secara acak tapi masuk akal (tetap sama untuk seed yang sama)."""
    g = random.Random(str(s.get('seed', nama))); s = dict(s); s.setdefault('ras', 'indonesia'); s.setdefault('kelamin', g.choice('LP')); s.setdefault('umur', g.randint(22, 55)); s.setdefault('badan', round(g.uniform(.3, .75), 2)); s.setdefault('otot', round(g.uniform(.3, .65), 2)); s.setdefault('tinggi', round(g.uniform(.35, .65), 2)); L_ = s['kelamin'] == 'L'; r = s['ras']
    s.setdefault('warna_rambut', 'abu' if s['umur'] > 58 else g.choice({'bule': ['pirang', 'coklat', 'coklat', 'merah'], 'latin': ['hitam', 'coklat'], 'arab': ['hitam', 'coklat']}.get(r, ['hitam']))); s.setdefault('warna_mata', g.choice({'bule': ['biru', 'hijau', 'abu', 'coklat'], 'latin': ['coklat', 'hijau'], 'arab': ['coklat', 'hijau']}.get(r, ['coklat', 'hitam'])))
    s.setdefault('rambut', g.choice(['pendek', 'cepak', 'belah'] if L_ and r != 'afrika' else ['cepak', 'afro'] if L_ else ['afro', 'kuncir', 'keriting'] if r == 'afrika' else ['panjang', 'gelombang', 'bob', 'kuncir']))
    if 'pakai' not in s: s['pakai'] = [g.choice(['kaos', 'kemeja', 'hoodie']), g.choice(['celana', 'celana', 'celana_pendek'])] + [g.choice(['sepatu', 'sepatu', 'bot'])] if L_ else g.choice([['gaun', 'sepatu'], ['kaos', 'celana', 'sepatu'], ['kemeja', 'rok', 'sepatu'], ['hoodie', 'celana', 'sepatu']])
    return s
def buat(nama, s):
    from bl_ext.user_default.mpfb.services.humanservice import HumanService as HS
    from bl_ext.user_default.mpfb.services.targetservice import TargetService as TS
    s = lengkapi(s, nama); rng = random.Random(str(s.get('seed', nama)) + 'wajah'); LK = s['kelamin'] == 'L'; pk = set(s['pakai']); u = s['umur']
    m = TS.get_default_macro_info_dict(); m.update(gender=.95 if LK else .05, age=float(np.interp(u, [1, 10, 25, 90], [0, .1875, .5, 1])), muscle=s['otot'], weight=s['badan'], height=s['tinggi'], proportions=.6); m['race'] = dict(zip(('asian', 'caucasian', 'african'), RAS[s['ras']]))
    o = HS.create_human(macro_detail_dict=m, feet_on_ground=True); me = o.data
    for d, n, lo, hi in (('head', 3, .15, .55), ('nose', 5, .2, .7), ('mouth', 4, .15, .55), ('chin', 2, .2, .6), ('cheek', 2, .2, .6), ('eyes', 3, .15, .5), ('ears', 2, .2, .7), ('eyebrows', 1, .2, .6), ('forehead', 1, .2, .6)):
        F = sorted({os.path.basename(f)[:-10] for f in glob.glob(f'{T_}{d}/*.target.gz')}); F = [f for f in F if not any(x in f for x in ('trans', 'angle', 'age', 'open', 'push', 'corner', 'scale-depth-incr', 'square')) and not f.startswith('r-')]
        for f in rng.sample(F, min(n, len(F))):
            w = rng.uniform(lo, hi) * s.get('wajah_halus', 1)      # < 1: bentuk wajah lebih lembut (anak-anak)
            for q in ([f, 'r-' + f[2:]] if f.startswith('l-') else [f]):
                if os.path.exists(f'{T_}{d}/{q}.target.gz'): TS.load_target(o, f'{T_}{d}/{q}.target.gz', weight=w)
    r = HS.add_builtin_rig(o, 'game_engine'); r.name = nama; r.data.name = nama
    for x in o.modifiers: x.show_viewport = False
    dg = bpy.context.evaluated_depsgraph_get(); dg.update(); P = np.array([v.co[:] for v in o.evaluated_get(dg).data.vertices])
    basis = np.array([v.co[:] for v in me.shape_keys.reference_key.data]); D = {}; cache = {}
    for e, l in EKSPRESI.items():
        D[e] = np.zeros_like(P)
        for f, w in l:
            if f not in cache: k = TS.load_target(o, f, weight=0.0, name='x_' + os.path.basename(f)); cache[f] = np.array([v.co[:] for v in k.data]) - basis
            D[e] += cache[f] * w
    F = [tuple(p.vertices) for p in me.polygons]; N = np.zeros_like(P)
    for f in F: q = P[list(f)]; N[list(f)] += np.cross(q[1] - q[0], q[2] - q[0])
    N /= np.linalg.norm(N, axis=1)[:, None] + 1e-9
    G = {g.index: g.name for g in o.vertex_groups}; bone = {b.name for b in r.data.bones}; W = []; H = {}
    for v in me.vertices:
        w = {}
        for g in v.groups:
            n = G[g.group]
            if n in bone: w[n] = g.weight
            else: H.setdefault(n, set()).add(v.index)
        W.append(w)
    h = {b.name: np.array(b.head_local) for b in r.data.bones}; lkc = [max(w.items(), key=lambda t: t[1])[0] if w else '' for w in W]; lk = lkc.__getitem__
    eL = P[list(H['helper-l-eye'])].mean(0); ez = eL[2]; gu = P[list(H['helper-upper-teeth'])]; mz = gu[:, 2].min(); B = H['body']; top = P[list(B)][:, 2].max(); S = top / 1.67; hS = (top - h['neck_01'][2]) / .26
    pin, leh = h['pelvis'][2], h['neck_01'][2]; lut = h['calf_l'][2]; eb, wrp = h['lowerarm_l'], h['hand_l']; kep = lambda i: lk(i) in ('head', 'neck_01'); yh = h['head'][1]
    def akhir(ob, sub=0, tebal=0):
        ob.parent = r; a = ob.modifiers.new('A', 'ARMATURE'); a.object = r; a.use_deform_preserve_volume = True
        if sub: q = ob.modifiers.new('S', 'SUBSURF'); q.levels = q.render_levels = sub
        if tebal: q = ob.modifiers.new('T', 'SOLIDIFY'); q.thickness = tebal; q.offset = 1
        return ob
    def baru(n, V, f):
        w = bpy.data.meshes.new(f'{nama}.{n}'); w.from_pydata([tuple(map(float, x)) for x in V], [], [tuple(map(int, q)) for q in f]); w.shade_smooth(); ob = bpy.data.objects.new(f'{nama}.{n}', w); bpy.context.scene.collection.objects.link(ob); return ob
    def ikat(ob, **k):
        for n, x in k.items():
            g = ob.vertex_groups.new(name=n)
            for i in range(len(ob.data.vertices)): g.add([i], float(x[i] if hasattr(x, '__len__') else x), 'REPLACE')
    def bagian(n, ids, off=0, extra=None, sub=0, tebal=0, warna=None, muka=False):
        ids = set(ids); f = [q for q in F if all(i in ids for i in q)]; us = sorted({i for q in f for i in q}); ix = {a: b for b, a in enumerate(us)}
        if not us: return None
        V = P[us] + N[us] * (off(P[us])[:, None] if callable(off) else off)
        if extra is not None: V = extra(V)
        if n in ('baju', 'celana', 'bawahan'):   # rapikan tepi kain: ujung lengan, leher, dan celana jadi garis rata, bukan bergerigi
            te = {}
            for q in f:
                for a_, b_ in zip(q, q[1:] + q[:1]) if isinstance(q, tuple) else zip(q, list(q[1:]) + [q[0]]): k = tuple(sorted((ix[a_], ix[b_]))); te[k] = te.get(k, 0) + 1
            nb = {}
            for (a_, b_), c_ in te.items():
                if c_ == 1: nb.setdefault(a_, []).append(b_); nb.setdefault(b_, []).append(a_)
            V = np.array(V, float); L = dict(nb)
            while L:
                lp, st = [], [next(iter(L))]
                while st:
                    x = st.pop()
                    if x in L: lp.append(x); st += L.pop(x)
                if len(lp) < 8: continue
                Q = V[lp]; c_ = Q.mean(0); nn = np.linalg.svd(Q - c_)[2][2]; V[lp] = Q - ((Q - c_) @ nn)[:, None] * nn * .92
                for _ in range(3): V[lp] = [V[x] * .5 + .5 * np.mean([V[y_] for y_ in nb[x]], 0) for x in lp]
        ob = baru(n, V, [tuple(ix[i] for i in q) for q in f]); w = ob.data; g = {}
        for b, a in enumerate(us):
            for k, x in W[a].items(): (g.get(k) or g.setdefault(k, ob.vertex_groups.new(name=k))).add([b], x, 'REPLACE')
        if warna is not None: c = w.color_attributes.new('col', 'FLOAT_COLOR', 'POINT'); c.data.foreach_set('color', np.concatenate([warna(P[us], np.array(us)), np.ones((len(us), 1))], 1).astype(np.float32).ravel())
        if n == 'kulit' and s.get('hd'): peta_uv(w, us, f)   # UV asli MakeHuman + penanda bibir dan kelopak, untuk kulit HD
        if muka:
            ob.shape_key_add(name='Basis')
            for e, d in D.items(): k = ob.shape_key_add(name=e, from_mix=False); k.data.foreach_set('co', (V + d[us]).astype(np.float32).ravel()); k.value = 0
        return akhir(ob, sub, tebal)
    kl = np.array(s.get('kulit') or KULIT[s['ras']]); rb = np.array(RAMBUT[s['warna_rambut']] if isinstance(s['warna_rambut'], str) else s['warna_rambut']); gaya = s['rambut']; gr = lambda V: (V[:, 2] > ez + (.062 - .010 * np.cos(V[:, 0] * 40)) * hS) & (V[:, 1] > eL[1] - .012) | (V[:, 1] > yh + .004) & (V[:, 2] > ez - .055 * hS) | (V[:, 1] > eL[1] + .018 * hS) & (V[:, 2] > ez + (.060 - .046 * np.clip((V[:, 1] - eL[1] - .020 * hS) / (.035 * hS), 0, 1)) * hS)
    def kulit(V, us):
        x, y, z = V.T; dp = y < eL[1] + .035 * hS; c = np.ones((len(V), 3)); al = np.exp(-((np.abs(x) - eL[0] * 1.02) / (.019 * hS)) ** 4 - ((z - ez - .0195 * hS) / (.0042 * hS)) ** 2) * dp; ln = np.exp(-((np.abs(x) - eL[0]) / (.017 * hS)) ** 2 - ((z - ez + .012 * hS) / (.008 * hS)) ** 2) * dp; lip = np.exp(-(x / (.022 * hS)) ** 4 - ((z - mz - .001) / (.0075 * hS)) ** 2) * dp; pipi = np.exp(-((np.abs(x) - .042 * hS) / (.02 * hS)) ** 2 - ((z - ez + .035 * hS) / (.02 * hS)) ** 2) * dp; hd = np.array([lk(i) in ('head', 'neck_01') for i in us]); sk = gr(V) & hd * (gaya != 'botak')
        td = np.clip(rb / kl, .06, 1.0)
        for k, t in ((pipi * .25, (1.05, .80, .76)), (ln * .30, (.62, .48, .48)), (lip * .7, (.80, .46, .43) if LK else (.95, .30, .30)), (np.clip(al * 1.3, 0, .9), td * .8), (sk * .80, td)): c = c * (1 - k[:, None]) + np.array(t) * k[:, None]
        return np.clip(c, 0, 1.2)
    # ---- pakaian
    atas = next((x for x in ('kaos', 'kemeja', 'hoodie', 'kutang') if x in pk), None) or ('gaun' if {'gaun', 'gamis'} & pk else None); panjang = (atas in ('kemeja', 'hoodie') or 'gamis' in pk or 'lengan_panjang' in pk) and 'lengan_pendek' not in pk; bwh = next((x for x in ('celana', 'celana_pendek', 'sarung', 'rok') if x in pk), None) or ('gaun' if {'gaun', 'gamis'} & pk else None); alas = next((x for x in ('sepatu', 'bot', 'sandal') if x in pk), None)
    prj = lambda i: np.dot([abs(P[i, 0]) - eb[0], P[i, 1] - eb[1], P[i, 2] - eb[2]], wrp - eb) / np.dot(wrp - eb, wrp - eb); pul = lambda i: (abs(P[i, 0]) - h['upperarm_l'][0]) / (eb[0] - h['upperarm_l'][0]); btlut = {'celana': 0, 'sarung': 0, 'celana_pendek': lut + .06 * S, 'rok': lut + .06 * S, 'gaun': lut + .02 * S if 'gamis' not in pk else 0}.get(bwh, 9)
    def tutup(i):
        k, q = lk(i), P[i]
        if atas and (k.startswith('spine') or k.startswith('clavicle')) and q[2] < leh - .035 * S and not (atas == 'kutang' and (q[2] > leh - .09 * S or abs(q[0]) > .13 * S)): return True
        if atas and k.startswith('upperarm') and atas != 'kutang': return panjang or pul(i) < .50
        if panjang and k.startswith('lowerarm'): return prj(i) < .72
        if bwh and (k == 'pelvis' or k.startswith('thigh')): return q[2] > btlut + .05 * S
        if bwh == 'celana' and k.startswith('calf'): return q[2] > .16 * S
        if alas in ('sepatu', 'bot') and k.startswith(('foot', 'ball')): return q[2] < .06 * S
        return False
    badan = bagian('kulit', [i for i in B if not tutup(i)], 0, warna=kulit, sub=1, muka=True); bagian('mata', H['helper-l-eye'] | H['helper-r-eye'], 0, sub=1); bagian('gigi', H['helper-upper-teeth'] | H['helper-lower-teeth'] | H['helper-tongue'], muka=True)
    bm_ = [i for q in ('l', 'r') for e in ('1', '2') for i in H[f'helper-{q}-eyelashes-{e}']]; bagian('bulumata', bm_, 0, muka=True)
    V, Fc, mi = [], [], []
    for q in 'lr':
        p = P[list(H[f'helper-{q}-eye'])]; lo, hi = p.min(0), p.max(0); R = (hi[2] - lo[2]) / 2; c0 = np.array([(lo[0] + hi[0]) / 2, lo[1] + R, (lo[2] + hi[2]) / 2])
        for rr, dy, mm in ((.0060 * hS, .0004, 0), (.0026 * hS, .0008, 1)): b = len(V); V.append((c0[0], c0[1] - R - dy, c0[2])); V += [(c0[0] + rr * np.cos(a), c0[1] - np.sqrt(R * R - rr * rr) - dy, c0[2] + rr * np.sin(a)) for a in np.linspace(0, 2 * np.pi, 20, endpoint=False)]; Fc += [(b, b + 1 + (i + 1) % 20, b + 1 + i) for i in range(20)]; mi += [mm] * 20
    for n, k in (('iris', 0), ('pupil', 1)): ob = baru(n, V, [f for f, q in zip(Fc, mi) if q == k]); ikat(ob, head=1); akhir(ob)
    tl = H['helper-tights']; fold = lambda a, k=1: (lambda V: a + k * (.005 * np.sin(V[:, 2] * 38 + 5 * V[:, 0]) * np.sin(V[:, 0] * 31 + 9 * V[:, 1]) + .004 * np.sin(V[:, 2] * 71 + 17 * V[:, 0]))); tg = lambda i: lk(i).startswith(('hand', 'thumb', 'index', 'middle', 'ring', 'pinky')); of = {'hoodie': .017, 'kaos': .007, 'kemeja': .009, 'kutang': .005, 'gaun': .005}.get(atas, .008) * S; baju = None
    gaun = bwh == 'gaun'; keluar = not gaun and bwh != 'rok'
    if atas:
        def ok(i):
            k, q = lk(i), P[i]
            if tg(i) or k.startswith(('calf', 'foot')) or not (pin - (.15 if keluar else .03) * S < q[2] < leh + .015 * S): return False
            if atas == 'kutang' and (k.startswith(('upperarm', 'lowerarm')) or abs(q[0]) > .150 * S and q[2] > h['spine_03'][2]): return False
            return panjang or not k.startswith('lowerarm') and (not k.startswith('upperarm') or pul(i) < .72)
        baju = bagian('baju', [i for i in tl if ok(i)], lambda V: fold(of, .4 if atas in ('kutang', 'gaun') else 1)(V) + (.022 if keluar else -.010) * S * np.clip((pin + (.19 if keluar else .12) * S - V[:, 2]) / (.10 * S), 0, 1) - .55 * of * np.exp(-((np.abs(V[:, 0]) - h['upperarm_l'][0]) / (.06 * S)) ** 2 - ((V[:, 2] - h['upperarm_l'][2] - .02 * S) / (.07 * S)) ** 2), extra=lambda V: np.column_stack([V[:, :2], np.maximum(V[:, 2], pin - (.085 if keluar else .02) * S)]), sub=2, tebal=.004)
    if bwh in ('celana', 'celana_pendek'): bagian('celana', [i for i in tl if P[i, 2] < pin + .09 * S and P[i, 2] > (btlut - .03 * S if bwh == 'celana_pendek' else .05 * S) and not tg(i) and not lk(i).startswith(('foot', 'lowerarm', 'ball'))], fold(.020 * S if bwh == 'celana_pendek' else .014 * S), extra=lambda V: np.column_stack([V[:, :2], np.maximum(V[:, 2], btlut + .012 * S if bwh == 'celana_pendek' else .125 * S)]), sub=2, tebal=.003)
    if bwh in ('sarung', 'rok', 'gaun'): bagian('bawahan', [i for i in H['helper-skirt'] if P[i, 2] > btlut - .02 * S], lambda V: (.016 if keluar is False else .010) * S + .010 * S * np.sin(np.arctan2(V[:, 1], V[:, 0]) * 9) * np.clip((pin - V[:, 2]) / (.5 * S), 0, 1), sub=2, tebal=.004)
    def pohon(*nm):
        d = bpy.context.evaluated_depsgraph_get(); d.update(); return [BVHTree.FromObject(bpy.data.objects[f'{nama}.{n}'], d) for n in nm if f'{nama}.{n}' in bpy.data.objects]
    def luar(U, tr, mg):
        for i, v in enumerate(U):
            for t in tr:
                a = t.find_nearest(tuple(v), .12)
                if a[0] is not None and (np.array(v) - a[0]) @ np.array(a[1]) < mg: v[:] = np.array(a[0]) + np.array(a[1]) * mg
        return U
    def cincin(prof, a, b, cy, n=48, th0=0, th1=2 * np.pi):
        full = th1 - th0 > 6.28; th = np.linspace(th0, th1, n, endpoint=not full); V = [(a * ka * np.cos(t), cy + b * kb * np.sin(t), z + dz * -np.sin(t)) for z, ka, kb, dz in prof for t in th]; K = len(prof); return np.array(V), [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(K - 1) for i in range(n if full else n - 1)]
    nk = P[[i for i in B if lk(i) == 'neck_01' and abs(P[i, 2] - leh - .02 * S) < .02 * S]]; na, nb, ncy = np.abs(nk[:, 0]).max(), np.ptp(nk[:, 1]) / 2, (nk[:, 1].max() + nk[:, 1].min()) / 2
    if atas == 'kemeja':   # kerah + kancing
        n = 72; th = np.linspace(-np.pi / 2 + .20, 1.5 * np.pi - .20, n); dp = -np.sin(th); t = pohon('baju')[0]; halus = lambda q: np.convolve(np.pad(q, 6, mode='edge'), np.hanning(15)[1:-1] / np.hanning(15).sum(), 'valid')
        def atasbaju(k):   # tinggi baju tepat di bawah lingkar kerah, supaya kerah rebah di atasnya
            q = [t.ray_cast((na * k * np.cos(a), ncy + nb * k * np.sin(a), leh + .10 * S), (0, 0, -1)) for a in th]; return halus(np.array([leh - .03 * S if h_[0] is None else min(h_[0].z, leh + .02 * S) for h_ in q]))
        zt = leh + .026 * S - .016 * S * dp; z4 = atasbaju(1.62) + .009 * S; z3 = np.maximum((zt + z4) / 2 + .004 * S, atasbaju(1.42) + .009 * S); V = np.concatenate([np.column_stack([na * k * np.cos(th), ncy + nb * k * np.sin(th), z]) for k, z in ((1.10, zt - .035 * S), (1.13, zt - .004 * S), (1.19, zt), (1.26, np.maximum(zt - .003 * S, atasbaju(1.26) + .009 * S)), (1.42, z3), (1.62, z4))]); f = [(k * n + i, k * n + i + 1, (k + 1) * n + i + 1, (k + 1) * n + i) for k in range(5) for i in range(n - 1)]; ob = baru('kerah', V, f); ikat(ob, spine_03=.85, neck_01=.15); akhir(ob, 1, .003); t = pohon('baju')[0]; V = []; f = []
        for z in np.linspace(leh - .075 * S, pin + .02 * S, 6):
            q = t.ray_cast((0, -1, z), (0, 1, 0))
            if q[0] is None: continue
            b = len(V); V.append((q[0].x, q[0].y - .0045, z)); V += [(.0058 * np.cos(a), q[0].y - .0015, z + .0058 * np.sin(a)) for a in np.linspace(0, 2 * np.pi, 12, endpoint=False)]; f += [(b, b + 1 + (i + 1) % 12, b + 1 + i) for i in range(12)]
        ob = baru('kancing', V, f); z = np.array(V)[:, 2]; k = np.clip((z - h['spine_02'][2]) / (.12 * S), 0, 1); ikat(ob, spine_03=k, spine_01=1 - k); akhir(ob)
    if atas == 'hoodie':
        V, f = cincin([(leh - .055 * S, 1.75, 1.35, .020), (leh - .02 * S, 2.0, 1.75, .02), (leh + .006 * S, 1.90, 1.80, .020), (leh + .014 * S, 1.55, 1.5, .022), (leh - .004 * S, 1.28, 1.24, .022), (leh - .03 * S, 1.2, 1.15, .02)], na, nb, ncy + .012 * S, 48); ob = baru('kerah', V, f); ikat(ob, spine_03=1); akhir(ob, 2, .004)
    # ---- alas kaki
    sol = 0
    if alas:
        sol = {'sepatu': .024, 'bot': .034, 'sandal': .014}[alas] * S
        for q in 'lr':
            K = [i for i in B if lk(i) in (f'foot_{q}', f'ball_{q}') or lk(i) == f'calf_{q}' and P[i, 2] < (.20 if alas == 'bot' else .085) * S]; Q = P[K]; kaki = Q[Q[:, 2] < .05 * S]
            def hull(X, vox, n, hal=6):
                bm = bmesh.new(); [bm.verts.new(tuple(x)) for x in X]; bmesh.ops.convex_hull(bm, input=bm.verts); w = bpy.data.meshes.new('t'); bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS'); bm.to_mesh(w); bm.free(); t = bpy.data.objects.new('t', w); bpy.context.scene.collection.objects.link(t); a = t.modifiers.new('r', 'REMESH'); a.mode = 'VOXEL'; a.voxel_size = vox; a = t.modifiers.new('s', 'SMOOTH'); a.iterations = hal; a.factor = .5; d = bpy.context.evaluated_depsgraph_get(); d.update(); e = t.evaluated_get(d).data; ob = baru(n, [v.co[:] for v in e.vertices], [tuple(p.vertices) for p in e.polygons]); bpy.data.objects.remove(t); return ob
            c = kaki.mean(0); lb = lambda X, k: np.column_stack([c[0] + (X[:, 0] - c[0]) * k, c[1] + (X[:, 1] - c[1]) * (1 + (k - 1) * .5), X[:, 2]]); X = lb(kaki, 1.18); so = hull(np.concatenate([X * [1, 1, 0] + [0, 0, z] for z in (-sol, .006 * S)]), .006 * S, 'sol_' + q, 3); ikat(so, **{'foot_' + q: 1}); akhir(so)
            if alas == 'sandal':
                y0, y1 = kaki[:, 1].min(), kaki[:, 1].max(); pn = y1 - y0; bagian('tali_' + q, [i for i in K if y0 + .24 * pn < P[i, 1] < y0 + .50 * pn and N[i, 2] > -.35 and P[i, 2] > .004], .006 * S, sub=1, tebal=.003)
            else:
                X = [lb(kaki, 1.10) + [0, 0, .004]]; X[0][:, 2] = np.maximum(X[0][:, 2] * 1.12, 0); A = Q[Q[:, 2] >= .05 * S]; d = (A[:, :2] - A[:, :2].mean(0)); X.append(np.column_stack([A[:, :2] + d * (.22 if alas == 'bot' else .16), A[:, 2]])); f1 = hull(np.concatenate(X)[lambda v: v[:, 2] < .085 * S] if False else np.concatenate([x[x[:, 2] < .088 * S] for x in X]), .0065 * S, 'sepatu_' + q, 5); z = np.array([v.co.z for v in f1.data.vertices]); k = np.clip((z - .055 * S) / (.04 * S), 0, 1) * .6; ikat(f1, **{'foot_' + q: 1 - k, 'calf_' + q: k}); akhir(f1)
                if alas == 'bot': f2 = hull(X[1][X[1][:, 2] > .06 * S], .0065 * S, 'laras_' + q, 4); z = np.array([v.co.z for v in f2.data.vertices]); k = np.clip((z - .055 * S) / (.04 * S), 0, 1); ikat(f2, **{'foot_' + q: 1 - k, 'calf_' + q: k}); akhir(f2)
    # ---- penutup kepala & kacamata
    kp = P[[i for i in B if kep(i) and P[i, 2] > ez - .02 * S and not (abs(P[i, 0]) > .068 * hS and P[i, 2] < ez + .035 * hS)]]; a, b, cy = np.abs(kp[:, 0]).max() + .007, np.ptp(kp[:, 1]) / 2 + .007, (kp[:, 1].max() + kp[:, 1].min()) / 2; potong = 9
    if {'peci', 'topi', 'kupluk'} & pk:
        jn = next(iter({'peci', 'topi', 'kupluk'} & pk)); z0 = ez + (.050 if jn != 'kupluk' else .040) * hS; potong = z0 + .012; z1 = top + .014 * hS
        pr = {'peci': [(z0, 1.03, 1.03, -.010), (z0 + .004, 1.04, 1.04, -.010), ((z0 + z1) / 2, 1.0, 1.0, -.005), (z1 - .006, .95, .95, 0), (z1, .91, .91, 0), (z1 - .001, .3, .3, 0)], 'topi': [(z0, 1.05, 1.05, -.008), (z0 + .03, 1.06, 1.06, -.006), (z1 - .025, .96, .96, 0), (z1 + .004, .70, .70, 0), (z1 + .016, .35, .35, 0), (z1 + .019, .02, .02, 0)], 'kupluk': [(z0 - .004, 1.07, 1.07, -.012), (z0 + .02, 1.11, 1.11, -.010), (z0 + .032, 1.05, 1.05, -.008), (z1 - .02, .98, .98, 0), (z1 + .010, .68, .68, 0), (z1 + .024, .30, .30, 0), (z1 + .027, .02, .02, 0)]}[jn]
        V, f = cincin(pr, a, b, cy); ob = baru('topi', V, f); ikat(ob, head=1); akhir(ob, 1, .003)
        if jn == 'topi':
            V = []; n = 17
            for j, w in enumerate(np.linspace(0, 1, 6)): V += [(a * 1.03 * np.sin(t) * (1 - .10 * w), cy - b * 1.03 * np.cos(t) - .075 * hS * w * np.cos(t) ** .5, z0 + .008 - .012 * w - .016 * np.sin(t) ** 2 * w - .008) for t in np.linspace(-1.15, 1.15, n)]
            ob = baru('lidah', V, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(5) for i in range(n - 1)]); ikat(ob, head=1); akhir(ob, 1, .004)
    if 'kacamata' in pk:
        t = pohon('kulit')[0]; V, f = [], []; fr = P[list(H['helper-l-eye'])][:, 1].min() - .012 * hS
        def pipa(X, rr=.0016, tutupp=False):
            X = np.array(X); n = len(X); b0 = len(V); d = np.roll(X, -1, 0) - np.roll(X, 1, 0) if tutupp else np.gradient(X, axis=0)
            for i in range(n): e = d[i] / (np.linalg.norm(d[i]) + 1e-9); u1 = np.cross(e, [0, 0, 1] if abs(e[2]) < .8 else [0, 1, 0]); u1 /= np.linalg.norm(u1); u2 = np.cross(e, u1); V.extend(X[i] + rr * (u1 * np.cos(p) + u2 * np.sin(p)) for p in np.linspace(0, 2 * np.pi, 6, endpoint=False))
            f.extend((b0 + i * 6 + j, b0 + i * 6 + (j + 1) % 6, b0 + ((i + 1) % n) * 6 + (j + 1) % 6, b0 + ((i + 1) % n) * 6 + j) for i in range(n if tutupp else n - 1) for j in range(6))
        for sg in (-1, 1): cx = sg * eL[0] * 1.03; pipa([(cx + .0225 * hS * np.cos(p), fr + .004 * abs(np.cos(p) + sg) * 1.0, ez - .003 + .0175 * hS * np.sin(p)) for p in np.linspace(0, 2 * np.pi, 28, endpoint=False)], tutupp=True); xo = cx + sg * .0225 * hS; pipa([(xo, fr + .008, ez), (sg * (a + .001), fr + .03, ez + .002), (sg * (a + .003), yh + .0, ez + .002), (sg * (a - .002), yh + .025, ez - .014)])
        pipa([(-eL[0] + .021 * hS, fr, ez), (0, fr - .003, ez + .003), (eL[0] - .021 * hS, fr, ez)]); ob = baru('kacamata', V, f); ikat(ob, head=1); akhir(ob)
    if 'kerudung' in pk:
        n, K = 72, 34; sh = np.linalg.norm(h['upperarm_l'][:2] - h['spine_03'][:2]); th = np.linspace(0, 2 * np.pi, n, endpoint=False); aa, bb = a + .004, b + .004; zz, ra, rb_ = np.array([(top + .013 * S, .02, .02), (top + .008 * S, .55, .55), (top - .018 * S, .86, .86), (ez + .05 * S, 1.02, 1.02), (ez, 1.05, 1.06), (mz, .98, 1.04), (mz - .055 * S, .92, 1.0), (leh, 1.15, 1.12), (leh - .055 * S, sh * 1.02 / a, 1.30), (leh - .13 * S, sh * 1.20 / a, 1.52), (leh - .22 * S, sh * 1.20 / a, 1.62)]).T; zs = np.linspace(zz[0], zz[-1], K); A = np.interp(-zs, -zz, ra) * aa; Bb = np.interp(-zs, -zz, rb_) * bb; U = np.concatenate([np.stack([(A[k] + (g := .012 * max(0, (leh - zs[k]) / .2) * np.sin(9 * th + k * .1) + .004 * np.sin(17 * th + k * .5) * (zs[k] < mz))) * np.cos(th), cy + (Bb[k] + g) * np.sin(th), np.full(n, zs[k])], 1) for k in range(K)])
        mid = (ez + mz) / 2 + .001; q = (U[:, 0] / (.060 * hS)) ** 2 + ((U[:, 2] - mid) / (.080 * hS)) ** 2; f = [x for x in ((k * n + i, (k + 1) * n + i, (k + 1) * n + (i + 1) % n, k * n + (i + 1) % n) for k in range(K - 1) for i in range(n)) if not (all(q[j] < 1 for j in x) and all(U[j, 1] < cy for j in x))]; hit = (q < 1) & (U[:, 1] < cy); kk = 1 / np.sqrt(q[hit]); U[hit, 0] *= kk; U[hit, 2] = mid + (U[hit, 2] - mid) * kk; rim = np.exp(-((np.sqrt(q) - 1) / .25) ** 2) * (U[:, 1] < cy); U[:, 1] = np.where(rim > .05, np.minimum(U[:, 1], cy - bb * np.sqrt(np.clip(1 - (U[:, 0] / (aa * 1.12)) ** 2, .12, 1)) * .93), U[:, 1]); U = luar(U, pohon('kulit', 'baju'), .013); ob = baru('kerudung', U, f); t = np.clip((U[:, 2] - leh + .05) / (.12 * S), 0, 1); ikat(ob, head=t, spine_03=1 - t); akhir(ob, 1, .003); gaya = 'botak'
    # ---- akar rambut untuk dihitung saat render
    def akar(ids, n):
        ids = set(ids); f = [q for q in F if all(i in ids for i in q)]
        if not f: return [], []
        A = np.array([(P[q[0]], P[q[1]], P[q[2]], P[q[-1]]) for q in f]); ar = np.linalg.norm(np.cross(A[:, 1] - A[:, 0], A[:, 2] - A[:, 0]), axis=1); g = np.random.default_rng(1); k = g.choice(len(f), n, p=ar / ar.sum()); u1, u2 = g.random((2, n, 1)); X = (A[k, 0] * (1 - u1) + A[k, 1] * u1) * (1 - u2) + (A[k, 3] * (1 - u1) + A[k, 2] * u1) * u2; nn = np.array([N[list(f[i])].mean(0) for i in k]); return X.round(4).tolist(), (nn / np.linalg.norm(nn, axis=1)[:, None]).round(2).tolist()
    ms = gr(P); banyak = {'botak': 0, 'cepak': 9000, 'pendek': 9000, 'belah': 9000, 'afro': 9000}.get(gaya, 7500); X, Nn = akar([i for i in B if kep(i) and ms[i] and P[i, 2] < potong], banyak) if banyak else ([], [])
    J = [i for i in B if kep(i) and P[i, 1] < yh + .01 and P[i, 2] < mz + .022 * hS and P[i, 2] > mz - .062 * hS and (P[i, 2] < mz - .012 * hS or P[i, 2] > mz + .008 * hS or abs(P[i, 0]) > .026 * hS) and (abs(P[i, 0]) > .024 * hS or P[i, 2] < mz + .016 * hS)]; JX, JN = akar(J, 3500) if s.get('janggut') else ([], []); KX, KN = akar([i for i in B if kep(i) and P[i, 1] < eL[1] + .012 and mz + .006 * hS < P[i, 2] < mz + .021 * hS and abs(P[i, 0]) < .030 * hS], 700) if s.get('kumis') or s.get('janggut') else ([], [])
    hp = P[[i for i in B if lk(i) in ('pelvis', 'thigh_l') and P[i, 2] > pin - .12 * S]][:, 0].max()
    r['meta'] = json.dumps(dict(S=S, hS=hS, ez=ez, mz=mz, top=top, leh=leh, a=a, b=b, cy=cy, sol=sol, pinggul=hp, leher=[na, nb, ncy, {'kemeja': 1.75, 'hoodie': 2.15}.get(atas, 0)], gaya=gaya, akar=X, normal=Nn, janggut=JX, njanggut=JN, kumis=KX, nkumis=KN, kulit=kl.tolist(), rambut=rb.tolist(), mata=MATA[s['warna_mata']], pakai=sorted(pk), kelamin=s['kelamin'], panjang=s.get('panjang_rambut', 0)), default=float)
    bpy.data.objects.remove(o); return r
if __name__ == '__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True); pasang(); p = sys.argv[1]; D_ = json.load(open(p)); R_ = [buat(n, s) for n, s in D_.items()]; q = p.replace('.json', '.blend')
    bpy.data.libraries.write(q, set(bpy.data.objects), compress=True); print('TOKOH', list(D_), round(os.path.getsize(q) / 1e6, 1), 'MB')
