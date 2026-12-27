"""Uji angka perabot.py dan ruang.py (tanpa merender): python3 blender3d/uji_perlengkapan.py [benda|ruang|tempat] [banyak seed] [nama tempat]
benda: semua gaya berdiri di lantai (alas z = 0) dan daun pintu/jendela tidak menembus kusennya di semua sudut.
ruang: tiap ruangan dengan banyak seed dan ukuran; dua benda tidak boleh saling masuk lebih dari 1 cm, kaki menapak, jalur pintu bebas."""
import sys, os, math, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import bpy, kit; from mathutils import Vector; from mathutils.bvhtree import BVHTree; import perabot as P
def jala(O):
    """Segitiga dunia dari daftar objek + titik contoh di permukaannya."""
    dg = bpy.context.evaluated_depsgraph_get(); V, F, n = [], [], 0
    for o in O:
        if o.type not in ('MESH', 'CURVE', 'FONT') or 'helai' in o.name or o.hide_render: continue
        e = o.evaluated_get(dg); me = e.to_mesh(); me.calc_loop_triangles(); v = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', v); t = np.empty(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get('vertices', t); M = np.array(o.matrix_world); V.append(v.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]); F.append(t.reshape(-1, 3) + n); n += len(V[-1]); e.to_mesh_clear()
    if not V: return None
    V, F = np.concatenate(V), np.concatenate(F); a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]; L = np.linalg.norm(np.cross(b - a, c - a), axis=1); g = np.random.default_rng(1); i = g.choice(len(F), 1500, p=L / L.sum()); u, v = g.uniform(0, 1, (2, 1500)); q = u + v > 1; u[q], v[q] = 1 - u[q], 1 - v[q]
    return BVHTree.FromPolygons(V.tolist(), F.tolist()), np.concatenate([a[i] + (b - a)[i] * u[:, None] + (c - a)[i] * v[:, None], V[::max(1, len(V) // 800)]]), V.min(0), V.max(0)
def dalam(A, B):
    if A is None or B is None or (A[2] > B[3] - .004).any() or (B[2] > A[3] - .004).any(): return 0
    m = 0
    for X, Y in ((A, B), (B, A)):
        W = X[1][((X[1] > Y[2]) & (X[1] < Y[3])).all(1)]
        for z in W:
            q = Y[0].find_nearest(Vector(z))
            if q[3] > m and (Vector(z) - q[0]).normalized().dot(q[1]) < -.6: m = q[3]
    return m
def segar(): bpy.context.view_layer.update()
GANTUNG = ('jam', 'bingkai', 'gorden', 'jendela', 'bantal')
def uji_benda():
    buruk = 0
    for n in ('pintu', 'meja', 'jendela', 'kursi', 'kasur', 'lemari', 'rak', 'piring', 'gelas', 'sandal', 'lampu', 'jam', 'pagar', 'pot', 'pohon', 'alas'):
        kit.reset(); kunci = 'tanaman' if n == 'pot' else 'gaya'; getattr(P, n)()
        for g in P.GAYA[n]:
            kit.reset(); b = getattr(P, n)(**{kunci: g}); segar(); J = jala(b.e.children_recursive); lo = J[2][2]
            if n not in GANTUNG + ('pohon',) and (n, g) not in (('rak', 'dinding'), *(('lampu', q) for q in ('bohlam', 'kap', 'gantung', 'neon', 'dinding', 'teplok'))) and abs(lo) > .009: buruk += 1; print('ALAS', n, g, round(lo, 3))
    for g in P.GAYA['pintu']:
        for en in ('kiri', 'kanan'):
            for ay in ('dalam', 'luar'):
                for dn in (1, 2):
                    kit.reset(); b = P.pintu(gaya=g, engsel=en, ayun=ay, daun=dn, grendel=g == 'tua'); K = [o for o in b.e.children if o.type == 'MESH']; x = 0
                    for a in (0, 20, 45, 90, 130, 170):
                        b.buka(a); segar(); k = jala(K)
                        for e, _ in b.daun: x = max(x, dalam(k, jala([o for o in e.children if o.name.startswith('daun')])))
                        if a == 90: y = b.gagang('depan').y; assert (y < 0) == (ay == 'dalam'), (g, en, ay, y)
                    if x > .006: buruk += 1; print('KUSEN', g, en, ay, dn, 'masuk %.1f cm' % (x * 100))
    for g in ('kaca', 'kotak', 'krepyak'):
        kit.reset(); b = P.jendela(gaya=g); K = [o for o in b.e.children if o.type == 'MESH']; x = 0
        for a in (0, 30, 90, 150): b.buka(a); segar(); k = jala(K); x = max([x] + [dalam(k, jala(e.children)) for e, _ in b.daun])
        if x > .006: buruk += 1; print('KUSEN jendela', g, 'masuk %.1f cm' % (x * 100))
    print('BENDA bermasalah', buruk)
def uji_tempat(N=6, nama=None):
    """Semua tempat di tempat.py: benda besar tidak saling masuk > 1,5 cm dan tidak menembus dinding."""
    import tempat as T; buruk = 0; tipis = ('sajadah', 'karpet', 'daun', 'tirai', 'kabel', 'pagar', 'handuk', 'cermin', 'papan_tulis', 'jam', 'bingkai', 'lampu')
    for n, f in T.TEMPAT.items():
        if nama and n != nama: continue
        for sd in range(1, N + 1):
            kit.reset(); L = f(sd); segar(); B = {k: b for k, b in L.isi.items() if hasattr(b, 'e') and not k.startswith(tipis) and not k.startswith('pohon')}; J = {k: jala([o for o in b.e.children_recursive]) for k, b in B.items()}; W = {o.name: jala([o]) for o in bpy.context.scene.objects if o.type == 'MESH' and o.name.startswith(('dinding_', 'tembok_gang'))}; X = []; K = list(J)
            for i, p in enumerate(K):
                for q in K[i + 1:]:
                    m = dalam(J[p], J[q])
                    if m > .015: X.append(f'{p} x {q} {m * 100:.1f} cm')
                for w, j in W.items():
                    m = dalam(J[p], j)
                    if m > .015: X.append(f'{p} x {w} {m * 100:.1f} cm')
            buruk += len(X); print(n, sd, 'AMAN' if not X else X, '| isi:', len(L.isi), flush=True)
    print('TEMPAT bermasalah', buruk)
if __name__ == '__main__':
    apa = sys.argv[1] if len(sys.argv) > 1 else 'benda'
    if apa == 'benda': uji_benda()
    elif apa == 'tempat': uji_tempat(int(sys.argv[2]) if len(sys.argv) > 2 else 6, sys.argv[3] if len(sys.argv) > 3 else None)
    else: from ruang import uji_ruang; uji_ruang(int(sys.argv[2]) if len(sys.argv) > 2 else 6)
