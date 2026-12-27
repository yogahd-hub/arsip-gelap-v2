#!/usr/bin/env python3
"""Dijalankan oleh GitHub Actions: buat suara Gemini TTS untuk setiap episode di episodes/<id>/episode.json.

Failover kunci (primary -> fallback -> fallback_2 -> fallback_3):
- server error 5xx, timeout / koneksi putus
- kunci ditolak (401/403)
- 429 / RESOURCE_EXHAUSTED: batas per menit -> tunggu lalu coba lagi; kuota harian habis -> pindah ke kunci berikutnya.

Hanya adegan yang narasi/gaya/suaranya berubah yang di-generate ulang (hemat kuota).
Hasil: episodes/<id>/audio/<scene>_gemini.wav + <scene>.hash + status.json.
"""
import base64, glob, hashlib, json, os, re, sys, time, urllib.error, urllib.request

MODEL = os.environ.get("GEMINI_TTS_MODEL", "gemini-2.5-flash-preview-tts")
KEYS = [k for k in (
    os.environ.get("GEMINI_API_KEY_PRIMARY") or os.environ.get("GEMINI_API_KEY", ""),
    os.environ.get("GEMINI_API_KEY_FALLBACK", ""),
    os.environ.get("GEMINI_API_KEY_FALLBACK_2", ""),
    os.environ.get("GEMINI_API_KEY_FALLBACK_3", ""),
    os.environ.get("GEMINI_API_KEY_FALLBACK_4", ""),
    os.environ.get("GEMINI_API_KEY_FALLBACK_5", ""),
    os.environ.get("GEMINI_API_KEY_FALLBACK_6", ""),
    os.environ.get("GEMINI_API_KEY_FALLBACK_7", ""),
    os.environ.get("GEMINI_API_KEY_FALLBACK_8", ""),
) if k]
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"


class QuotaExhausted(Exception):
    pass


def call(key, body):
    req = urllib.request.Request(
        URL,
        data=json.dumps(body).encode(),
        headers={"x-goog-api-key": key, "Content-Type": "application/json"},
    )
    r = json.load(urllib.request.urlopen(req, timeout=180))
    cand = r.get("candidates", [{}])[0]
    content = cand.get("content")
    if not content or "parts" not in content:
        reason = cand.get("finishReason", "UNKNOWN")
        raise ValueError(f"respons kosong (finishReason={reason}): {json.dumps(r)[:300]}")
    data = content["parts"][0].get("inlineData", {}).get("data")
    if not data:
        raise ValueError(f"tidak ada inlineData audio: {json.dumps(cand)[:300]}")
    return base64.b64decode(data)


def gemini(text, style, voice, maks=None, awal=0):
    """awal = nomor kunci yang dicoba lebih dulu; kunci lain tetap jadi cadangan."""
    prompt = f"Bacakan dengan gaya: {style}.\n\n{text}" if style else text
    body = {
        "contents": [{"role": "user", "parts": [{"text": prompt}]}],
        "generationConfig": {
            "responseModalities": ["AUDIO"],
            "speechConfig": {
                "voiceConfig": {
                    "prebuiltVoiceConfig": {"voiceName": voice}
                }
            },
        },
    }
    if maks: body["generationConfig"]["maxOutputTokens"] = maks   # 25 token = 1 detik; rekaman macet tidak berjalan bermenit-menit
    last = None
    all_429 = True
    for u in range(len(KEYS)):
        ki = (awal + u) % len(KEYS); key = KEYS[ki]
        label = "utama" if ki == 0 else f"cadangan-{ki}"
        for attempt in range(5):
            try:
                return call(key, body), None
            except ValueError as e:
                all_429 = False
                last = str(e)
                print(f"peringatan pada kunci {label} (percobaan {attempt + 1}): {last}")
                if attempt < 2:
                    time.sleep(5)
                    continue
                return None, last
            except urllib.error.HTTPError as e:
                msg = e.read().decode(); last = f"HTTP {e.code}: {msg[:160]}"
                if e.code == 429:
                    low = msg.lower()
                    if "perday" in low or "per day" in low or "daily" in low or attempt >= 2:
                        print(f"429 pada kunci {label}:", msg[:300].replace("\n", " "))
                        break
                    print(f"batas per menit pada kunci {label}, tunggu…"); time.sleep(35); continue
                all_429 = False
                if e.code in (401, 403):
                    print(f"kunci {label} ditolak ({e.code})"); break
                if e.code >= 500:
                    time.sleep(6 * (attempt + 1)); continue
                return None, last
            except (urllib.error.URLError, TimeoutError, OSError) as e:
                all_429 = False
                last = f"koneksi: {e}"; time.sleep(6 * (attempt + 1)); continue
        if u < len(KEYS) - 1:
            q = (ki + 1) % len(KEYS); print("pindah ke kunci " + ("utama" if q == 0 else f"cadangan-{q}"))
    if all_429:
        raise QuotaExhausted("semua kunci Gemini habis kuota (429)")
    return None, last or "gagal"


def simpan(status, d):
    status["selesai"] = not any(v.startswith("GAGAL") for v in status["scenes"].values())
    json.dump(status, open(f"{d}/audio/status.json", "w"), ensure_ascii=False, indent=1)


LABEL = re.compile(r'\[([^\],]+)(?:,\s*(\w+))?\]\s*(["\u201c][^"\u201d]*["\u201d])')


def pecah(narasi):
    """Narasi -> [(tokoh, efek, teks)]; tokoh None = narator.
    Dialog bersuara sendiri ditulis: [BIMA] "Yah, tolong."  atau dengan efek: [BIMA, corong] "Yah, tolong."
    Label hanya berlaku untuk satu kutipan tepat sesudahnya; setelah itu kembali ke narator."""
    s = re.sub(r"<[^>]+>", " ", narasi); o = []; a = 0
    for m in LABEL.finditer(s):
        o += [(None, None, s[a:m.start()].strip()), (m[1].strip().upper(), m[2] and m[2].lower(), m[3].strip())]; a = m.end()
    o.append((None, None, s[a:].strip())); o = [q for q in o if re.search(r"\w", q[2])]
    sisa = [q[2] for q in o if re.search(r"[\[\]]", q[2])]
    if sisa: raise SystemExit('Label dialog salah tulis (harus [NAMA] "kalimat"): ' + sisa[0])
    return o


def bagi(ep):
    """Bagian narator per babak: [[(nomor adegan, nomor potongan, teks)]]. Dipakai juga oleh vo_utuh.py supaya pembagiannya selalu sama."""
    B, S = [[]], set(ep.get("vo_bagian") or [])
    for i, sc in enumerate(ep["scenes"]):
        if sc["id"] in S and B[-1]: B.append([])
        B[-1] += [(i, j, t) for j, (k, _, t) in enumerate(pecah(sc["narration"])) if k is None]
    return [b for b in B if b]


def dialog(ep):
    """Kalimat tiap tokoh: {tokoh: [(nomor adegan, nomor potongan, efek, teks)]}. Suaranya wajib ada di "voices"."""
    D = {}
    for i, sc in enumerate(ep["scenes"]):
        for j, (k, e, t) in enumerate(pecah(sc["narration"])):
            if k: D.setdefault(k, []).append((i, j, e, t))
    for k in D:
        if k not in (ep.get("voices") or {}): raise SystemExit(f'Tokoh {k} belum punya suara: isi "voices": {{"{k}": {{"voice": "Puck", "style": "..."}}}}')
    return D


def nama_file(k): return "dialog_" + re.sub(r"\W+", "_", k.lower())


def utuh(ep, d, voice, gstyle, status, stop):
    """vo_mode "utuh": seluruh naskah direkam dalam SATU panggilan dengan satu gaya, supaya nadanya tidak
    berubah antar adegan. Hasil audio/utuh_<n>.wav (beberapa take), dipilih dan dipotong oleh vo_utuh.py."""
    # "vo_bagian": ["s05", "s08"] = naskah panjang (>120 kata) direkam per babak mulai dari adegan itu; di atas ±120 kata suara Gemini rusak
    # Dialog berlabel [TOKOH] direkam terpisah dengan suara tokoh itu (audio/dialog_<tokoh>_<n>.wav), satu paragraf per kalimat.
    B = [[t for _, _, t in b] for b in bagi(ep)]
    gaya = (gstyle + ". Ini satu rekaman utuh oleh satu narator: nada dasar, volume, dan tempo tetap sama dari kalimat pertama "
            "sampai kalimat terakhir. Jangan berbisik, jangan berteriak, jangan menirukan suara tokoh. Beri jeda satu detik di setiap pergantian paragraf")
    from concurrent.futures import ThreadPoolExecutor
    kerja = []; T = range(1, int(ep.get("vo_take", 2)) + 1); R = [(f"utuh_{n}" if len(B) == 1 else f"babak{p + 1}_{n}", n, "\n\n".join(B[p]), gaya, voice) for p in range(len(B)) for n in range(1, int((ep.get("vo_take_babak") or {}).get(str(p + 1), T[-1])) + 1)]   # "vo_take_babak": {"5": 5} = babak 5 direkam 5 kali
    for t, L in dialog(ep).items():
        v = ep["voices"][t]; gt = (v.get("style", "") + ". Ini kumpulan kalimat satu tokoh untuk film, bukan dibacakan narator: ucapkan seperti orang sungguhan sedang bicara, "
                                   "suara dan volume tokohnya tetap sama. Beri jeda dua detik di setiap pergantian paragraf")
        R += [(f"{nama_file(t)}_{n}", n, "\n\n".join(q[3] for q in L), gt, v["voice"]) for n in T]
    for k, n, teks, gaya, voice in R:
        h = hashlib.sha1(json.dumps([MODEL, voice, gaya, teks, n], ensure_ascii=False).encode()).hexdigest()
        wav, hf = f"{d}/audio/{k}.wav", f"{d}/audio/{k}.hash"
        if os.path.exists(wav) and os.path.exists(hf) and open(hf).read().strip() == h: status["scenes"][k] = "sudah ada"; continue
        if stop: status["scenes"][k] = "GAGAL: semua kuota harian Gemini habis (429)"; continue
        kerja.append((k, teks, gaya, voice, wav, hf, h))
    W = max(5, min(9, len(KEYS)))   # rekaman bersamaan = jumlah kunci
    def satu(a):
        i, (k, teks, gaya, voice, wav, hf, h) = a; time.sleep(1.5 * (i % W) if i < W else 0); t = time.time()   # tiap rekaman mulai dari kunci yang berbeda, supaya batas per menit terbagi rata
        try: pcm, err = gemini(teks, gaya, voice, 700 + 22 * len(teks.split()), awal=i % len(KEYS))
        except QuotaExhausted as q: return k, "GAGAL: " + str(q), True
        if err: print(k, err, flush=True); return k, "GAGAL: " + err, False
        open(wav, "wb").write(pcm); open(hf, "w").write(h); print(k, "ok %.0f dtk" % (time.time() - t), flush=True); return k, "baru", False
    with ThreadPoolExecutor(W) as ex:
        for k, st, q in ex.map(satu, enumerate(kerja)): status["scenes"][k] = st; stop = stop or q
    return stop


def main():
    if not KEYS:
        sys.exit("Secret GEMINI_API_KEY_PRIMARY (atau GEMINI_API_KEY) belum diisi.")
    stop = False
    for path in sorted(glob.glob("episodes/*/episode.json")):
        d = os.path.dirname(path); ep = json.load(open(path, encoding="utf-8"))
        voice = ep.get("voice", "Algenib"); gstyle = ep.get("vo_style", "")
        os.makedirs(f"{d}/audio", exist_ok=True)
        status = {"episode": ep["id"], "model": MODEL, "voice": voice, "scenes": {}}
        if ep.get("vo_mode") == "utuh":
            stop = utuh(ep, d, voice, gstyle, status, stop); simpan(status, d); continue
        for sc in ep["scenes"]:
            sc["narration"] = LABEL.sub(lambda m: m[3], sc["narration"])   # mode per adegan: satu suara, label tidak ikut terbaca
            style = ", ".join(x for x in (gstyle, sc.get("vo_style", "")) if x)
            h = hashlib.sha1(json.dumps([MODEL, voice, style, sc["narration"]], ensure_ascii=False).encode()).hexdigest()
            wav, hf = f"{d}/audio/{sc['id']}_gemini.wav", f"{d}/audio/{sc['id']}.hash"
            if os.path.exists(wav) and os.path.exists(hf) and open(hf).read().strip() == h:
                status["scenes"][sc["id"]] = "sudah ada"; continue
            if stop:
                status["scenes"][sc["id"]] = "GAGAL: semua kuota harian Gemini habis (429)"; continue
            try:
                pcm, err = gemini(sc["narration"], style, voice)
            except QuotaExhausted as q:
                stop = True; status["scenes"][sc["id"]] = f"GAGAL: {q}"; print(sc["id"], q); continue
            if err:
                status["scenes"][sc["id"]] = "GAGAL: " + err; print(sc["id"], err); continue
            open(wav, "wb").write(pcm); open(hf, "w").write(h)
            status["scenes"][sc["id"]] = "baru"; print(sc["id"], "ok"); time.sleep(8)
        simpan(status, d)


if __name__ == "__main__":
    main()
