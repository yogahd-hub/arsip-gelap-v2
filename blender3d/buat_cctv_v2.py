"""Bingkai CCTV untuk layar HP: python3 blender3d/buat_cctv_v2.py <set> <public> shot:0.8:nama ...  -> blender3d/<set>/cctv/nama.jpg (hijau, tanpa tulisan)"""
import os, sys
D = os.path.dirname(os.path.abspath(__file__)); st, V = sys.argv[1:3]; sys.path[:0] = [f'{D}/{st}', D, D + '/cepat']; import bpy, kit, scenes, cv2; from komposit import Komposit
K = Komposit(V, fx=D + '/cepat/fx'); os.makedirs(f'{D}/{st}/cctv', exist_ok=True)
for a in sys.argv[3:]:
    s, t, n = a.split(':'); kit.reset(); u = getattr(scenes, s)(); S = bpy.context.scene; r = S.render; c = S.cycles; r.engine = 'CYCLES'; r.resolution_x = 540; r.resolution_y = 960; c.samples = 12; c.use_denoising = True; S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = 1.0; r.image_settings.file_format = 'JPEG'; r.filepath = '/dev/shm/bc.jpg'; u(float(t), 3.0); bpy.ops.render.render(write_still=True); im = K.cctv(cv2.imread(r.filepath), 7, n, dict(jam='', tempat=''), False); cv2.imwrite(f'{D}/{st}/cctv/{n}.jpg', cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA), [1, 88])
