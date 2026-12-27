# Arsip Gelap v2

Perantara suara **Gemini TTS** untuk video animasi horor Arsip Gelap v2. Render video tetap di Claude.

## Alur
1. Claude menaruh naskah di `episodes/<id>/episode.json` lalu push.
2. GitHub Actions (**3 Rekam suara (bukan video)**) membuat suara per adegan memakai secret `GEMINI_API_KEY`
   dan menyimpannya ke `episodes/<id>/audio/` (`<adegan>_gemini.wav` + `status.json`).
   Hanya adegan yang narasinya berubah yang dibuat ulang, supaya kuota Gemini hemat.
3. Claude mengambil suaranya, menambah efek seram, lalu menggambar, mengecek pratinjau, dan merender.

## Pengaturan sekali
Settings → Secrets and variables → Actions → **New repository secret**
- Name: `GEMINI_API_KEY`
- Secret: API key dari Google AI Studio

Jangan menulis API key di file mana pun di repo ini.

## Render video otomatis (render paralel)
- `mesin/` = mesin video (Remotion), mendukung beberapa shot per adegan (`shots` di episode.json).
- Claude mem-push gambar + suara olahan satu episode ke `video/<id>/` (berisi `public/` dan `src/episode/`).
- Workflow **Render video** (`.github/workflows/render.yml`) otomatis jalan: video dibagi ke 19 mesin GitHub,
  disambung, lalu MP4-nya muncul di tab **Releases**. Render ulang manual: Actions → Render video → Run workflow → isi nama episode.
