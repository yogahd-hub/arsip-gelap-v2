"""Gambar rekaman Part 3 dan 4 (untuk layar HP). python3 menit3/buat_cctv.py [nama ...]"""
import os, sys; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.dirname(D)]
import bpy, kit, cv2, numpy as np; from scenes import *
def foto(nm, c, a, b, no, jam, w=540):
    if c: c.at(a, b)
    S = bpy.context.scene; r = S.render; y = S.cycles; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y = w, w * 3 // 4; y.samples = 12; y.use_denoising = True; y.max_bounces = 3; y.min_transparent_bounces = 64; S.view_settings.exposure = 1.0; r.image_settings.file_format = 'JPEG'; f = f'{D}/cctv/{nm}.jpg'; r.filepath = f; bpy.ops.render.render(write_still=True); im = cv2.imread(f).astype(np.float32); im[::4] *= .72; im = im.clip(0, 255).astype(np.uint8)
    if no: cv2.putText(im, f'CAM 0{no}', (16, 34), 0, .85, (190, 255, 200), 2, 16); s = cv2.getTextSize(jam, 0, .95, 2)[0][0]; cv2.putText(im, jam, (w - s - 14, w * 3 // 4 - 16), 0, .95, (190, 255, 200), 2, 16)
    cv2.imwrite(f, im, [1, 90])
G = lambda: (kit.reset(), suasana(.004, (.002, .010, .004), (0, .002, .001)))
A = sys.argv[1:]; mau = lambda k: not A or k in A
def depan(): G(); R = RuangT(0); hijau((-1.0, 6.8, 2.75), (1.3, 11.2, .8), 130, .5); hijau((2.0, 9.4, 2.7), (1.5, 11.6, .9), 45, .4); return R
def tegak(j, z=None): j.n.diam(); j.n.r.location.z = j.n.z; j.n.kepala(x=16); j.ayun(0, 0); j.akhir()
if mau('tangkap'): depan(); r = Rani((1.28, 11.42, 0), pi); r.n.putar('upperarm_l', -50, 14); r.n.putar('lowerarm_l', -40); r.akhir(0); j = Surya((1.80, 10.80, 0), pi + .35); tegak(j); foto('tangkap', Cam(36), (-.6, 7.3, 2.5), (1.40, 11.2, 1.12), 2, '00:09:00')
if mau('pintu_kosong'): depan(); foto('pintu_kosong', Cam(36), (-.6, 7.3, 2.5), (1.40, 11.2, 1.12), 2, '00:09:50')
def tangga(): G(); R = RuangT(0); hijau((-.6, 6.0, 2.75), (2.2, 8.6, .8), 130, .5); hijau((.6, 10.8, 2.7), (2.5, 9.2, .9), 60, .4); return R
if mau('ke_tangga'): tangga(); j = Surya((1.45, 7.75, 0), 2.35); j.n.langkah(.3, 0, .35); j.n.r.rotation_euler.z = 2.35; j.n.kepala(x=10); j.ayun(.3); j.akhir(); foto('ke_tangga', Cam(30), (-1.6, 5.4, 2.6), (1.75, 8.6, 1.0), 2, '00:10:25')
if mau('rani_tangga'): tangga(); hijau((1.4, 8.6, 1.6), (2.7, 9.2, 1), 9, .3); r = Rani((2.62, 9.18, 0), MK + .2); r.n.kepala(x=8); r.n.ekspresi(takut=.8); r.akhir(0); foto('rani_tangga', Cam(46), (.35, 7.55, 1.95), (2.55, 9.15, .98), 2, '00:11:30')
def duduk_sari(k): y = Sari((0, 0, 0)); ringkuk(y.n, .10, 2.35, -.42, 0, 14, k); v = peluk_lutut(y.n, -.42); [pasang(y.n, a, b) for a, b in zip('lr', v)]; y.n.ekspresi(sedih=.75, takut=.4); y.akhir(0); return y
if mau('sari_jauh'): kit.reset(); hijau_c(); duduk_sari((24, 0, 0)); foto('sari_jauh', Cam(27), (-1.18, .30, 2.12), (.10, 2.4, .72), 4, '00:11:35')
if mau('sari_muka'): kit.reset(); hijau_c(); hijau((-.7, 1.0, 1.3), (.1, 2.3, .8), 16, .3); duduk_sari((-50, -4, 0)); foto('sari_muka', Cam(92), (-.80, .62, 1.62), (.055, 2.24, .73), 4, '00:12:00')
if mau('jas_jaga'): G(); K = Kamar(kursi=None, nyala=0, pintu=1.45); hijau((.9, .5, 2.6), (-.1, 2.6, .5), 90, .5); j = Surya((.0, 2.45, 0), 2.62); tegak(j); foto('jas_jaga', Cam(24), (1.32, .16, 2.52), (-.02, 2.7, 1.12), 3, '00:12:40')
if mau('berdua'):
    kit.reset(); hijau_c(); y = Sari((0, 0, 0)); ringkuk(y.n, .42, 2.45, -.55, 0, 14, (-24, 10, 0)); v = peluk_lutut(y.n, -.55); [pasang(y.n, a, b) for a, b in zip('lr', v)]; y.n.ekspresi(sedih=.8); y.akhir(0); r = Rani((0, 0, 0)); ringkuk(r.n, -.10, 2.55, -.40, 0, 12, (-24, -6, 0)); v = peluk_lutut(r.n, -.40); [pasang(r.n, a, b) for a, b in zip('lr', v)]; r.n.ekspresi(takut=.8); r.akhir(0); foto('berdua', Cam(54), (-1.18, .30, 2.12), (.14, 2.48, .55), 4, '00:16:35')
if mau('muka_rani'): kit.reset(); suasana(.001, (0, 0, 0), (0, 0, 0)); r = Rani((0, 0, 0), 0); r.n.ekspresi(takut=.5); r.akhir(0); h = titik(r.n, 'head', False); light('AREA', (.3, -.9, h.z - .2), 2.5, HJ, .3, target=tuple(h), gl=False); foto('muka_rani', Cam(60), (0, -1.0, h.z + .03), (0, 0, h.z + .05), 0, '')
