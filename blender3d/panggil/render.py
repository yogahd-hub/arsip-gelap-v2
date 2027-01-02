"""Render frame. Contoh: python render.py --out DIR --stills | --part 3 --parts 19"""
import argparse, json, os, sys, time, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenes, kit, bpy
ap = argparse.ArgumentParser(); A = ap.add_argument
A('--rencana', default=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rencana.json')); A('--out', required=True); A('--w', type=int, default=720); A('--samples', type=int, default=20)
A('--antre', action='store_true'); A('--frames'); A('--only', default=''); A('--stills', nargs='?', const='all'); A('--at', type=float, default=.6); A('--part', type=int, default=0); A('--parts', type=int, default=1)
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
def api(met, path, body=None):
    import urllib.request, urllib.error
    q = urllib.request.Request(f"https://api.github.com/repos/{os.environ['GITHUB_REPOSITORY']}/{path}", method=met, data=json.dumps(body).encode() if body else None, headers={'Authorization': 'Bearer ' + os.environ['GH_TOKEN'], 'Accept': 'application/vnd.github+json'})
    for k in range(8):
        try: return json.load(urllib.request.urlopen(q, timeout=30))
        except urllib.error.HTTPError as e:
            if e.code == 422: return None
            time.sleep(4 + 5 * k)
        except OSError: time.sleep(4)
    raise SystemExit('API GitHub tidak menjawab')
def antre(uk=8):
    """Antrean bersama: tiap mesin mengklaim potongan lewat pembuatan ref (atomik), jadi mesin cepat mengerjakan lebih banyak."""
    P = [(sh, list(range(f, min(sh['n'], f + uk)))) for sh in R['shots'] if not a.only or sh['id'] in a.only.split(',') for f in range(0, sh['n'], uk)]
    ns = f"klaim/{os.environ['GITHUB_RUN_ID']}"; pos = a.part * len(P) // a.parts; n = 0
    while True:
        ada = {int(x['ref'].rsplit('/', 1)[1]) for page in (1, 2, 3, 4, 5) for x in (api('GET', f'git/matching-refs/{ns}/?per_page=100&page={page}') or [])} if n or a.parts == 1 else set()
        sisa = [(pos + k) % len(P) for k in range(len(P)) if (pos + k) % len(P) not in ada]
        if not sisa: break
        for k in sisa[:4]:
            if api('POST', 'git/refs', {'ref': f'refs/{ns}/{k}', 'sha': os.environ['GITHUB_SHA']}): go(*P[k]); pos = k + 1; break
        n += 1
    print('ANTREAN HABIS', flush=True)
if a.antre: antre()
elif a.stills:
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
