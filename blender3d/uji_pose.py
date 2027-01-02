"""Uji angka semua gerakan pose.py pada satu tokoh: python3 blender3d/uji_pose.py <set> <tokoh> [gerak,gerak]
Kaki: tinggi titik terendah sol terhadap lantai (cm, - = tenggelam). Gelincir: geser telapak yang sedang menapak (cm/langkah) waktu jalan().
Baju: seberapa dalam lengan masuk badan, dan berapa banyak kulit kaki keluar dari kain (cm). Rambut: persen titik helai yang masuk badan/baju."""
import sys, os, time, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import bpy, kit; from mathutils import Vector; from mathutils.bvhtree import BVHTree; kit.reset(); from manusia import Manusia; import pose
st, nm = sys.argv[1:3]; L = sys.argv[3].split(',') if len(sys.argv) > 3 else list(pose.DAFTAR); m = Manusia(f'{D}/{st}/tokoh.blend', nm, rambut=.4); FR = 5; buruk = []; L = [a for a in L if not pose.JANGAN.get(a, set()) & set(m.m['pakai'])]
def jala(o, dg, sel=None):
    e = o.evaluated_get(dg); me = e.to_mesh(); v = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', v); M = np.array(e.matrix_world); v = v.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]; g = [x.name for x in o.vertex_groups]; w = np.array([max(((x.weight, g[x.group]) for x in q.groups if x.group < len(g)), default=(0, ''))[1] for q in me.vertices]); p = [tuple(x.vertices) for x in me.polygons]; e.to_mesh_clear(); return v, w, p
def pohon(v, p, w, a): q = np.char.startswith(w.astype(str), a[0]); [q := q | np.char.startswith(w.astype(str), x) for x in a[1:]]; p = [x for x in p if q[list(x)].all()]; return BVHTree.FromPolygons(v.tolist(), p) if p else None
def dalam(t, P, A, B, mx=.09):
    """Titik lengan yang benar-benar di dalam badan: menghadap ke dalam DAN ke arah luar masih kena kain (cara cek_tembus.py)."""
    h = 0; A, B = Vector(A), Vector(B); d = B - A
    for z in map(Vector, P):
        n = t.find_nearest(z, mx)
        if n[0] is None or (z - n[0]).normalized().dot(n[1]) > -.5: continue
        c = z - (A + d * ((z - A).dot(d) / d.dot(d)))
        if c.length > 1e-4 and t.ray_cast(z, c.normalized(), .25)[0] is not None: h = max(h, n[3])
    return h
SOL = [q for q in m.o if q.split('_')[0] in ('sol', 'sepatu', 'laras', 'sandal')] or ['kulit']; BJ = [q for q in ('baju', 'bawahan', 'celana') if q in m.o]; print(nm, m.m['pakai'], 'rambut', m.m['gaya']); tr = 0; nr = 0
for a in L:
    k = pose.klip(m, a); r = m.r; r.location.x = r.location.y = 0; r.rotation_euler.z = 0; T1 = (k.N - 1) / 30; lo = []; tb = 0; kk = 0; rb = 0
    for f in np.linspace(0, .97, FR):
        t = f * T1; pose.duduk_di(m, a, t, 0, 0, pose.tinggi_duduk(m)) if k.info['tumpu'] == 'kursi' else pose.gerak(m, a, t); m.ekspresi(); t0 = time.time(); m.rambut(t); tr += time.time() - t0; nr += 1; bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); J = {o: jala(m.o[o], dg) for o in set(SOL + BJ + ['kulit'])}
        lo.append(min(float(J[o][0][np.char.startswith(J[o][1].astype(str), 'foot') | np.char.startswith(J[o][1].astype(str), 'ball')][:, 2].min(initial=9)) for o in SOL) if k.info['tumpu'] != 'badan' else min(float(np.percentile(x[0][:, 2], .15)) for x in J.values()))
        v, w, p = J['baju' if 'baju' in J else 'kulit']; bd = pohon(v, p, w, ('spine', 'pelvis')); vk, wk, pk = J['kulit']; ln = np.concatenate([x[0][np.char.startswith(x[1].astype(str), 'hand') | np.char.startswith(x[1].astype(str), 'lowerarm')][::4] for x in ((vk, wk), (v, w))]); PB = r.pose.bones; tb = max(tb, dalam(bd, ln, r.matrix_world @ PB['pelvis'].head, r.matrix_world @ PB['neck_01'].head))
        for o in ('bawahan', 'celana', 'baju'):   # kulit kaki di balik kain: jarak keluar dari permukaan luar
            if o in J and (o != 'baju' or {'gaun', 'gamis'} & set(m.m['pakai'])):
                kn = pohon(*[J[o][i] for i in (0, 2, 1)], ('thigh', 'calf', 'pelvis')); n = nl = 0   # % kulit paha yang tidak tertutup kain dari luar
                for q in 'lr':
                    A, B = (np.array(r.matrix_world @ PB[f'{x}_{q}'].head) for x in ('thigh', 'calf')); d = B - A
                    for z in vk[wk == 'thigh_' + q][::6]:
                        u = (z - A) @ d / (d @ d)
                        if not .15 < u < .85: continue
                        c = z - A - d * u; c /= np.linalg.norm(c) + 1e-9; n += 1; nl += kn is not None and kn.ray_cast(Vector(z - c * .004), Vector(c), .6)[0] is None
                kk = max(kk, nl / n * 100 if n else 0)
                break
        if m.hr and m.hr[0]['lama']:
            h = m.hr[0]; P = np.empty(len(h['X']) * h['K'] * 3, np.float32); h['ob'].data.attributes['position'].data.foreach_get('vector', P); M = np.array(r.matrix_world); P = P.reshape(-1, h['K'], 3)[::60, 6:] @ M[:3, :3].T + M[:3, 3]; bb = pohon(v, p, w, ('spine', 'pelvis', 'clavicle', 'upperarm', 'neck')); rb += np.mean([(lambda n: n[0] is not None and (z - np.array(n[0])) @ np.array(n[1]) < -.002)(bb.find_nearest(z, .04)) for z in P.reshape(-1, 3)]) / FR * 100
    gl = 0
    if a != 'push' and k.jarak > .15 and k.info['ulang'] and k.info['tumpu'] == 'kaki':
        n = 60; TT = 2 * T1; G = m.gerak_siap; S = []; K0 = pose.napak(a)
        for i in range(n): pose.jalan(m, a, (0, 0), (0, -k.jarak * 4), i / n * TT, mundur=k.arah < 0); bpy.context.view_layer.update(); S.append([[(r.matrix_world @ r.pose.bones[b].matrix @ r.data.bones[b].matrix_local.inverted() @ Vector(v))[:] for b in G['telapak'] if b.endswith(q) for v in G['telapak'][b]] for q in 'lr'])
        for q in (0, 1):
            X = np.array([x[q] for x in S]); z = X[..., 2] - X[..., 2].min(1, keepdims=True); w = np.exp(-z / .006); w = w[1:] * w[:-1]; w /= w.sum(1, keepdims=True); v = np.linalg.norm((np.diff(X, axis=0) * w[..., None]).sum(1)[:, :2], axis=1); f = (np.arange(n) / n * 2 * (k.N - 1)).astype(int) % (k.N - 1); c = K0[f, q] & K0[f + 1, q]; gl = max(gl, v[c[1:] & c[:-1]].sum() / 2 * 100)
    lo = np.array(lo) * 100; msg = []; naik = k.info['tumpu'] == 'melayang' or a in ('jog', 'sprint', 'run-stealth', 'dodge-back')
    if lo.min() < -2: msg.append('KAKI TENGGELAM')
    if not naik and lo.max() > (4 if a == 'sleeping' else 2): msg.append('KAKI MELAYANG')
    if gl > 4: msg.append('GELINCIR')
    if tb > .02: msg.append('LENGAN MASUK BADAN')
    if kk > 3: msg.append('PAHA TERBUKA')
    if rb > 4: msg.append('RAMBUT MASUK')
    print(f'{a:18s} sol {lo.min():5.1f}..{lo.max():4.1f} gelincir {gl:4.1f} lengan {tb * 100:4.1f} kain {kk:4.0f}% rambut {rb:4.1f}%  {", ".join(msg) or "aman"}', flush=True); buruk += [a] * bool(msg)
print('BERMASALAH', len(buruk), 'dari', len(L), buruk, '| rambut %.2f dtk/frame' % (tr / max(nr, 1)))
