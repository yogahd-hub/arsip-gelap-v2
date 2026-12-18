#!/usr/bin/env python3
"""Dijalankan oleh GitHub Actions: buat suara Gemini TTS untuk setiap episode di episodes/<id>/episode.json.

Hanya adegan yang narasi/gaya/suaranya berubah yang di-generate ulang (hemat kuota).
Hasil: episodes/<id>/audio/<scene>_gemini.wav (asli dari Gemini) + <scene>.hash + status.json.
Key diambil dari secret GEMINI_API_KEY (tidak pernah ditulis ke repo).
"""
import base64, glob, hashlib, json, os, sys, time, urllib.error, urllib.request

MODEL = os.environ.get("GEMINI_TTS_MODEL", "gemini-3.8-flash-tts")
KEY = os.environ.get("GEMINI_API_KEY", "")


def gemini(text, style, voice):
    part = {"text": text}
    if style: part["speech_metadata"] = {"style": style}
    body = {"contents": [{"role": "user", "parts": [part]}],
            "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"voice": voice}}}}
    req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
                                 data=json.dumps(body).encode(), headers={"x-goog-api-key": KEY, "Content-Type": "application/json"})
    for attempt in range(6):
        try:
            r = json.load(urllib.request.urlopen(req, timeout=180))
            return base64.b64decode(r["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]), None
        except urllib.error.HTTPError as e:
            msg = e.read().decode()[:300]
            if e.code in (500, 503) and attempt < 5: time.sleep(6 * (attempt + 1)); continue
            if e.code == 429 and attempt < 5 and "PerDay" not in msg and "per day" not in msg.lower():
                print("batas per menit, tunggu…"); time.sleep(35); continue  # batas per menit: tunggu lalu coba lagi
            if e.code == 429: return None, "kuota Gemini habis (429)" + (" harian" if "day" in msg.lower() else "")
            return None, f"HTTP {e.code}: {msg}"
        except Exception as e:
            if attempt == 5: return None, str(e)
            time.sleep(4)


def main():
    if not KEY:
        sys.exit("Secret GEMINI_API_KEY belum diisi (Settings > Secrets and variables > Actions).")
    failed = False
    for path in sorted(glob.glob("episodes/*/episode.json")):
        d = os.path.dirname(path); ep = json.load(open(path, encoding="utf-8"))
        voice = ep.get("voice", "Algenib"); gstyle = ep.get("vo_style", "")
        os.makedirs(f"{d}/audio", exist_ok=True)
        status = {"episode": ep["id"], "model": MODEL, "voice": voice, "scenes": {}}
        for sc in ep["scenes"]:
            style = ", ".join(x for x in (gstyle, sc.get("vo_style", "")) if x)
            h = hashlib.sha1(json.dumps([MODEL, voice, style, sc["narration"]], ensure_ascii=False).encode()).hexdigest()
            wav, hf = f"{d}/audio/{sc['id']}_gemini.wav", f"{d}/audio/{sc['id']}.hash"
            if os.path.exists(wav) and os.path.exists(hf) and open(hf).read().strip() == h:
                status["scenes"][sc["id"]] = "sudah ada"; continue
            pcm, err = gemini(sc["narration"], style, voice)
            if err:
                status["scenes"][sc["id"]] = "GAGAL: " + err; failed = True; print(sc["id"], err); continue
            open(wav, "wb").write(pcm); open(hf, "w").write(h)
            status["scenes"][sc["id"]] = "baru"; print(sc["id"], "ok"); time.sleep(8)
        status["selesai"] = not any(v.startswith("GAGAL") for v in status["scenes"].values())
        json.dump(status, open(f"{d}/audio/status.json", "w"), ensure_ascii=False, indent=1)
    if failed: print("::warning::Sebagian adegan gagal; lihat status.json")


if __name__ == "__main__":
    main()
