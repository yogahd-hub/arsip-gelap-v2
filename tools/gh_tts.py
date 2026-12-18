#!/usr/bin/env python3
"""Dijalankan oleh GitHub Actions: buat suara Gemini TTS untuk setiap episode di episodes/<id>/episode.json.

Failover kunci (primary -> fallback) HANYA untuk gangguan ketersediaan/otorisasi:
  - server error 5xx, timeout / koneksi putus
  - kunci utama ditolak (401/403), mis. sudah dihapus atau sedang dirotasi
Untuk 429 / RESOURCE_EXHAUSTED TIDAK pindah kunci: batas per menit -> tunggu lalu coba lagi dengan kunci yang sama;
kuota harian habis -> berhenti dan tandai adegan gagal (dilanjutkan besok atau generate manual).

Hanya adegan yang narasi/gaya/suaranya berubah yang di-generate ulang (hemat kuota).
Hasil: episodes/<id>/audio/<scene>_gemini.wav + <scene>.hash + status.json.
"""
import base64, glob, hashlib, json, os, sys, time, urllib.error, urllib.request

MODEL = os.environ.get("GEMINI_TTS_MODEL", "gemini-3.8-flash-tts")
KEYS = [k for k in (os.environ.get("GEMINI_API_KEY_PRIMARY") or os.environ.get("GEMINI_API_KEY", ""),
                    os.environ.get("GEMINI_API_KEY_FALLBACK", "")) if k]
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"


class QuotaExhausted(Exception):
    pass


def call(key, body):
    req = urllib.request.Request(URL, data=json.dumps(body).encode(),
                                 headers={"x-goog-api-key": key, "Content-Type": "application/json"})
    r = json.load(urllib.request.urlopen(req, timeout=180))
    return base64.b64decode(r["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])


def gemini(text, style, voice):
    part = {"text": text}
    if style: part["speech_metadata"] = {"style": style}
    body = {"contents": [{"role": "user", "parts": [part]}],
            "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"voice": voice}}}}
    last = None
    for ki, key in enumerate(KEYS):              # ki 0 = primary, 1 = fallback
        for attempt in range(5):
            try:
                return call(key, body), None
            except urllib.error.HTTPError as e:
                msg = e.read().decode(); last = f"HTTP {e.code}: {msg[:160]}"
                if e.code == 429:
                    low = msg.lower()
                    # kuota harian habis (PerDay / per day / daily), atau sudah 3x menunggu tetap 429: berhenti, jangan pindah kunci
                    if "perday" in low or "per day" in low or "daily" in low or attempt >= 2:
                        print("429:", msg[:600].replace("\n", " "))
                        raise QuotaExhausted("kuota Gemini habis (429)")
                    print("batas per menit, tunggu…"); time.sleep(35); continue   # kunci yang sama
                if e.code in (401, 403):
                    print(f"kunci {'utama' if ki == 0 else 'cadangan'} ditolak ({e.code})"); break   # -> fallback
                if e.code >= 500:
                    time.sleep(6 * (attempt + 1)); continue
                return None, last                # 400 dll: kesalahan permintaan, ganti kunci tidak membantu
            except (urllib.error.URLError, TimeoutError, OSError) as e:
                last = f"koneksi: {e}"; time.sleep(6 * (attempt + 1)); continue
        if ki == 0 and len(KEYS) > 1:
            print("pindah ke kunci cadangan (gangguan pada kunci utama)")
    return None, last or "gagal"


def main():
    if not KEYS:
        sys.exit("Secret GEMINI_API_KEY_PRIMARY (atau GEMINI_API_KEY) belum diisi.")
    stop = False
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
            if stop:
                status["scenes"][sc["id"]] = "GAGAL: kuota harian Gemini habis (429)"; continue
            try:
                pcm, err = gemini(sc["narration"], style, voice)
            except QuotaExhausted as q:
                stop = True; status["scenes"][sc["id"]] = f"GAGAL: {q}"; print(sc["id"], q); continue
            if err:
                status["scenes"][sc["id"]] = "GAGAL: " + err; print(sc["id"], err); continue
            open(wav, "wb").write(pcm); open(hf, "w").write(h)
            status["scenes"][sc["id"]] = "baru"; print(sc["id"], "ok"); time.sleep(8)
        status["selesai"] = not any(v.startswith("GAGAL") for v in status["scenes"].values())
        json.dump(status, open(f"{d}/audio/status.json", "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
