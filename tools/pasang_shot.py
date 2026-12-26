#!/usr/bin/env python3
"""Isi "shots" di episode.json: python3 tools/pasang_shot.py <id> shot.json   (juga menyalin ke video/<id>/public)
shot.json: {"shots": {"s01": [["a"], ["b", "kata pemicu"]], ..}, "cctv": {"s01a": ["00.03", "KAMAR JAGA", 3]}, "mulut": ["s02a"], "ep": {kunci lain}}"""
import json, sys
i, f = sys.argv[1:3]; X = json.load(open(f)); p = f'episodes/{i}/episode.json'; e = json.load(open(p))
for s in e['scenes']:
    s['shots'] = []
    for q in X['shots'][s['id']]:
        n = s['id'] + q[0]; h = dict(background='b3d', background_variant=n); len(q) > 1 and h.update(at=q[1])
        if n in X['cctv']: a = X['cctv'][n]; h['cctv'] = dict(jam=a[0], tempat=a[1], cam=a[2])
        if n in X['mulut']: h['mulut'] = True
        s['shots'].append(h)
e.update(X.get('ep', {})); [json.dump(e, open(q, 'w'), ensure_ascii=False, indent=1) for q in (p, f'video/{i}/public/episode.json')]
