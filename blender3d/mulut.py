"""Gerak mulut dari rekaman suara: python3 blender3d/mulut.py <set> video/<id>/public  -> blender3d/<set>/mulut.json
Tiap shot: [[buka, lebar], ..] per frame, HANYA untuk dialog berlabel nama tokoh narator ("narator_tokoh" di episode.json, bawaan RANI); narasi biasa = mulut diam; kalimat tokoh lain masuk mulut_tokoh.json = {tokoh: {shot: [..]}}."""
import json, os, re, sys, wave, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); st, V = sys.argv[1:3]; T = json.load(open(V + '/timeline.json'))['scenes']; R = json.load(open(f'{D}/{st}/rencana.json'))['shots']; BK = dict(a=1, e=.68, o=.72, i=.42, u=.38); LB = dict(a=.1, e=.6, i=1, o=0, u=0); A = {}
for s in T:
    w = wave.open(f"{V}/{s['audio']}"); sr = w.getframerate(); A[s['id']] = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768
P = np.percentile(np.concatenate([np.sqrt((a[:len(a) // 800 * 800].reshape(-1, 800) ** 2).mean(1)) for a in A.values()]), 92)
def gerak(siapa):
    """siapa(w) = kata itu diucapkan tokoh yang dicari."""
    E = {}
    for s in T:
        y = A[s['id']]; n = s['frames']; k = sr // 30; r = np.array([np.sqrt((y[max(0, i * k - k // 4):(i + 1) * k + k // 4] ** 2).mean()) for i in range(n)]) / P; o = np.zeros((n, 2)); G = [w for w in s['words'] if siapa(w)]
        if G: m = max(r[round(w['s'] * 30):round(w['e'] * 30) + 1].max() for w in G); r = r / m if m < .9 else r      # bisikan pelan: diukur terhadap kerasnya sendiri
        for w in G:
            v = re.findall('[aiueo]', w['w'].lower()) or ['a']
            for i in range(round(w['s'] * 30), min(n, round(w['e'] * 30) + 1)): q = v[min(len(v) - 1, int(max(0, i / 30 - w['s']) / max(.05, w['e'] - w['s']) * len(v)))]; b = min(1, max(0, r[i] - .10) * 1.15) ** .8; o[i] = b * BK[q], b * LB[q]
        E[s['id']] = np.round(np.apply_along_axis(lambda c: np.convolve(c, [.2, .6, .2], 'same'), 0, o), 2)
    M, f = {}, {}
    for r in R: a = f.get(r['scene'], 0); M[r['id']] = E[r['scene']][a:a + r['n']].tolist(); f[r['scene']] = a + r['n']
    return M
NR = json.load(open(V + '/episode.json')).get('narator_tokoh', 'RANI')   # narasi = suara di atas gambar: mulut TERTUTUP. Mulut narator hanya bergerak di dialog berlabel [NAMA] / [NAMA BISIK]
M = gerak(lambda w: (w.get('tokoh') or '').startswith(NR)); TK = sorted({w['tokoh'] for s in T for w in s['words'] if w.get('tokoh') and not w['tokoh'].startswith(NR)})
json.dump({k: gerak(lambda w: w.get('tokoh') == k) for k in TK}, open(f'{D}/{st}/mulut_tokoh.json', 'w')); json.dump(M, open(f'{D}/{st}/mulut.json', 'w')); print('mulut', len(M), 'shot')
