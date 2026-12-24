"""Memakai tokoh dari tokoh.blend: bahan, pose, dan gerak jalan. Tidak butuh MPFB."""
import bpy, math
from mathutils import Quaternion, Vector
from kit import mat
WARNA = {'kulit': (.40, .235, .155), 'baju': (.20, .25, .27), 'celana': (.03, .03, .035), 'sarung': (.085, .022, .028), 'rambut': (.010, .008, .007), 'peci': (.012, .012, .015), 'kerudung': (.035, .075, .065), 'iris': (.022, .010, .006)}
class Manusia:
    """tokoh = Manusia('set/tokoh.blend', 'bapak', loc, rz, warna={'baju': (r,g,b)}). Tanpa putaran menghadap -Y."""
    def __init__(s, berkas, nama, loc=(0, 0, 0), rz=0, warna=None, parent=None):
        with bpy.data.libraries.load(berkas) as (a, b): b.objects = [o for o in a.objects if o == nama or o.startswith(nama + '.')]
        s.r = None; s.o = {}; W = {**WARNA, **(warna or {})}
        for o in b.objects:
            bpy.context.scene.collection.objects.link(o)
            if o.type == 'ARMATURE': s.r = o; continue
            k = o.name.split('.')[1]; s.o[k] = o; o.data.materials.clear(); c = W.get('rambut' if k == 'rambut2' else k, (.5, .5, .5)); g = tuple(q * .6 for q in c); K = f'{nama}_{k}'
            o.data.materials.append({'kulit': lambda: mat(K, c, .47, color2=tuple(q * .82 for q in c), nscale=26, sss=.12, attr=True, bump=.16, bscale=190, coat=.08), 'mata': lambda: mat(K, (.60, .57, .53), .12, coat=1), 'gigi': lambda: mat(K, (.45, .41, .33), .35), 'iris': lambda: mat(K, c, .1, coat=1), 'pupil': lambda: mat(K, (.002, .002, .002), .05, coat=1), 'rambut': lambda: mat(K, c, .42, bump=.8, bscale=140), 'rambut2': lambda: mat(K, c, .42, bump=.8, bscale=140), 'peci': lambda: mat(K, c, .75, bump=.2, bscale=300)}.get(k, lambda: mat(K, c, .85, color2=g, nscale=8, bump=.4, bscale=34))())
        s.r.hide_render = True; s.r.location = loc; s.r.rotation_euler.z = rz; s.r.parent = parent; s.z = loc[2]
        s.B = {}
        for p in s.r.pose.bones: p.rotation_mode = 'QUATERNION'; s.B[p.name] = p.bone.matrix_local.to_quaternion()
        s.S = s.r.data.bones['pelvis'].head_local.z / .87; s.diam()
    def putar(s, tulang, x=0, y=0, z=0):
        """Putar tulang (derajat) terhadap sumbu badan: x- = ke depan, y+ = condong ke kiri tokoh, z = menoleh."""
        q = Quaternion((0, 0, 1), math.radians(z)) @ Quaternion((0, 1, 0), math.radians(y)) @ Quaternion((1, 0, 0), math.radians(x)); b = s.B[tulang]; s.r.pose.bones[tulang].rotation_quaternion = b.inverted() @ q @ b
    def diam(s):
        for q, k in ((1, 'l'), (-1, 'r')): s.putar('upperarm_' + k, 4, 33 * q); s.putar('lowerarm_' + k, 12, 8 * q); s.putar('thigh_' + k, 0, 5 * q); s.putar('calf_' + k, 0, 0); s.putar('foot_' + k, 0, -3 * q); s.jari(k, 18)
    def jari(s, k, a):
        for j in ('index', 'middle', 'ring', 'pinky'):
            for n in ('01', '02', '03'): s.putar(f'{j}_{n}_{k}', a)
    def kepala(s, z=0, x=0, y=0): s.putar('neck_01', x * .4, y * .4, z * .4); s.putar('head', x * .6, y * .6, z * .6)
    def langkah(s, jarak, lari=0, ayun=1):
        """jarak = meter ditempuh; lari 0 (jalan) .. 1 (lari). Kembalikan panjang satu siklus."""
        L = (1.15 + 1.1 * lari) * s.S; f = jarak / L * 2 * math.pi; A = 22 + 20 * lari
        for i, k in enumerate('lr'):
            q = f + i * math.pi; sg = 1 if k == 'l' else -1; t = math.sin(q); fl = max(0, math.cos(q)); lt = (8 + 38 * fl ** 1.2 * (1 + .9 * lari))
            s.putar('thigh_' + k, -A * t - 6 - 10 * lari - 6 * fl, 5 * sg); s.putar('calf_' + k, lt); s.putar('foot_' + k, A * t * .35 - lt * .30 + 4, -3 * sg)
            s.putar('upperarm_' + k, 4 + ayun * (16 + 26 * lari) * t, 33 * sg); s.putar('lowerarm_' + k, -8 - 55 * lari - ayun * 6 * t, 8 * sg)
        s.putar('spine_01', -3 - 9 * lari, 0, 4 * math.sin(f)); s.putar('spine_03', 0, 0, -8 * math.sin(f) * ayun); s.r.location.z = s.z - .012 + .020 * abs(math.cos(f)) * (1 + 1.5 * lari); return L
