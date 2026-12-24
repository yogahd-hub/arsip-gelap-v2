"""Cek otomatis benda/tokoh yang saling tembus di semua shot. python3 cek_tembus.py <set> [shot,shot] -> daftar pasangan + kedalaman (cm).
Kelompok = benda paling atas (induk). Dua benda diam tidak dicek (itu susunan ruangan). Lewati pasangan yang sengaja menempel: o['tempel'] = 1 pada benda/induknya."""
import sys, os, json, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); st = sys.argv[1]; sys.path[:0] = [os.path.join(D, st), D]
import bpy, kit, scenes; from mathutils import Vector; from mathutils.bvhtree import BVHTree
R = json.load(open(f'{D}/{st}/rencana.json')); pilih = sys.argv[2].split(',') if len(sys.argv) > 2 else None; buruk = 0; BATAS = .012
def atas(o):
    while o.parent: o = o.parent
    return o
for sh in R['shots']:
    if pilih and sh['id'] not in pilih: continue
    kit.reset(); u = scenes.SHOTS[sh['id']](); d = sh['n'] / R['fps']; hasil = {}; gerak = {}; F = np.linspace(0, sh['n'] - 1, max(6, min(16, sh['n'] // 9))).round()
    O = [o for o in bpy.context.scene.objects if o.type in ('MESH', 'CURVE') and not o.name.endswith('.tabrak') and '.helai' not in o.name and not o.hide_render]; tokoh = {atas(o).name for o in O if atas(o).type == 'ARMATURE' or atas(o).get('tokoh')}; M0 = {}; tree0 = {}
    for f in F:
        u(f / R['fps'], d); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); T = {}
        for o in O:
            M = tuple(round(x, 5) for r in o.matrix_world for x in r); a = atas(o).name
            if o not in M0: M0[o] = M
            elif M0[o] != M: gerak[a] = 1
            if o in tree0 and a not in tokoh and M == tree0[o][0]: T[o] = tree0[o][1]; continue
            e = o.evaluated_get(dg); me = e.to_mesh()
            if not me or not len(me.polygons): continue
            v = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3) @ np.array(o.matrix_world)[:3, :3].T + np.array(o.matrix_world)[:3, 3]; b = BVHTree.FromPolygons([tuple(x) for x in v], [tuple(p.vertices) for p in me.polygons]); T[o] = (b, v, v.min(0), v.max(0)); tree0[o] = (M, T[o]); e.to_mesh_clear()
        for r in [o for o in bpy.context.scene.objects if o.type == 'ARMATURE']:   # lengan/tangan tokoh terhadap badan, paha, dan kepalanya sendiri
            tj, jr = [], []; PJ = ('lowerarm', 'hand', 'thumb', 'index', 'middle', 'ring', 'pinky')
            for o in T:
                if o.parent != r or not o.vertex_groups or '.tabrak' in o.name: continue
                e = o.evaluated_get(dg); me = e.to_mesh(); nm = [g.name for g in o.vertex_groups]; W = [max(((g.weight, nm[g.group]) for g in v.groups if g.group < len(nm)), default=(0, ''))[1] for v in me.vertices]; v = T[o][1]
                bg = o.name.split('.')[-1]
                if bg in ('kulit', 'baju'): tj += [(o.name, W[i].split('_')[0], v[i]) for i in range(0, len(W), 5) if W[i].startswith(PJ)]
                if bg in ('baju', 'celana', 'bawahan', 'kulit'):
                    ps = [tuple(p.vertices) for p in me.polygons if all(W[i].startswith(('spine', 'pelvis', 'thigh', 'calf', 'head') if bg != 'kulit' else ('head',)) for i in p.vertices)]
                    if ps: jr.append((o.name, BVHTree.FromPolygons([tuple(x) for x in v], ps)))
                e.to_mesh_clear()
            A0, A1 = (r.matrix_world @ r.pose.bones[n].head for n in ('pelvis', 'neck_01')); sb = A1 - A0
            for nb, b in jr:
                for na, w, z in tj:
                    q = b.find_nearest(Vector(z), .09)
                    if q[0] is not None and (Vector(z) - q[0]).normalized().dot(q[1]) < -.5:
                        if nb.endswith('.baju'):   # pastikan benar-benar di dalam: dari titik itu ke arah luar badan harus kena kain
                            c = A0 + sb * ((Vector(z) - A0).dot(sb) / sb.dot(sb)); h = Vector(z) - c
                            if h.length < 1e-4 or b.ray_cast(Vector(z), h.normalized(), .25)[0] is None: continue
                        k = (f'{na} [{w}]', nb + ' (badan sendiri)'); hasil[k] = max(hasil.get(k, (0, 0)), (q[3], f))
        L = list(T)
        for i, p in enumerate(L):
            for q in L[i + 1:]:
                a, b = atas(p), atas(q)
                if a == b or a.get('tempel') or b.get('tempel') or p.get('tempel') or q.get('tempel') or not ({a.name, b.name} & (tokoh | set(gerak))): continue
                A, B = T[p], T[q]
                if (A[2] > B[3]).any() or (B[2] > A[3]).any() or not A[0].overlap(B[0]): continue
                dl = 0
                for X, Y in ((A, B), (B, A)):
                    w = X[1][((X[1] > Y[2] - .06) & (X[1] < Y[3] + .06)).all(1)]
                    for z in w[::max(1, len(w) // 900)]:
                        n = Y[0].find_nearest(Vector(z))
                        if n[0] is not None and (Vector(z) - n[0]).normalized().dot(n[1]) < -.5: dl = max(dl, n[3])
                k = (p.name, q.name); hasil[k] = max(hasil.get(k, (0, 0)), (dl, f))
    X = sorted(((v[0], v[1], k) for k, v in hasil.items() if v[0] > BATAS), reverse=True); buruk += len(X); print(sh['id'], 'AMAN' if not X else 'TEMBUS', flush=True)
    for v, f, k in X[:8]: print(f'   {k[0]} x {k[1]}: {v * 100:.1f} cm di frame {int(f)}')
print('TOTAL', buruk)
