"""Render frame. Contoh: python render.py --out DIR --stills | --part 3 --parts 19"""
import argparse, json, os, sys, time, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenes, kit, bpy
ap = argparse.ArgumentParser(); A = ap.add_argument
A('--rencana', default=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rencana.json')); A('--out', required=True); A('--w', type=int, default=720); A('--samples', type=int, default=20)
A('--frames'); A('--only', default=''); A('--stills', nargs='?', const='all'); A('--at', type=float, default=.6); A('--part', type=int, default=0); A('--parts', type=int, default=1)
a = ap.parse_args(); R = json.load(open(a.rencana)); fps = R['fps']
def setup():
    S = bpy.context.scene; r = S.render; r.engine = 'CYCLES'; r.resolution_x = a.w; r.resolution_y = a.w * 16 // 9; r.resolution_percentage = 100
    c = S.cycles; c.device = 'CPU'; c.samples = a.samples; c.use_adaptive_sampling = True; c.adaptive_threshold = .08; c.adaptive_min_samples = 6; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'
    c.max_bounces = 3; c.transparent_max_bounces = 64; c.diffuse_bounces = 1; c.glossy_bounces = 3; c.sample_clamp_indirect = 3; c.sample_clamp_direct = 12; c.caustics_reflective = False; c.caustics_refractive = False; c.use_light_tree = True
    S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = 1.0
    r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 94; r.use_persistent_data = True; S.world.cycles.sampling_method = 'NONE'
def go(sh, frames, name=None):
    t0 = time.time(); kit.reset(); u = scenes.SHOTS[sh['id']](); setup(); S = bpy.context.scene; d = sh['n'] / fps; b = time.time() - t0; os.makedirs(os.path.join(a.out, sh['id']), exist_ok=True)
    for f in frames:
        u(f / fps, d); bpy.context.view_layer.update(); S.cycles.seed = f % 7
        S.render.filepath = name or os.path.join(a.out, sh['id'], f'{f:04d}.jpg'); bpy.ops.render.render(write_still=True)
    print(f"SHOT {sh['id']}: siap {b:.1f} dtk, {len(frames)} frame, {(time.time() - t0 - b) / len(frames):.1f} dtk/frame", flush=True)
if a.stills:
    for sh in R['shots']:
        if a.stills == 'all' or sh['id'] in a.stills.split(','): go(sh, [int(sh['n'] * a.at)], os.path.join(a.out, sh['id'] + '.jpg'))
elif a.frames:   # contoh: s02a:10-13
    n, q = a.frames.split(':'); x, y = map(int, q.split('-')); go(next(s for s in R['shots'] if s['id'] == n), range(x, y + 1))
else:   # bagi frame selang-seling supaya beban tiap mesin rata
    i = 0
    for sh in R['shots']:
        if a.only and sh['id'] not in a.only.split(','): continue
        fr = [f for f in range(sh['n']) if (i + f) % a.parts == a.part]; i += sh['n']
        if fr: go(sh, fr)
