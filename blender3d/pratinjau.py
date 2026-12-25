"""Lembar pratinjau: python3 pratinjau.py <set> <out.jpg> [shot,shot] [0.1,0.5,0.9]"""
import sys, os, json, time, traceback, cv2, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); st, out = sys.argv[1:3]; sys.path[:0] = [os.path.join(D, st), D]; import bpy, kit, scenes
R = json.load(open(f'{D}/{st}/rencana.json')); pl = sys.argv[3].split(',') if len(sys.argv) > 3 and sys.argv[3] != 'all' else None; ks = [float(x) for x in (sys.argv[4] if len(sys.argv) > 4 else '.15,.55,.92').split(',')]; W = int(os.environ.get('W', 216)); T = []
for s in R['shots']:
    if pl and s['id'] not in pl: continue
    try:
        kit.reset(); u = scenes.SHOTS[s['id']](); S = bpy.context.scene; r = S.render; c = S.cycles; r.engine = 'CYCLES'; r.resolution_x = W; r.resolution_y = W * 16 // 9; c.samples = 4; c.use_denoising = True; c.denoising_input_passes = 'RGB_ALBEDO'; c.denoising_prefilter = 'NONE'; c.denoising_quality = 'FAST'; c.min_transparent_bounces = 64; c.max_bounces = 3; c.diffuse_bounces = 1; c.transparent_max_bounces = 64; c.sample_clamp_indirect = 2; c.sample_clamp_direct = 8; S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = 1.6; r.image_settings.file_format = 'JPEG'; r.use_persistent_data = True; r.filepath = '/dev/shm/pv.jpg'; I = []
        for k in ks: u((s['n'] - 1) * k / 30, s['n'] / 30); bpy.ops.render.render(write_still=True); I.append(cv2.imread(r.filepath))
        q = np.hstack(I); cv2.putText(q, s['id'], (4, 16), 0, .5, (80, 255, 255), 1, 16); T.append(q)
    except Exception: print('GAGAL', s['id']); traceback.print_exc(limit=-2)
n = max(1, min(len(T), int(os.environ.get('KOL', 3)))); T += [np.zeros_like(T[0])] * (-len(T) % n); cv2.imwrite(out, np.vstack([np.hstack(T[i:i + n]) for i in range(0, len(T), n)]))
