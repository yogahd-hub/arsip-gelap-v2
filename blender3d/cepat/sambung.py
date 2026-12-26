"""Dijalankan mesin 0 setelah rendernya habis: menunggu bagian mesin lain, menyambung, menempel audio, mengunggah ke Releases."""
import json, os, re, subprocess, sys, time, glob, io, zipfile, urllib.request
import imageio_ffmpeg; FF = imageio_ffmpeg.get_ffmpeg_exe(); ID, RUN, REPO, V, n = os.environ['ID'], os.environ['GITHUB_RUN_ID'], os.environ['GITHUB_REPOSITORY'], sys.argv[1], int(sys.argv[2]); T = time.time(); dapat = set(); os.makedirs('hasil', exist_ok=True)
e = json.load(open(V + '/episode.json')); total = json.load(open(V + '/timeline.json'))['total_frames'] + (round(e.get('cover_seconds', .8) * 30) if e.get('cover') else 0); p = e.get('pilihan'); total += round((p.get('hitung', 5) + p.get('kartu', 4)) * 30) if p else round(e['tamat'].get('detik', 3) * 30) if e.get('tamat') else 0
while len(dapat) < n - 1:
    r = subprocess.run(['gh', 'api', f'repos/{REPO}/actions/runs/{RUN}/artifacts?per_page=100'], capture_output=True, text=True); A = [x for x in json.loads(r.stdout or '{}').get('artifacts', []) if x['name'].startswith('bagian-') and x['name'] not in dapat]
    for x in A:
        z = subprocess.run(['gh', 'api', f"repos/{REPO}/actions/artifacts/{x['id']}/zip"], capture_output=True)
        if z.returncode == 0: zipfile.ZipFile(io.BytesIO(z.stdout)).extractall('hasil'); dapat.add(x['name'])
    if len(dapat) < n - 1:
        if time.time() - T > 1200: sys.exit('Mesin lain tidak selesai: ' + str(sorted(dapat)))
        time.sleep(2)
print('bagian lengkap %.0f dtk' % (time.time() - T)); open('list.txt', 'w').writelines(f"file '{os.path.abspath(p)}'\n" for p in sorted(glob.glob('hasil/*.mp4')))
dt = total / 30; kb = 5000 if dt <= 150 else int(min(5000, 92e6 * 8 / dt / 1000 - 260))   # berkas akhir selalu di bawah 100 MB
subprocess.run([FF, '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', 'list.txt', '-i', V + '/audio.m4a', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-b:v', f'{kb}k', '-maxrate', f'{kb * 7 // 5}k', '-bufsize', f'{kb * 14 // 5}k', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-c:a', 'copy', '-movflags', '+faststart', ID + '.mp4'], check=True); mb = os.path.getsize(ID + '.mp4') / 1e6; print('ukuran %.1f MB, video %d kbps' % (mb, kb)); assert mb < 100
k = int(re.findall(r'frame=\s*(\d+)', subprocess.run([FF, '-i', ID + '.mp4', '-map', '0:v', '-c', 'copy', '-f', 'null', '-'], capture_output=True, text=True).stderr)[-1]); print('frame', k, 'dari', total); assert k == total
no = os.environ['GITHUB_RUN_NUMBER']; subprocess.run(['gh', 'release', 'create', f'uji-3d-{ID}-c{no}', ID + '.mp4', '-R', REPO, '--prerelease', '--target', os.environ['GITHUB_SHA'], '--title', f'UJI 3D CEPAT · {ID} (#{no})', '--notes', 'Uji coba Blender 3D jalur cepat. Bukan konten produksi.'], check=True); print('unggah selesai %.0f dtk' % (time.time() - T))
