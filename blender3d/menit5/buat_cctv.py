"""Rekaman kucing melompat (18 gambar) untuk layar HP di s16."""
import os, sys; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.dirname(D)]
import bpy, kit, cv2, numpy as np; from scenes import *
kit.reset(); suasana(.004, (.002, .010, .004), (0, .002, .001)); R = RuangG(0); hijau((-1.4, 5.6, 2.7), (.3, 8.2, .3), 120, .5); hijau((1.6, 6.5, 2.7), (.3, 8.6, .2), 45, .5); k = Kucing((.44, 8.42, .455)); k.pose('duduk'); c = Cam(74); c.at((-1.35, 5.3, 2.30), (.46, 8.02, .46)); S = bpy.context.scene; r = S.render; y = S.cycles; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y = 540, 405; y.samples = 8; y.use_denoising = True; y.max_bounces = 3; y.min_transparent_bounces = 64; S.view_settings.exposure = 1.0; r.image_settings.file_format = 'JPEG'
for i in range(NK):
    k.lompat(i / 10, .15); f = f'{D}/cctv/kucing_{i:02d}.jpg'; r.filepath = f; bpy.ops.render.render(write_still=True); im = cv2.imread(f).astype(np.float32); im[::4] *= .72; im = im.clip(0, 255).astype(np.uint8); cv2.putText(im, 'CAM 02', (16, 34), 0, .85, (190, 255, 200), 2, 16); cv2.putText(im, '01:13:20', (396, 389), 0, .95, (190, 255, 200), 2, 16); cv2.imwrite(f, im, [1, 90])
