"""Durasi tiap shot dari suara: python3 blender3d/rencana.py <set> video/<id>/public"""
import json, os, re, sys
D = os.path.dirname(os.path.abspath(__file__)); st, V = sys.argv[1:3]; e = json.load(open(V + '/episode.json')); T = json.load(open(V + '/timeline.json')); b = lambda s: re.sub(r'\W', '', s.lower()); R = []
for s, t in zip(e['scenes'], T['scenes']):
    A = [0]
    for q in s['shots'][1:]:
        w = next((w for w in t['words'] if b(q['at']) in b(w['w']) and round(w['s'] * 30) - 2 >= A[-1] + 30), None); assert w, (s['id'], q['at']); A.append(round(w['s'] * 30) - 2)
    A.append(t['frames']); assert min(y - x for x, y in zip(A, A[1:])) >= 30, (s['id'], A); R += [dict(id=q['background_variant'], scene=s['id'], at=q.get('at'), n=y - x) for q, x, y in zip(s['shots'], A, A[1:])]
json.dump(dict(fps=T['fps'], shots=R), open(f'{D}/{st}/rencana.json', 'w')); assert sum(r['n'] for r in R) == T['total_frames']; print(T['total_frames'], [(r['id'], r['n']) for r in R])
