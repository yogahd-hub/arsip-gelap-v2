"""Buat tokoh baru dengan MPFB, dijalankan di chat (mesin render tidak butuh MPFB).
python3 buat_tokoh.py <set>/tokoh.json   -> <set>/tokoh.blend
tokoh.json: {"bapak": {"gender":1,"age":0.75,"weight":0.5,"height":0.4,"muscle":0.4,"seed":3,"pakai":["baju","sarung","peci"]}, ...}
pakai: baju, baju_pendek, celana, sarung, gamis, peci, kerudung, rambut_pendek, rambut_panjang"""
import sys, os, json, glob, random, subprocess
import bpy, numpy as np
MP = os.environ.get('MPFB', '/tmp/mpfb2'); COMMIT = '30c159e463'
def pasang():
    if not os.path.isdir(MP): subprocess.run(['git', 'clone', '-q', '--depth', '1', 'https://github.com/makehumancommunity/mpfb2', MP], check=True)
    d = bpy.utils.user_resource('EXTENSIONS', path='user_default', create=True); t = os.path.join(d, 'mpfb')
    if not os.path.exists(t): os.symlink(MP + '/src/mpfb', t)
    bpy.ops.preferences.addon_enable(module='bl_ext.user_default.mpfb')
def buat(nama, s):
    from bl_ext.user_default.mpfb.services.humanservice import HumanService as HS
    from bl_ext.user_default.mpfb.services.targetservice import TargetService as TS
    m = TS.get_default_macro_info_dict(); m.update({k: s[k] for k in ('gender', 'age', 'muscle', 'weight', 'height', 'proportions') if k in s}); m['race'] = {'asian': .85, 'caucasian': .05, 'african': .10}
    o = HS.create_human(macro_detail_dict=m, feet_on_ground=True); rng = random.Random(s.get('seed', nama))
    # ciri wajah acak supaya tiap tokoh berbeda
    for d, n in (('head', 2), ('nose', 3), ('mouth', 2), ('chin', 1), ('cheek', 1), ('eyebrows', 1)):
        F = sorted(f for f in glob.glob(f'{MP}/src/mpfb/data/targets/{d}/*.target.gz') if not any(x in f for x in ('trans', 'angle', 'age', 'open')))
        for f in rng.sample(F, min(n, len(F))): TS.load_target(o, f, weight=rng.uniform(.15, .5))
    r = HS.add_builtin_rig(o, 'game_engine'); r.name = nama; r.data.name = nama
    dg = bpy.context.evaluated_depsgraph_get(); [setattr(x, 'show_viewport', False) for x in o.modifiers]; dg.update(); P = np.array([v.co[:] for v in o.evaluated_get(dg).data.vertices]); me = o.data
    N = np.zeros_like(P); F = [tuple(p.vertices) for p in me.polygons]
    for f in F:
        q = P[list(f)]; n = np.cross(q[1] - q[0], q[2] - q[0]); N[list(f)] += n
    N /= np.linalg.norm(N, axis=1)[:, None] + 1e-9
    G = {g.index: g.name for g in o.vertex_groups}; bone = {b.name for b in r.data.bones}; W = []; H = {}
    for v in me.vertices:
        w = {}
        for g in v.groups:
            n = G[g.group]
            if n in bone: w[n] = g.weight
            else: H.setdefault(n, set()).add(v.index)
        W.append(w)
    h = {b.name: np.array(b.head_local) for b in r.data.bones}; eL = P[list(H['helper-l-eye'])].mean(0); eR = P[list(H['helper-r-eye'])].mean(0); ez = eL[2]; mt = P[list(H['helper-upper-teeth'])]; mz = mt[:, 2].min(); top = P[list(H['body'])][:, 2].max(); S = top / 1.67
    def bagian(n, ids, off=0, extra=None, sub=0, tebal=0, warna=None, kon=None):
        ids = set(ids); f = [q for q in F if all(i in ids for i in q)]; u = sorted({i for q in f for i in q}); ix = {a: b for b, a in enumerate(u)}; V = P[u] + N[u] * (off(P[u])[:, None] if callable(off) else off)
        if extra is not None: V = extra(V)
        w = bpy.data.meshes.new(f'{nama}.{n}'); w.from_pydata([tuple(x) for x in V], [], [tuple(ix[i] for i in q) for q in f]); w.shade_smooth(); ob = bpy.data.objects.new(f'{nama}.{n}', w); bpy.context.scene.collection.objects.link(ob); ob.parent = r; g = {}
        for b, a in enumerate(u):
            for k, x in (kon(P[a]) if kon else W[a]).items(): (g.get(k) or g.setdefault(k, ob.vertex_groups.new(name=k))).add([b], x, 'REPLACE')
        if warna is not None: c = w.color_attributes.new('col', 'FLOAT_COLOR', 'POINT'); c.data.foreach_set('color', np.concatenate([warna(V), np.ones((len(V), 1))], 1).astype(np.float32).ravel())
        a = ob.modifiers.new('A', 'ARMATURE'); a.object = r; a.use_deform_preserve_volume = True
        if sub: q = ob.modifiers.new('S', 'SUBSURF'); q.levels = q.render_levels = sub
        if tebal: q = ob.modifiers.new('T', 'SOLIDIFY'); q.thickness = tebal; q.offset = 1
        return ob
    perempuan = s.get('gender', .5) < .5
    def kulit(V):
        x, y, z = V.T; dp = y < eL[1] + .035 * S; c = np.ones((len(V), 3)); lip = np.exp(-(x / (.022 * S)) ** 4 - ((z - mz - .001) / (.0075 * S)) ** 2) * dp; al = np.exp(-((np.abs(x) - eL[0] * 1.02) / (.019 * S)) ** 4 - ((z - ez - .0195 * S) / (.0042 * S)) ** 2) * dp; ln = np.exp(-((np.abs(x) - eL[0]) / (.017 * S)) ** 2 - ((z - ez + .012 * S) / (.008 * S)) ** 2) * dp
        for k, t in ((ln * .35, (.55, .42, .42)), (lip * .75, (.62, .30, .28) if not perempuan else (.75, .22, .22)), (np.clip(al * 1.3, 0, .92), (.07, .05, .04))): c = c * (1 - k[:, None]) + np.array(t) * k[:, None]
        return c
    mata = bagian('mata', H['helper-l-eye'] | H['helper-r-eye'], 0, sub=1); bagian('gigi', H['helper-upper-teeth'] | H['helper-lower-teeth'])
    # iris + pupil sebagai cakram cembung
    V = []; Fc = []; mi = []
    for e, ids in ((eL, H['helper-l-eye']), (eR, H['helper-r-eye'])):
        q = P[list(ids)]; R = (q[:, 2].max() - q[:, 2].min()) / 2; c0 = q.mean(0); fy = q[:, 1].min(); c0 = np.array([(q[:, 0].max() + q[:, 0].min()) / 2, fy + R, (q[:, 2].max() + q[:, 2].min()) / 2])
        for rr, dy, mm in ((.0062 * S, .0004, 0), (.0028 * S, .0008, 1)):
            b = len(V); V.append((c0[0], c0[1] - R - dy, c0[2])); V += [(c0[0] + rr * np.cos(a), c0[1] - np.sqrt(R * R - rr * rr) - dy, c0[2] + rr * np.sin(a)) for a in np.linspace(0, 2 * np.pi, 20, endpoint=False)]; Fc += [(b, b + 1 + (i + 1) % 20, b + 1 + i) for i in range(20)]; mi += [mm] * 20
    for n, k in (('iris', 0), ('pupil', 1)):
        w = bpy.data.meshes.new(f'{nama}.{n}'); w.from_pydata([tuple(map(float, v)) for v in V], [], [f for f, q in zip(Fc, mi) if q == k]); w.shade_smooth(); ob = bpy.data.objects.new(f'{nama}.{n}', w); bpy.context.scene.collection.objects.link(ob); ob.parent = r; ob.vertex_groups.new(name='head').add(list(range(len(V))), 1, 'REPLACE'); a = ob.modifiers.new('A', 'ARMATURE'); a.object = r
    T = H['helper-tights']; pin = h['pelvis'][2]; leh = h['neck_01'][2]; wr = np.linalg.norm(h['hand_l'] - h['lowerarm_l']); lk = lambda i: next(iter(sorted(W[i].items(), key=lambda t: -t[1])), ('', 0))[0]
    pk = s.get('pakai', []); atas = bool({'baju', 'baju_pendek', 'gamis'} & set(pk)); bawah = bool({'celana', 'sarung', 'gamis'} & set(pk)); eb, wrp = h['lowerarm_l'], h['hand_l']
    def tutup(i):   # kulit di balik baju dibuang supaya tidak menembus
        k, q = lk(i), P[i]
        if atas and (k.startswith('spine') or k.startswith('clavicle')) and q[2] < leh - .035 * S: return True
        if atas and k.startswith('upperarm'): return 'baju_pendek' not in pk or abs(q[0]) < h['upperarm_l'][0] + .55 * (eb[0] - h['upperarm_l'][0])
        if atas and 'baju_pendek' not in pk and k.startswith('lowerarm'): return np.dot([abs(q[0]) - eb[0], q[1] - eb[1], q[2] - eb[2]], wrp - eb) / np.dot(wrp - eb, wrp - eb) < .72
        return bawah and (k == 'pelvis' or k.startswith('thigh'))
    bagian('kulit', [i for i in H['body'] if not tutup(i)], 0, warna=kulit, sub=1)
    fold = lambda a: (lambda V: a + .005 * np.sin(V[:, 2] * 38 + 5 * V[:, 0]) * np.sin(V[:, 0] * 31 + 9 * V[:, 1]) + .004 * np.sin(V[:, 2] * 71 + 17 * V[:, 0]))
    lengan = lambda i, k: not lk(i).startswith(('hand', 'thumb', 'index', 'middle', 'ring', 'pinky')) and (k > 1 or not lk(i).startswith('lowerarm'))
    if 'baju' in pk or 'baju_pendek' in pk or 'gamis' in pk: bagian('baju', [i for i in T if P[i, 2] > pin - (.02 if 'gamis' in pk else .15) * S and P[i, 2] < leh + .015 * S and lengan(i, 2 if 'baju_pendek' not in pk else 1)], (lambda V: fold(.020 * S)(V) + (.020 * S * np.clip((pin + .12 * S - V[:, 2]) / (.10 * S), 0, 1) if 'gamis' not in pk else 0)), extra=lambda V: np.column_stack([V[:, :2], np.maximum(V[:, 2], pin - .085 * S)]), sub=2, tebal=.004)
    if 'celana' in pk: bagian('celana', [i for i in T if P[i, 2] < pin + .09 * S and P[i, 2] > .05 and lk(i) not in ('hand_l', 'hand_r', 'lowerarm_l', 'lowerarm_r', 'foot_l', 'foot_r')], fold(.016 * S), sub=2, tebal=.003)
    if 'sarung' in pk or 'gamis' in pk: bagian('sarung', H['helper-skirt'], .012 * S, sub=2, tebal=.004)
    B = H['body']; kep = lambda i: lk(i) in ('head', 'neck_01'); yh = h['head'][1]
    if 'rambut_pendek' in pk: bagian('rambut', [i for i in B if kep(i) and (P[i, 2] > ez + .058 * S or (P[i, 1] > yh + .012 and P[i, 2] > ez - .055 * S))], lambda V: .010 * S + .003 * np.sin(V[:, 0] * 190) * np.sin(V[:, 1] * 170 + V[:, 2] * 90), sub=2)
    if 'rambut_panjang' in pk: bagian('rambut', [i for i in H['helper-hair'] if not (P[i, 1] < eL[1] + .055 * S and abs(P[i, 0]) < .062 * S and P[i, 2] < ez + .062 * S)], .006, sub=2); bagian('rambut2', [i for i in B if kep(i) and (P[i, 2] > ez + .058 * S or (P[i, 1] > yh + .0 and P[i, 2] > ez - .055 * S))], .008 * S, sub=2)
    if 'peci' in pk:
        q = P[[i for i in B if kep(i) and P[i, 2] > ez + .055 * S]]; a = np.abs(q[:, 0]).max() + .006; cy = (q[:, 1].max() + q[:, 1].min()) / 2; b = (q[:, 1].max() - q[:, 1].min()) / 2 + .006; z0 = ez + .056 * S; z1 = top + .014 * S; V = []; n = 48
        for z, k in ((z0, 1.02), (z0 + .004, 1.03), ((z0 + z1) / 2, 1.0), (z1 - .006, .95), (z1, .91), (z1 - .001, .5)): V += [(a * k * np.cos(t), cy + b * k * np.sin(t), z + .010 * np.sin(t) * -1) for t in np.linspace(0, 2 * np.pi, n, endpoint=False)]
        f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(5) for i in range(n)] + [tuple(range(5 * n, 6 * n))]; w = bpy.data.meshes.new(f'{nama}.peci'); w.from_pydata([tuple(map(float, v)) for v in V], [], f); w.shade_smooth(); ob = bpy.data.objects.new(f'{nama}.peci', w); bpy.context.scene.collection.objects.link(ob); ob.parent = r; ob.vertex_groups.new(name='head').add(list(range(len(V))), 1, 'REPLACE'); x = ob.modifiers.new('A', 'ARMATURE'); x.object = r
    if 'kerudung' in pk:   # kain dari ubun-ubun sampai dada, lubang wajah di depan
        n, K = 72, 34; sh = np.linalg.norm(h['upperarm_l'][:2] - h['spine_03'][:2]); zc = ez + .012 * S; V = np.zeros((K, n, 3)); q = P[[i for i in B if kep(i) and P[i, 2] > ez - .02]]; a = np.abs(q[:, 0]).max() + .010; cy = (q[:, 1].max() + q[:, 1].min()) / 2 + .004; b = (q[:, 1].max() - q[:, 1].min()) / 2 + .010; th = np.linspace(0, 2 * np.pi, n, endpoint=False)
        prof = [(top + .013 * S, .02, .02), (top + .008 * S, .55, .55), (top - .018 * S, .86, .86), (ez + .05 * S, 1.02, 1.02), (ez, 1.05, 1.06), (mz, .98, 1.04), (mz - .055 * S, .92, 1.0), (leh, 1.15, 1.12), (leh - .055 * S, sh * 1.02 / a, 1.30), (leh - .13 * S, sh * 1.20 / a, 1.52), (leh - .22 * S, sh * 1.20 / a, 1.62)]
        zz, ra, rb = np.array(prof).T; zs = np.linspace(zz[0], zz[-1], K); A = np.interp(-zs, -zz, ra) * a; Bb = np.interp(-zs, -zz, rb) * b
        for k in range(K): g = .012 * max(0, (leh - zs[k]) / .2) * np.sin(9 * th + k * .1) + .004 * np.sin(17 * th + k * .5) * (zs[k] < mz); V[k] = np.stack([(A[k] + g) * np.cos(th), cy + (Bb[k] + g) * np.sin(th), np.full(n, zs[k])], 1)
        f = [(k * n + i, (k + 1) * n + i, (k + 1) * n + (i + 1) % n, k * n + (i + 1) % n) for k in range(K - 1) for i in range(n)]; U = V.reshape(-1, 3); q = (U[:, 0] / (.062 * S)) ** 2 + ((U[:, 2] - (ez + mz) / 2 - .002) / (.080 * S)) ** 2; f = [x for x in f if not (all(q[i] < 1 for i in x) and all(U[i, 1] < cy for i in x))]; hit = (q < 1) & (U[:, 1] < cy); kk = 1 / np.sqrt(q[hit]); mid = (ez + mz) / 2 + .002; U[hit, 0] *= kk; U[hit, 2] = mid + (U[hit, 2] - mid) * kk; rim = np.exp(-((np.sqrt(q) - 1) / .25) ** 2) * (U[:, 1] < cy); U[:, 1] = np.where(rim > .05, np.minimum(U[:, 1], cy - b * np.sqrt(np.clip(1 - (U[:, 0] / (a * 1.12)) ** 2, .12, 1)) * .93), U[:, 1])
        w = bpy.data.meshes.new(f'{nama}.kerudung'); w.from_pydata([tuple(map(float, v)) for v in U], [], f); w.shade_smooth(); ob = bpy.data.objects.new(f'{nama}.kerudung', w); bpy.context.scene.collection.objects.link(ob); ob.parent = r; gh = ob.vertex_groups.new(name='head'); gs = ob.vertex_groups.new(name='spine_03')
        for i, v in enumerate(U): t = float(np.clip((v[2] - leh + .05) / (.12 * S), 0, 1)); gh.add([i], t, 'REPLACE'); gs.add([i], 1 - t, 'REPLACE')
        x = ob.modifiers.new('A', 'ARMATURE'); x.object = r; x = ob.modifiers.new('S', 'SUBSURF'); x.levels = x.render_levels = 1; x = ob.modifiers.new('T', 'SOLIDIFY'); x.thickness = .003
    bpy.data.objects.remove(o); return r
if __name__ == '__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True); pasang(); p = sys.argv[1]; D = json.load(open(p)); R = [buat(n, s) for n, s in D.items()]
    bpy.data.libraries.write(p.replace('.json', '.blend'), {o for o in bpy.data.objects}, compress=True); print('TOKOH', list(D), round(os.path.getsize(p.replace('.json', '.blend')) / 1e6, 1), 'MB')
