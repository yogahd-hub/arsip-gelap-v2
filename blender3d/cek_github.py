"""Pratinjau + cek tembus semua shot di 20 mesin GitHub (bukan di chat).
python3 blender3d/cek_github.py <set> [shot,shot|all] [out.jpg]   (env W=240 lebar gambar, MOMEN=.12,.55,.93, KOL=3)
Mengirim HANYA folder blender3d ke cabang cek-3d, menunggu, lalu menulis satu lembar gambar dan daftar tembus."""
import json, os, re, subprocess, sys, tempfile, time
import cv2, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); G = os.path.dirname(D); st = sys.argv[1]; R = [s['id'] for s in json.load(open(f'{D}/{st}/rencana.json'))['shots']]; p = sys.argv[2] if len(sys.argv) > 2 else 'all'; S = R if p == 'all' else p.split(','); out = sys.argv[3] if len(sys.argv) > 3 else '/tmp/cek.jpg'; T = time.time()
assert set(S) <= set(R), set(S) - set(R); json.dump(dict(set=st, shots=S, w=int(os.environ.get('W', 240)), momen=os.environ.get('MOMEN', '.12,.55,.93')), open(D + '/cek.json', 'w'))
def git(*a, **k): return subprocess.run(['git', '-C', G, *a], capture_output=True, text=True, check=True, **k).stdout.strip()
repo = git('remote', 'get-url', 'origin').removesuffix('.git').split('github.com/')[-1]; e = dict(os.environ, GIT_INDEX_FILE=tempfile.mktemp())
git('add', '-f', *[f'blender3d/{f}' for f in os.listdir(D) if f.endswith(('.py', '.json'))], f'blender3d/{st}', '.github/workflows/cek3d.yml', env=e); git('rm', '-rq', '--cached', '--ignore-unmatch', f'blender3d/{st}/__pycache__', env=e); sha = git('commit-tree', git('write-tree', env=e), '-m', f'cek {st} {time.time():.0f}'); git('push', '-q', '-f', 'origin', f'{sha}:refs/heads/cek-3d')
def api(u): r = subprocess.run(['gh', 'api', u], capture_output=True); return r.stdout if r.returncode == 0 else b'{}'
run = None; A = {}; txt, img = {}, {}
while time.time() - T < 560:
    if not run: run = next((r['id'] for r in json.loads(api(f'repos/{repo}/actions/runs?head_sha={sha}')).get('workflow_runs', [])), None); time.sleep(2); continue
    r = json.loads(api(f'repos/{repo}/actions/runs/{run}')); L = [q.split('\t') for q in git('ls-remote', 'origin', f'refs/cek/{sha}/*').splitlines()]; B = [x for x in L if x[1] not in A]
    if B:
        git('fetch', '-q', '--no-tags', 'origin', *[x[1] for x in B])
        for h, n in B:
            A[n] = 1
            for f in git('ls-tree', '-r', '--name-only', h).splitlines(): k = os.path.basename(f)[:-4]; (txt if f.endswith('.txt') else img)[k] = subprocess.run(['git', '-C', G, 'show', f'{h}:{f}'], capture_output=True, check=True).stdout
    if len(txt) == len(S) or r.get('status') == 'completed': break
    time.sleep(3)
buruk = 0
for s in S:
    t = txt.get(s, (s + ' TIDAK ADA HASIL').encode()).decode(); ok = 'TOTAL 0' in t and 'GAGAL' not in t; buruk += not ok
    if not ok: print(t.strip())
I = [cv2.imdecode(np.frombuffer(img[s], np.uint8), 1) for s in S if s in img]
if I: k = min(len(I), int(os.environ.get('KOL', 3))); I += [np.zeros_like(I[0])] * (-len(I) % k); cv2.imwrite(out, np.vstack([np.hstack(I[i:i + k]) for i in range(0, len(I), k)]))
print(f'SELESAI {len(txt)}/{len(S)} shot, {buruk} bermasalah, {time.time() - T:.0f} dtk, lembar: {out}')
