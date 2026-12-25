"""Dijalankan di mesin GitHub: pratinjau + cek tembus untuk sebagian shot. cek_bagian.py <mesin> <jumlah mesin>"""
import json, os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__)); i, n = map(int, sys.argv[1:3]); c = json.load(open(D + '/cek.json')); os.makedirs('hasil', exist_ok=True)
for s in c['shots'][i::n]:
    e = dict(os.environ, W=str(c['w']), KOL='1'); a = subprocess.Popen([sys.executable, D + '/pratinjau.py', c['set'], f'hasil/{s}.jpg', s, c['momen']], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env=e); b = subprocess.run([sys.executable, D + '/cek_tembus.py', c['set'], s], capture_output=True, text=True); o = a.communicate()[0]; g = o[o.index('GAGAL'):] if 'GAGAL' in o else o[-1500:] if a.returncode else ''; t = b.stdout if b.returncode == 0 else 'ERROR cek tembus\n' + b.stderr[-1500:]; open(f'hasil/{s}.txt', 'w').write(t + ('\n' + g if g else '')); print(s, t, g, flush=True)
