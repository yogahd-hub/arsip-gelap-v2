"""Mesin tangan untuk semua tokoh dan semua part. Dipakai sebagai kelas induk Manusia.
Kerangka telapak (tiap tangan): F = arah jari, N = keluar dari telapak, S = ke sisi jempol; titik nol = tengah telapak.
Alur tiap frame:  pose badan -> m.letak(...) / m.pegang(...) -> pose jari (genggam_hp, ketik_hp, genggam_gagang, pegang_gelas, pegang_kunci, tunjuk, rileks) -> benda ikut tangan.
  m.pegang('r', benda, dunia, 'hp')   lengan diarahkan supaya benda berada di matriks dunia, benda ditempel ke tulang tangan, jari menggenggam
  m.letak('r', titik, F, N)           telapak di titik dunia, jari ke arah F, telapak menghadap N
  a = m.ambil('r'); m.pasang_pose('r', a, b, q)   campur dua pose lengan+jari"""
import bpy, math
from mathutils import Matrix, Quaternion, Vector
JR = ('index', 'middle', 'ring', 'pinky')
def _bingkai(a, b):
    """Matriks putar: sumbu x = a, y = bagian b yang tegak lurus a."""
    a = Vector(a).normalized(); b = Vector(b); b = (b - a * a.dot(b)).normalized(); return Matrix((a, b, a.cross(b))).transposed()
class Tangan:
    def _siap_tangan(s):
        B = s.r.data.bones; s.tg = {}
        for k in 'lr':
            h = lambda n: B[f'{n}_{k}'].head_local.copy(); w = h('hand'); m1 = h('middle_01'); F = (m1 - w).normalized(); S = h('index_01') - h('pinky_01'); S = (S - F * F.dot(S)).normalized(); N = F.cross(S); d = (B[f'middle_03_{k}'].tail_local - B[f'middle_03_{k}'].head_local).normalized(); N = N if N.dot(d) > 0 else -N
            R = Matrix((F, S, N)).transposed(); c = w.lerp(m1, .62); s.tg[k] = dict(R=R, c=c, w=w, F=F, S=S, N=N, p=(m1 - w).length, d1=(h('lowerarm') - h('upperarm')).normalized(), d2=(w - h('lowerarm')).normalized(), l1=(h('lowerarm') - h('upperarm')).length, l2=(w - h('lowerarm')).length)
            t = s.tg[k]; t['hg'] = t['d1'].cross(t['d2']).normalized(); t['sb'] = {j: ((B[f'{j}_02_{k}'].head_local - B[f'{j}_01_{k}'].head_local).normalized().cross(N)).normalized() for j in JR}; a = (B[f'thumb_03_{k}'].tail_local - B[f'thumb_01_{k}'].head_local).normalized(); t['jf'] = a.cross((N * .75 - S * .65).normalized()).normalized(); t['jo'] = F.copy() * (1 if F.cross(S).dot(N) > 0 else -1)
        s.kena = {}
    # ---------- jari
    def _sumbu(s, tulang, sb, a, *lain):
        q = Quaternion(sb, math.radians(a))
        for v, w in lain: q = Quaternion(v, math.radians(w)) @ q
        b = s.B[tulang]; s.r.pose.bones[tulang].rotation_quaternion = b.inverted() @ q @ b
    def tekuk(s, k, jari, a, b=None, c=None, buka=0):
        """Tekuk satu jari ke arah telapak: pangkal a, tengah b, ujung c (derajat). buka = melebar ke arah jempol."""
        t = s.tg[k]; b = a if b is None else b; c = b * .6 if c is None else c; sb = t['sb'][jari]; s._sumbu(f'{jari}_01_{k}', sb, a, (t['N'], buka * (1 if t['N'].cross(t['F']).dot(t['S']) > 0 else -1))); s._sumbu(f'{jari}_02_{k}', sb, b); s._sumbu(f'{jari}_03_{k}', sb, c)
    def jempol(s, k, lawan=0, tekuk=0, ujung=None):
        """lawan = jempol berayun ke depan telapak (0 terbuka .. 60), tekuk = melipat ke arah jari."""
        t = s.tg[k]; s._sumbu(f'thumb_01_{k}', t['jo'], lawan, (t['jf'], tekuk * .35)); s._sumbu(f'thumb_02_{k}', t['jf'], tekuk * .7); s._sumbu(f'thumb_03_{k}', t['jf'], tekuk if ujung is None else ujung)
    def jari(s, k, a, jempol=None):
        """Semua jari menekuk a derajat; jempol ikut melipat (default setengahnya)."""
        for i, j in enumerate(JR): s.tekuk(k, j, a * (.75 + .06 * i), a * 1.1, a * .7)
        q = a * .5 if jempol is None else jempol; s.jempol(k, min(45, q), q * .8)
    def rileks(s, k, a=1):
        """Tangan bebas: jari sedikit menekuk, makin ke kelingking makin menekuk."""
        for j, x in zip(JR, (10, 15, 20, 24)): s.tekuk(k, j, x * a, x * 1.3 * a + 5, x * .7 * a + 3)
        s.jempol(k, 6 * a, 10 * a)
    def tunjuk(s, k):
        s.tekuk(k, 'index', 2, 5, 3); [s.tekuk(k, j, 72, 88, 55) for j in JR[1:]]; s.jempol(k, 43, -8, 56)
    def genggam_hp(s, k):
        for j, x in zip(JR, ((-14, 12, 22), (-18, 44, 68), (-15, 43, 68), (-12, 20, 62))): s.tekuk(k, j, *x)
        s.jempol(k, 0, 30, 26)
    def ketik_hp(s, k, q=0):
        """Genggam HP satu tangan, jempol menggeser layar: q 0 = bawah, 1 = atas."""
        s.genggam_hp(k); s.jempol(k, 52 - 18 * q, 15 - 22 * q, 62 - 34 * q)
    def genggam_gagang(s, k):
        [s.tekuk(k, j, 52, 78, 48) for j in JR]; s.jempol(k, 40, -6, 44)
    def pegang_gelas(s, k):
        for j, x in zip(JR, ((16, 32, 26), (18, 34, 28), (20, 36, 28), (24, 38, 28))): s.tekuk(k, j, *x)
        s.jempol(k, 8, 42, -8)
    def pegang_kunci(s, k):
        s.tekuk(k, 'index', 48, 20, 5); [s.tekuk(k, j, 62, 80, 50) for j in JR[1:]]; s.jempol(k, 6, 22, 6)
    # letak benda dalam kerangka telapak: (tengah F,S,N), sumbu y benda (F,S,N), sumbu z benda (F,S,N)
    GENGGAM = dict(hp=((.018, -.002, .0235), (.50, .87, 0), (0, 0, 1)), gelas=((.047, .004, .060), (1, 0, 0), (0, 1, 0)), gagang=((.034, 0, .026), (0, 0, -1), (1, 0, 0)), kunci=((.027, .026, .071), (0, 0, -1), (.77, -.63, 0)))
    POSE = dict(hp='genggam_hp', gelas='pegang_gelas', gagang='genggam_gagang', kunci='pegang_kunci')
    def _off(s, k, jenis):
        c, y, z = s.GENGGAM[jenis] if isinstance(jenis, str) else jenis; z = Vector(z).normalized(); y = Vector(y); y = (y - z * z.dot(y)).normalized()
        M = Matrix((y.cross(z), y, z)).transposed()
        if s.tg[k]['F'].cross(s.tg[k]['S']).dot(s.tg[k]['N']) < 0: M = Matrix.Diagonal((1, 1, 1)) @ M; x = y.cross(z) * -1; M = Matrix((x, y, z)).transposed()   # tangan cermin: kerangka F,S,N kidal
        o = M.to_4x4(); o.translation = Vector(c) * s.S / .888; return o
    def _kerangka(s, k):
        t = s.tg[k]; M = t['R'].to_4x4(); M.translation = t['c']; return M
    def telapak(s, k):
        """Matriks dunia kerangka telapak sekarang (kolom F, S, N)."""
        bpy.context.view_layer.update(); b = s.r.pose.bones['hand_' + k]; return s.r.matrix_world @ b.matrix @ b.bone.matrix_local.inverted() @ s._kerangka(k)
    # ---------- lengan
    def letak(s, k, titik=None, F=None, N=None, siku=None, M=None, bahu=0):
        """IK eksak: telapak di titik dunia, jari ke F, telapak menghadap N. siku = arah dunia yang disukai siku. Kembalikan jarak meleset (m)."""
        bpy.context.view_layer.update(); t = s.tg[k]; W = s.r.matrix_world; Wi = W.inverted(); P = s.r.pose.bones; q = 1 if k == 'l' else -1
        if M is None: F = (Wi.to_3x3() @ Vector(F)).normalized(); N = Wi.to_3x3() @ Vector(N); N = (N - F * F.dot(N)).normalized(); S = F.cross(N); S = S if (t['F'].cross(t['N']).dot(t['S']) > 0) else -S; Rt = Matrix((F, S, N)).transposed(); c = Wi @ Vector(titik)
        else: A = Wi @ M; Rt = A.to_3x3().normalized(); c = A.translation
        Dh = Rt @ t['R'].inverted(); w = c - Dh @ (t['c'] - t['w']); kl = P['clavicle_' + k]; Dk = (kl.matrix @ kl.bone.matrix_local.inverted()); o = Dk @ s.r.data.bones['upperarm_' + k].head_local; Dk3 = Dk.to_3x3().normalized()
        v = w - o; d = v.length; mx = (t['l1'] + t['l2']) * .995; mn = abs(t['l1'] - t['l2']) + .03; e = max(mn, min(mx, d)); u = v / d; w2 = o + u * e; a = (t['l1'] ** 2 - t['l2'] ** 2 + e * e) / (2 * e); h = math.sqrt(max(1e-8, t['l1'] ** 2 - a * a)); pl = Vector((.55 * q, .35, -1)) if siku is None else Wi.to_3x3() @ Vector(siku); pl = pl - u * u.dot(pl); pl.normalize(); el = o + u * a + pl * h
        d1 = (el - o).normalized(); d2 = (w2 - el).normalized(); hg = d1.cross(d2).normalized(); D1 = _bingkai(d1, hg) @ _bingkai(t['d1'], t['hg']).inverted(); D2 = _bingkai(d2, hg) @ _bingkai(t['d2'], t['hg']).inverted()
        r = (D2.inverted() @ Dh).to_quaternion(); pr = Vector((r.x, r.y, r.z)).dot(t['d2']); tw = 2 * math.atan2(pr, r.w); tw = (tw + math.pi) % (2 * math.pi) - math.pi; D2 = D2 @ Quaternion(t['d2'], tw * .65).to_matrix(); s.pelintir = math.degrees(tw)
        for n, Dp, D in (('upperarm_', Dk3, D1), ('lowerarm_', D1, D2), ('hand_', D2, Dh)): b = s.B[n + k]; P[n + k].rotation_quaternion = b.inverted() @ (Dp.inverted() @ D).to_quaternion() @ b
        s.meleset = (w2 - w).length; s.kena[k] = max(s.kena.get(k, 0), s.meleset); return s.meleset
    def pegang(s, k, benda, dunia, jenis, siku=None, jari=True):
        """Tangan k memegang benda di matriks dunia itu; benda ditempel ke tulang tangan, bukan ke kepala atau udara."""
        off = s._off(k, jenis); s.letak(k, M=Matrix(dunia) @ off.inverted(), siku=siku); jari and getattr(s, s.POSE[jenis])(k); s.ikut(k, benda, jenis); return s.meleset
    def ikut(s, k, benda, jenis): benda.matrix_world = s.telapak(k) @ s._off(k, jenis)
    def ambil(s, k): return {n: s.r.pose.bones[n].rotation_quaternion.copy() for n in [f'{a}_{k}' for a in ('upperarm', 'lowerarm', 'hand')] + [f'{j}_{i}_{k}' for j in JR + ('thumb',) for i in ('01', '02', '03')]}
    def pasang_pose(s, k, a, b=None, q=0):
        for n, x in a.items(): s.r.pose.bones[n].rotation_quaternion = x if b is None else x.slerp(b[n], q)
