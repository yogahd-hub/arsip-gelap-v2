#!/usr/bin/env python3
"""Naskah tabel (Adegan | Narasi | Yang terlihat | Jeda | Efek) -> episodes/<id>/episode.json, dengan pengaturan suara patokan satu_menit1_v2.
python3 tools/naskah_ke_episode.py naskah.md <id> <part> ["PAK SURYA,RANI BISIK"]"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import gh_tts
f, eid, part, tokoh = sys.argv[1:5]; P = json.load(open('episodes/satu_menit1_v2/episode.json')); b = lambda q: re.sub(r'\W', '', q.lower()); L = open(f, encoding='utf-8').read().split('\n'); S = []
V = {'PAK SURYA': P['voices']['PAK SURYA'],
     'SARI': {'voice': 'Leda', 'nada': 0, 'speed': 1.2, 'style': 'perempuan muda Sunda dua puluh empat tahun yang kelelahan, suaranya lemah dan serak karena lama berteriak minta tolong, logat Sunda halus, lega tapi masih takut, tetap bersuara dan tidak berbisik'},
     'RANI BISIK': {'voice': 'Achernar', 'nada': 0, 'speed': 1.0, 'keras': -3, 'style': 'perempuan muda dua puluh tiga tahun berbisik panik dan sangat pendek supaya tidak ketahuan, setiap kata tetap terdengar jelas, dekat ke mikrofon'}}
for l in L:
    if not re.match(r'\| s\d\d \|', l): continue
    _, i, n, g, j, e, _ = [c.strip() for c in l.split('|')]; jd = {}; ak = 0
    for q in j.split('·'):
        k, v = q.strip().split('=')
        if k == 'akhir': ak = float(v)
        else: jd[k] = float(v); assert b(k) in [b(w) for w in re.sub(r'\[[^\]]*\]', '', n).split()[:-1]], (i, k)
    S.append(dict(id=i, narration=n, music=e.split('musik ')[1], sfx='none', jeda=jd, jeda_akhir=ak))
ep = {k: P[k] for k in ('mood', 'tts', 'voice', 'vo_mode', 'vo_wanita', 'vo_efek', 'watermark', 'vo_speed', 'vo_max_pause', 'vo_style')}
ep = dict(id=eid, title=f'Satu Menit — Part {part}', **ep, voices={k: V[k] for k in tokoh.split(',') if k}, vo_take=3, vo_take_babak={'1': 8}, characters={}, scenes=S)
os.makedirs(f'episodes/{eid}', exist_ok=True); json.dump(ep, open(f'episodes/{eid}/episode.json', 'w'), ensure_ascii=False, indent=1); B = gh_tts.bagi(ep); print(eid, len(S), 'adegan', len(B), 'rekaman', sum(len(t.split()) for _, _, t in B[0]), 'kata narator', {k: [q[3] for q in v] for k, v in gh_tts.dialog(ep).items()})
