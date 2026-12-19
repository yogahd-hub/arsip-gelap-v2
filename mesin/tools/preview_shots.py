#!/usr/bin/env python3
"""Lembar pratinjau per SHOT (satu lembar): satu gambar di tengah tiap shot + label adegan·shot dan isi wajibnya.
Waktu mulai shot dihitung sama seperti mesin (Episode.tsx): kata pemicu - 2 frame, minimal 1 detik per shot.
Pakai: python3 tools/preview_shots.py [--ids s02,s05]   (dijalankan di folder proyek)
"""
import json, os, re, subprocess, sys, textwrap
from PIL import Image, ImageDraw, ImageFont

only = set(sys.argv[sys.argv.index("--ids") + 1].split(",")) if "--ids" in sys.argv else None
ep = json.load(open("public/episode.json")); tl = json.load(open("public/timeline.json"))
fps = tl["fps"]
clean = lambda s: re.sub(r"[^a-z0-9\u00C0-\u024F-]", "", s.lower())

frames, labels, start = [], [], 0
for s, t in zip(ep["scenes"], tl["scenes"]):
    shots = s.get("shots") or [{"background": s["background"], "visual": s["visual"]}]
    st = []
    for i, sh in enumerate(shots):
        if i == 0: st.append(0); continue
        key = clean(sh.get("at", ""))
        w = next((x for x in t["words"] if key and key in clean(x["w"])), None)
        want = max(0, round(w["s"] * fps) - 2) if w else 0
        st.append(min(t["frames"] - 1, max(st[-1] + fps, want)))
    for i, sh in enumerate(shots):
        end = st[i + 1] if i + 1 < len(shots) else t["frames"]
        if only is None or s["id"] in only:
            frames.append(start + st[i] + int((end - st[i]) * 0.7))
            labels.append((f"{s['id']}·{i + 1}  {(end - st[i]) / fps:.1f}s", sh.get("visual", s["visual"])))
    start += t["frames"]

out = os.path.abspath("out/preview_shot")
r = subprocess.run(["node", "tools/stills.mjs", out, ",".join(map(str, frames)), "0.3"], capture_output=True, text=True)
if r.returncode: print(r.stdout[-2000:], r.stderr[-2000:]); sys.exit("GAGAL")

def font(sz):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    return ImageFont.truetype(p, sz) if os.path.exists(p) else ImageFont.load_default()
imgs = [Image.open(os.path.join(out, f"s{i + 1:02d}.jpg")) for i in range(len(frames))]
w, h = imgs[0].size; cols = 6; rows = (len(imgs) + cols - 1) // cols; lab, pad = 92, 10
sheet = Image.new("RGB", (cols * (w + pad) + pad, rows * (h + lab + pad) + pad), (24, 24, 24))
d = ImageDraw.Draw(sheet); f1, f2 = font(17), font(12)
for k, (im, (a, b)) in enumerate(zip(imgs, labels)):
    x = pad + (k % cols) * (w + pad); y = pad + (k // cols) * (h + lab + pad)
    sheet.paste(im, (x, y)); d.text((x, y + h + 4), a, fill=(255, 225, 77), font=f1)
    for j, line in enumerate(textwrap.wrap(b, 44)[:4]): d.text((x, y + h + 26 + j * 15), line, fill=(230, 230, 230), font=f2)
sheet.save("out/pratinjau.jpg", quality=82)
print("Lembar pratinjau:", os.path.abspath("out/pratinjau.jpg"), f"({len(imgs)} shot)")
