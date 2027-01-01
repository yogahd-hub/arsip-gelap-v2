#!/usr/bin/env python3
"""Naskah tabel (Adegan | Narasi | Yang terlihat | Jeda | Efek) -> episodes/<id>/episode.json, dengan pengaturan suara patokan satu_menit1_v2.
python3 tools/naskah_ke_episode.py naskah.md <id> <part> ["PAK SURYA,RANI BISIK"] ["Judul Seri"] ["dua puluh satu"]"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import gh_tts
f, eid, part, tokoh = sys.argv[1:5]; seri = sys.argv[5] if len(sys.argv) > 5 else 'Satu Menit'; umur = sys.argv[6] if len(sys.argv) > 6 else None; P = json.load(open('episodes/satu_menit1_v2/episode.json')); b = lambda q: re.sub(r'\W', '', q.lower()); L = open(f, encoding='utf-8').read().split('\n'); S = []
V = {'PAK SURYA': P['voices']['PAK SURYA'],
     'SARI': {'voice': 'Leda', 'nada': 0, 'speed': 1.2, 'style': 'perempuan muda Sunda dua puluh empat tahun yang kelelahan, suaranya lemah dan serak karena lama berteriak minta tolong, logat Sunda halus, lega tapi masih takut, tetap bersuara dan tidak berbisik'},
     'RANI BISIK': {'voice': 'Achernar', 'nada': 0, 'speed': 1.0, 'keras': -3, 'style': 'perempuan muda dua puluh tiga tahun berbisik panik dan sangat pendek supaya tidak ketahuan, setiap kata tetap terdengar jelas, dekat ke mikrofon'},
     'LARAS': {'voice': 'Achernar', 'nada': 0, 'speed': 1.0, 'style': 'perempuan muda dua puluh satu tahun berbicara langsung kepada orang di depannya, bersuara penuh dan wajar, pelan dan agak bingung, sama sekali tidak berbisik'},
     'BAPAK': {'voice': 'Algenib', 'nada': 0, 'speed': 1.0, 'style': 'bapak desa Jawa empat puluh delapan tahun yang sangat capek dan berduka, suara berat dan rendah, bicara pelan, pendek-pendek, datar, menahan sesuatu'},
     'DIMAS': {'voice': 'Leda', 'nada': 2.0, 'speed': 1.0, 'style': 'anak laki-laki kecil umur sembilan tahun, suara kecil, tinggi, dan polos seperti anak SD, bicara pelan dan manja kepada kakaknya sebelum tidur'},
     'DIMAS BISIK': {'voice': 'Leda', 'nada': 1.2, 'speed': 1.0, 'keras': -3, 'style': 'anak laki-laki kecil umur sembilan tahun, suara kecil, tinggi, dan polos, berbisik pelan sekali dekat telinga kakaknya, setiap kata tetap terdengar jelas'},
     # Jangan Lihat Punggungnya
     'NISA': {'voice': 'Achernar', 'nada': 0, 'speed': 1.0, 'style': 'perempuan muda dua puluh dua tahun berbicara langsung kepada orang di depannya, bersuara penuh dan wajar, hati-hati dan sedikit gugup, sama sekali tidak berbisik'},
     'BU RATMI': {'voice': 'Gacrux', 'nada': 0, 'speed': 1.0, 'style': 'ibu kos Jawa lima puluh lima tahun yang lembut dan keibuan, bicara pelan, tenang, dan ramah, seperti menyembunyikan sesuatu'},
     'SEKAR': {'voice': 'Aoede', 'nada': 0, 'speed': 1.0, 'style': 'perempuan muda dua puluh tiga tahun yang ceria, hangat, dan ramah kepada teman kosnya, santai dan manis, bersuara penuh'},
     'SEKAR BISIK': {'voice': 'Aoede', 'nada': 0, 'speed': 1.0, 'keras': -3, 'style': 'perempuan muda dua puluh tiga tahun berbisik pelan dan manis dari balik pintu, setiap kata tetap terdengar jelas'},
     'DEWI': {'voice': 'Kore', 'nada': 0, 'speed': 1.0, 'style': 'perempuan dua puluh enam tahun yang lelah dan pasrah, bicara pelan dan rendah kepada temannya, tetap bersuara dan tidak berbisik'},
     'DEWI BISIK': {'voice': 'Kore', 'nada': 0, 'speed': 1.0, 'keras': -3, 'style': 'perempuan dua puluh enam tahun berbisik sedih dan pelan di dekat temannya, setiap kata tetap terdengar jelas'},
     'RARA': {'voice': 'Leda', 'nada': 0.8, 'speed': 1.0, 'style': 'gadis tujuh belas tahun yang ceria dan manja kepada kakaknya, suara ringan dan polos, santai'},
     # Jangan Dihitung
     'TARI': {'voice': 'Achernar', 'nada': 0, 'speed': 1.0, 'style': 'perempuan muda dua puluh empat tahun, guru sekolah dasar, berbicara langsung kepada orang di depannya, bersuara penuh dan wajar, sedikit tegang, sama sekali tidak berbisik'},
     'TARI BISIK': {'voice': 'Achernar', 'nada': 0, 'speed': 1.0, 'keras': -3, 'style': 'perempuan muda dua puluh empat tahun berbisik tegang kepada muridnya di dalam gelap, setiap kata tetap terdengar jelas'},
     'PAK KARSO': {'voice': 'Algenib', 'nada': -0.5, 'speed': 1.0, 'style': 'penjaga sekolah Jawa enam puluh dua tahun, suara tua, berat, dan rendah, bicara pelan dan lelah, menyimpan rasa bersalah'},
     'LALA': {'voice': 'Zephyr', 'nada': 2.0, 'speed': 1.0, 'style': 'anak perempuan umur sepuluh tahun, suara kecil, ceria, manis, dan sopan kepada gurunya, polos seperti anak SD'},
     'GILANG': {'voice': 'Leda', 'nada': 2.2, 'speed': 1.0, 'style': 'anak laki-laki kecil umur delapan tahun, suara kecil, tinggi, polos, dan manja kepada gurunya'},
     'DANU': {'voice': 'Leda', 'nada': 1.2, 'speed': 1.0, 'style': 'anak laki-laki umur sepuluh tahun yang pendiam, suara kecil, pelan, dan serius kepada gurunya, tetap bersuara dan tidak berbisik'},
     # Jangan Berhenti Nari
     'AYU': {'voice': 'Achernar', 'nada': 0, 'speed': 1.0, 'style': 'perempuan muda dua puluh satu tahun, penari, berbicara langsung kepada orang di depannya, bersuara penuh dan wajar, tegang dan sedikit terengah, sama sekali tidak berbisik'},
     'DINDA': {'voice': 'Aoede', 'nada': 0.5, 'speed': 1.0, 'style': 'perempuan muda dua puluh satu tahun yang lembut dan ketakutan, suaranya gemetar menahan tangis, berbicara kepada sahabatnya, tetap bersuara dan tidak berbisik'},
     'BAGAS': {'voice': 'Puck', 'nada': 0, 'speed': 1.0, 'style': 'laki-laki muda Indonesia dua puluh dua tahun, akrab dan santai kepada temannya, terdengar capek dan mulai takut, bersuara penuh'},
     'MBAH LASTRI': {'voice': 'Gacrux', 'nada': -1.0, 'speed': 1.0, 'style': 'nenek Jawa enam puluh tujuh tahun, suara tua dan agak serak, bicara pelan dan tegas, capek, menyimpan rasa bersalah'},
     # Syal Ibu Mertua
     'NADIA': {'voice': 'Achernar', 'nada': 0, 'speed': 1.0, 'style': 'perempuan muda dua puluh tahun, berbicara langsung kepada orang di depannya, bersuara penuh, cerah, dan wajar, tegang, sama sekali tidak berbisik'},
     'RENA': {'voice': 'Kore', 'nada': 0, 'speed': 1.0, 'style': 'perempuan muda dua puluh tujuh tahun, lembut dan sayang kepada adiknya, suaranya pelan dan lemah tetapi tetap bersuara'},
     'BU MARNI': {'voice': 'Gacrux', 'nada': 0, 'speed': 1.0, 'style': 'perempuan lima puluh delapan tahun, datar, dingin, dan tegas, bicara pendek-pendek, capek, bersuara penuh'},
     # Angkat Kakimu
     'VINA': {'voice': 'Achernar', 'nada': 0, 'speed': 1.0, 'style': 'perempuan muda dua puluh dua tahun, berbicara langsung kepada orang di depannya, bersuara penuh, cerah, dan wajar, tegang, sama sekali tidak berbisik'},
     'NENEK': {'voice': 'Gacrux', 'nada': -0.8, 'speed': 1.0, 'style': 'nenek tujuh puluh dua tahun, suara tua, hangat, dan agak serak, sayang kepada cucunya, bersuara penuh'},
     'SUSTER RATNA': {'voice': 'Aoede', 'nada': -0.8, 'speed': 1.0, 'style': 'perawat perempuan empat puluh lima tahun, tenang, tegas, dan lelah, bicara pendek-pendek, bersuara penuh'},
     'PAK TONO': {'voice': 'Algenib', 'nada': 0, 'speed': 1.0, 'style': 'bapak-bapak lima puluh lima tahun, santai, agak ngantuk, ramah, bersuara penuh'},
     'DENI': {'voice': 'Puck', 'nada': -0.5, 'speed': 1.0, 'style': 'laki-laki muda dua puluh enam tahun, percaya diri dan nekat, berbicara cepat kepada orang yang baru dikenalnya, bersuara penuh'},
     'SUSTER NGESOT BISIK': {'voice': 'Kore', 'nada': 0, 'speed': 1.0, 'keras': -3, 'style': 'perawat perempuan muda berbisik pelan, lembut, dan sopan tepat di dekat telinga, setiap kata tetap terdengar jelas'}}
for l in L:
    if not re.match(r'\| s\d\d \|', l): continue
    _, i, n, g, j, e, _ = [c.strip() for c in l.split('|')]; jd = {}; ak = 0
    for q in j.split('·'):
        k, v = q.strip().split('=')
        if k == 'akhir': ak = float(v)
        else: jd[k] = float(v); assert b(k) in [b(w) for w in re.sub(r'\[[^\]]*\]', '', n).split()[:-1]], (i, k)
    S.append(dict(id=i, narration=n, music=e.split('musik ')[1], sfx='none', jeda=jd, jeda_akhir=ak))
ep = {k: P[k] for k in ('mood', 'tts', 'voice', 'vo_mode', 'vo_wanita', 'vo_efek', 'watermark', 'vo_speed', 'vo_max_pause', 'vo_style')}
ep = dict(id=eid, title=f'{seri} — Part {part}', **ep, voices={k: V[k] for k in tokoh.split(',') if k}, vo_take=3, vo_take_babak={'1': 10}, characters={}, scenes=S)
if umur: ep['vo_style'] = ep['vo_style'].replace('dua puluh tiga', umur)
os.makedirs(f'episodes/{eid}', exist_ok=True); json.dump(ep, open(f'episodes/{eid}/episode.json', 'w'), ensure_ascii=False, indent=1); B = gh_tts.bagi(ep); print(eid, len(S), 'adegan', len(B), 'rekaman', sum(len(t.split()) for _, _, t in B[0]), 'kata narator', {k: [q[3] for q in v] for k, v in gh_tts.dialog(ep).items()})
