#!/usr/bin/env python3
"""timeline + episode -> web/ (index.html + three.js + font) untuk render Roblox 3D.
Pakai: python3 assemble.py <proyek> <kit-template.html> <scene.js> <node_modules> <out-web>"""
import json, os, re, shutil, sys
proj, tpl, scene_js, nm, web = sys.argv[1:6]
ep = json.load(open(f"{proj}/public/episode.json")); tl = json.load(open(f"{proj}/public/timeline.json"))
COVER, HOLD, FPS = ep["cover"]["seconds"], 1.0, 30
words, shots = [], [{"id": "cover", "t0": 0.0}]
for sc, ts in zip(ep["scenes"], tl["scenes"]):
    base = COVER + ts["start"]
    ws = [dict(w, s=round(w["s"] + base, 3), e=round(w["e"] + base, 3)) for w in ts["words"]]
    words += ws
    for k, sh in enumerate(sc["shots"]):
        if k == 0: t0 = base
        else:
            m = [w for w in ws if re.sub(r"[^\w]", "", w["w"]).lower() == sh["at"].lower()]
            t0 = m[0]["s"] - 2 / FPS
        shots.append({"id": sh["visual"].split()[0], "t0": round(t0, 3)})
total = COVER + tl["total_frames"] / FPS + HOLD
for a, b in zip(shots, shots[1:] + [{"t0": total}]): a["t1"] = b["t0"]
spec = {"shots": shots, "words": words, "cover": ep["cover"], "total": round(total, 3), "frames": round(total * FPS)}
lines = open(tpl, encoding="utf-8").read().split("\n")
cut = next(i for i, l in enumerate(lines) if "#  SCENE" in l) - 1
html = "\n".join(lines[:cut]) + "\n" + open(scene_js, encoding="utf-8").read() + "\n</script>\n</div>\n</body></html>\n"
html = html.replace("__SPEC__", json.dumps(spec, ensure_ascii=False)).replace("__DURATION__", f"{total:.3f}")
os.makedirs(f"{web}/vendor/three/addons/environments", exist_ok=True); os.makedirs(f"{web}/fonts", exist_ok=True)
open(f"{web}/index.html", "w", encoding="utf-8").write(html)
shutil.copy(f"{nm}/three/build/three.module.js", f"{web}/vendor/three/three.module.js")
shutil.copy(f"{nm}/three/examples/jsm/environments/RoomEnvironment.js", f"{web}/vendor/three/addons/environments/RoomEnvironment.js")
shutil.copy(f"{nm}/@fontsource/montserrat/files/montserrat-latin-800-normal.woff2", f"{web}/fonts/")
json.dump(spec, open(f"{web}/spec.json", "w"), ensure_ascii=False, indent=1)
for s in shots: print(f"{s['id']:>5} {s['t0']:6.2f}-{s['t1']:6.2f} ({s['t1']-s['t0']:.2f}s)")
print(f"total {total:.2f}s = {spec['frames']} frame")
