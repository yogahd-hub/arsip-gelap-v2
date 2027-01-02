"""Gambar layar CCTV kecil (4:3) untuk monitor di kamar jaga. python3 menit/buat_cctv.py"""
import os, sys; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.dirname(D)]
import bpy, kit, cv2, numpy as np; from scenes import *
def foto(nm, c, a, b, no, jam):
    c.at(a, b); S = bpy.context.scene; r = S.render; y = S.cycles; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y = 480, 360; y.samples = 12; y.use_denoising = True; y.max_bounces = 3; y.min_transparent_bounces = 64; S.view_settings.exposure = 1.0; r.image_settings.file_format = 'JPEG'; f = f'{D}/cctv/{nm}.jpg'; r.filepath = f; bpy.ops.render.render(write_still=True); im = cv2.imread(f).astype(np.float32); im[::4] *= .72; im = im.clip(0, 255).astype(np.uint8); cv2.putText(im, f'CAM 0{no}', (16, 34), 0, .85, (190, 255, 200), 2, 16); cv2.putText(im, jam, (370, 344), 0, .85, (190, 255, 200), 2, 16); cv2.imwrite(f, im, [1, 90])
G = lambda: (kit.reset(), suasana(.004, (.002, .010, .004), (0, .002, .001)))
def teras(mati):
    G(); m = bahan(); balok([(0, 0, -.04, 7, 4, .08), (0, -2.4, -.16, 3, .8, .12)], m['sem']); balok([(0, 2, 1.5, 7, .1, 3)], m['bt']); balok([(1, 1.93, 1.05, .95, .06, 2.1)], m['kp']); balok([(q, -1.9, 1.5, .16, .16, 3) for q in (-3.4, 3)], m['kg']); balok([(-1.6, 1.5, .42, 1.3, .45, .06), (-1.6, 1.72, .75, 1.3, .05, .5)] + [(-1.6 + q * .6, 1.5, .2, .06, .4, .4) for q in (-1, 1)], m['kg']); hijau((1, .8, 2.7), (.6, .6, 0), 4 if mati else 110, .3); foto('teras_mati' if mati else 'teras', Cam(24), (-2.9, -2.4, 2.7), (.3, 1.6, .9), 1, '22:01')
A = sys.argv[1:]
if not A: teras(0); teras(1)
def ruang(nm, jam, buka=0, jas=None):
    G(); R = Ruang(0); R.buka(buka); hijau((-1.0, 6.4, 2.75), (.8, 10, .6), 130, .5); hijau((1.6, 5.6, 2.7), (.6, 6.5, .2), 40, .5)
    if jas: j = Jas(jas, .3); j.n.langkah(.25, 0, .35); j.ayun(.25); j.akhir()
    foto(nm, Cam(22), (-2.6, 4.6, 2.6), (.9, 9, .75) if nm != 'ruang_dekat' else (1.0, 6.6, .9), 2, jam)
if not A: ruang('ruang', '21:00'); ruang('ruang_jas', '00:05', 1.62, (1.4, 10.6, 0)); ruang('ruang_dekat', '00:06', 0, (.78, 5.6, 0))
if not A: G(); K = Kamar(nyala=0, kursi=(-.05, 1.0, .5)); hijau((.9, .5, 2.6), (-.1, 2.4, .5), 80, .5); foto('kamar', Cam(20), (1.32, .16, 2.52), (-.35, 2.5, .7), 3, '21:00')
kit.reset(); u = SHOTS['s19a'](); u(1, 3); [bpy.data.objects.remove(o) for o in list(bpy.context.scene.objects) if o.parent == bpy.context.scene.camera]; foto('kolong', type('C', (), dict(at=lambda *a: None)), 0, 0, 3, '00:06')
