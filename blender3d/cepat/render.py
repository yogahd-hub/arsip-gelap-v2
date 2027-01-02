"""Render + susun jadi potongan video akhir di mesin yang sama.
python render.py --set panggil --video video/panggil3d/public --out hasil [--part i --parts n]  (antrean bersama lewat ref GitHub)
Tes lokal: --lokal s05a:0-32"""
import argparse, json, os, sys, time, glob
D = os.path.dirname(os.path.abspath(__file__)); ap = argparse.ArgumentParser(); A = ap.add_argument
A('--set', required=True); A('--video', required=True); A('--out', default='hasil'); A('--part', type=int, default=0); A('--parts', type=int, default=1); A('--w', type=int, default=576); A('--samples', type=int, default=2); A('--uk', type=int, default=24); A('--lokal'); A('--lengkapi', action='store_true', help='render hanya potongan yang berkasnya belum ada di --out'); A('--penuh', action='store_true', help='tanpa frame antara'); a = ap.parse_args(); T0 = time.time()
sys.path[:0] = [os.path.join(os.path.dirname(D), a.set), os.path.dirname(D), D]
import cv2, numpy as np, bpy, kit, scenes; from komposit import Komposit, Tulis
R = json.load(open(os.path.join(os.path.dirname(D), a.set, 'rencana.json'))); K = Komposit(a.video, fx=os.path.join(D, 'fx') if os.path.isdir(D + '/fx') else None); os.makedirs(a.out, exist_ok=True); TMP = '/dev/shm/f' + str(os.getpid()) + '.jpg'; SID = {s['id']: s for s in R['shots']}; off = {}; st = {}
for s in R['shots']: off[s['id']] = st.get(s['scene'], 0); st[s['scene']] = off[s['id']] + s['n']
kilat = {h['background_variant']: h.get('transition') == 'flash' and i > 0 for q in K.ep['scenes'] for i, h in enumerate(q['shots'])}; stat = dict(asli=0, antara=0, render=0.0, susun=0.0, siap=0.0)
class Shot:
    def __init__(s, sid):
        t = time.time(); kit.reset(); s.sh = SID[sid]; s.u = scenes.SHOTS[sid](); s.d = s.sh['n'] / R['fps']; S = bpy.context.scene; r = S.render; c = S.cycles; r.engine = 'CYCLES'; r.resolution_x = a.w; r.resolution_y = a.w * 16 // 9; r.resolution_percentage = 100; c.device = 'CPU'; c.samples = a.samples; c.use_adaptive_sampling = False; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_input_passes = 'RGB_ALBEDO'; c.denoising_prefilter = 'NONE'; c.denoising_quality = 'FAST'
        c.max_bounces = 3; c.diffuse_bounces = 1; c.glossy_bounces = 3; c.transparent_max_bounces = 64; c.min_transparent_bounces = 64; c.sample_clamp_indirect = 2; c.sample_clamp_direct = 8; c.caustics_reflective = c.caustics_refractive = False; c.use_light_tree = True; S.world.cycles.sampling_method = 'NONE'; S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = 1.0; r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 96; r.use_persistent_data = True; r.filepath = TMP; stat['siap'] += time.time() - t
    def __call__(s, f):
        t = time.time(); s.u(f / R['fps'], s.d); bpy.context.view_layer.update(); bpy.context.scene.cycles.seed = f % 7; bpy.ops.render.render(write_still=True); im = cv2.imread(TMP); stat['asli'] += 1; stat['render'] += time.time() - t; return im
dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST); XY = None
def antara(A, B, batas=30):
    """Frame tengah dari dua frame bertetangga; None kalau gerakannya terlalu cepat atau tidak cocok."""
    global XY
    h, w = A.shape[:2]; eq = lambda x: cv2.resize(cv2.LUT(cv2.cvtColor(x, cv2.COLOR_BGR2GRAY), LUTT), (w // 2, h // 2), interpolation=cv2.INTER_AREA); g1, g2 = eq(A), eq(B); F = dis.calc(g1, g2, None); G = dis.calc(g2, g1, None)
    if XY is None or XY[0].shape != (h, w): XY = [v.astype(np.float32) for v in np.meshgrid(np.arange(w), np.arange(h))]
    F = cv2.resize(cv2.GaussianBlur(F, (0, 0), 1.2), (w, h)) * 2; G = cv2.resize(cv2.GaussianBlur(G, (0, 0), 1.2), (w, h)) * 2; m = (F - G) / 2; P = cv2.remap(A, XY[0] - m[..., 0] / 2, XY[1] - m[..., 1] / 2, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); Q = cv2.remap(B, XY[0] + m[..., 0] / 2, XY[1] + m[..., 1] / 2, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    e = cv2.blur(cv2.resize(cv2.cvtColor(cv2.absdiff(P, Q), cv2.COLOR_BGR2GRAY), (w // 4, h // 4), interpolation=cv2.INTER_AREA), (3, 3)); antara.e = float(np.percentile(e, 99.3)); return None if antara.e > batas else cv2.addWeighted(P, .5, Q, .5, 0)
LUTT = np.clip(255 * (np.arange(256) / 255) ** .55, 0, 255).astype(np.uint8); kini = [None, None]
def potong(sid, x, y):
    """Shot sid, frame x..y-1 -> satu berkas bernama nomor frame global."""
    if kini[0] != sid: kini[:] = [sid, Shot(sid)]
    S = kini[1]; n = SID[sid]['n']; idx = SID[sid]['scene']; B = {}
    if a.penuh: B = {f: S(f) for f in range(x, y)}
    else:
        z = min(y, n - 1); kunci = sorted({*range(x, z + 1, 2 if K.sifat.get(sid, {}).get('mulut') else 4), z})   # mulut mengikuti suara: gambar asli tiap 2 frame
        for f in kunci: B[f] = S(f)
        def isi(p, q):
            if q - p < 2: return
            m = (p + q) // 2; g = antara(B[p], B[q], 30 if q - p == 2 else 13) if m - p == q - m else None; stat['antara'] += g is not None; B[m] = S(m) if g is None else g; isi(p, m); isi(m, q)
        for p, q in zip(kunci, kunci[1:]): isi(p, q)
    t = time.time(); W = Tulis(f"{a.out}/{K.awal[idx] + off[sid] + x:06d}.mp4")
    for f in range(x, y): W(K.frame(B[f], idx, off[sid] + f, max(0, 1 - f / 5) if kilat.get(sid) else 0, sid))
    W.tutup(); stat['susun'] += time.time() - t
def sampul():
    c = K.ep['cover']; sid = c['background_variant']; SID.setdefault(sid, dict(id=sid, n=150, scene=None))   # sampul boleh memakai shot yang tidak ada di video
    kini[:] = [sid, Shot(sid)]; bpy.context.scene.cycles.samples = 4 if a.lokal else 16; im = kini[1](min(SID[sid]['n'] - 1, round(c.get('photo_at', 3) * 30))); W = Tulis(f'{a.out}/000000.mp4'); [W(K.sampul(im, f)) for f in range(K.cover)]; W.tutup(); bpy.context.scene.cycles.samples = a.samples
def pilihan(x, y):
    """Adegan pilihan + hitung mundur + kartu ajakan: tiap shot dirender SATU gambar diam, sisanya disusun tanpa render."""
    if not hasattr(pilihan, 'g'):
        S = [(K.pil[k]['shot'], 0, K.pil[k].get('saat', .8)) for k in 'ab'] if K.belah else [(q['id'], off[q['id']], K.pil.get('saat', .5)) for q in R['shots'] if q['scene'] == K.idpil]; pilihan.g = []
        for sid, m, saat in S: kini[:] = [sid, Shot(sid)]; bpy.context.scene.cycles.samples = 4 if a.lokal else 16; pilihan.g.append((kini[1](round((SID[sid]['n'] - 1) * saat)), m))
        kini[:] = [None, None]
    t = time.time(); W = Tulis(f"{a.out}/{K.awal[K.idpil] + x:06d}.mp4"); [W(K.layar_pilihan(pilihan.g, f)) for f in range(x, y)]; W.tutup(); stat['susun'] += time.time() - t
class Putus(Exception): pass
def api(met, path, body=None):
    import urllib.request, urllib.error
    q = urllib.request.Request(f"https://api.github.com/repos/{os.environ['GITHUB_REPOSITORY']}/{path}", method=met, data=json.dumps(body).encode() if body else None, headers={'Authorization': 'Bearer ' + os.environ['GH_TOKEN'], 'Accept': 'application/vnd.github+json'})
    for k in range(8):
        try: return json.load(urllib.request.urlopen(q, timeout=30))
        except urllib.error.HTTPError as e:
            if e.code == 422: return None
            print('API', met, path[:60], e.code, e.read()[:200], flush=True)
            time.sleep(2 + 4 * k)
        except OSError as e: print('API putus', met, path[:60], repr(e)[:120], flush=True); time.sleep(2 + 3 * k)
    raise Putus('API GitHub tidak menjawab')
# potongan besar dikerjakan dulu, potongan kecil di akhir supaya semua mesin selesai hampir bersamaan
BS, KC = [('sampul', 0, 0)] if K.cover else [], []
for s in [s for s in R['shots'] if s['scene'] != K.idpil]:
    b = int(s['n'] * .72) // a.uk * a.uk; BS += [(s['id'], f, f + a.uk) for f in range(0, b, a.uk)]; KC += [(s['id'], f, min(s['n'], f + 8)) for f in range(b, s['n'], 8)]
if K.pil: q = K.nakhir + K.ekor; BS += [('pilihan', f, min(q, f + 240)) for f in range(0, q, 240)]
if K.ep.get('tamat') and not K.pil: BS += [('tamat', 0, K.ekor)]
P = BS + KC
def tamat(x, y): W = Tulis(f'{a.out}/{K.total - K.ekor + x:06d}.mp4'); [W(K.tamat(f)) for f in range(x, y)]; W.tutup()
def berkas(p): return f"{a.out}/{0 if p[0] == 'sampul' else K.total - K.ekor + p[1] if p[0] == 'tamat' else K.awal[K.idpil] + p[1] if p[0] == 'pilihan' else K.awal[SID[p[0]]['scene']] + off[p[0]] + p[1]:06d}.mp4"
def kerja(p): tamat(*p[1:]) if p[0] == 'tamat' else sampul() if p[0] == 'sampul' else pilihan(*p[1:]) if p[0] == 'pilihan' else potong(*p)
if a.lengkapi:      # mesin 0: potongan yang hilang karena ada mesin yang putus di tengah jalan
    L = [p for p in P if not os.path.exists(berkas(p))]; print('dilengkapi', len(L), 'dari', len(P), L, flush=True); [kerja(p) for p in L]
elif a.lokal:
    if a.lokal == 'sampul': sampul()
    elif a.lokal == 'tamat': tamat(0, K.ekor)
    else: i, r = a.lokal.split(':'); x, y = map(int, r.split('-')); pilihan(x, y) if i == 'pilihan' else potong(i, x, y)
else:
    try:
        # penanda antrean menunjuk ujung cabang: GitHub menolak ref ke commit lama yang berkas workflow-nya sudah berbeda dari cabang
        ujung = api('GET', 'git/ref/heads/' + os.environ['GITHUB_REF_NAME'])['object']['sha']; ns = f"klaim/{os.environ['GITHUB_RUN_ID']}"; n = 0; import random; acak = random.Random(a.part)
        while True:
            ada = {int(x['ref'].rsplit('/', 1)[1]) for g in range(1, len(P) // 100 + 2) for x in (api('GET', f'git/matching-refs/{ns}/?per_page=100&page={g}') or [])} if n else set(); sisa = [k for k in range(len(P)) if k not in ada]
            if not sisa: break
            if n == 0 and a.part < len(BS): sisa = [a.part * len(BS) // a.parts] + sisa
            else:
                g = [k for k in sisa if k < len(BS)] or sisa; sm = [k for k in g if P[k][0] == kini[0]]; acak.shuffle(g); acak.shuffle(sm); sisa = sm[:2] + g
            for k in sisa[:4]:
                if api('POST', 'git/refs', {'ref': f'refs/{ns}/{k}', 'sha': ujung}): kerja(P[k]); break
            n += 1
    except Putus as e: print('BERHENTI MENGAMBIL POTONGAN:', e, '- yang sudah jadi tetap diunggah, sisanya dilengkapi mesin 0', flush=True)
print('SELESAI total %.0f dtk |' % (time.time() - T0), ' '.join(f'{k} {v:.1f}' for k, v in stat.items()), flush=True)
