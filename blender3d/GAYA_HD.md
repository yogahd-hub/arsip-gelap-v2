# Gaya HD (tekstur.py + hd.py)
Dipelajari dari video rujukan: 720x1280, 24 fps, semua frame asli, satu sumber cahaya hangat di ruang gelap, latar kabur, tekstur padat, buram gerak.
BELUM tersambung ke cepat/render.py. Contoh lengkap: hd_contoh/adegan.py.
- `hd.bahan('nama', 'tembok', uk=2.6, timbul=.02, cat=(150, 126, 96))`: tembok, papan, ubin, plafon, rajut, denim, katun, tanah. Gambar dibuat sekali (1-9 detik) ke folder TEKSTUR (bawaan /tmp/tekstur_ag).
- **Wajah** (wajah_hd.py): di tokoh.json tambahkan `"hd": 1`, jalankan buat_tokoh.py, lalu `f = wajah_hd(n, seed=6, bintik=1, merah=.55, bibir=(.80, .47, .47))`; tiap frame sesudah `n.rambut()` panggil `f()`. Isinya peta kulit 2048 px yang dilukis dari bentuk wajah, iris, bulu mata, alis, dan rambut halus. Pembuatan pertama sekitar 20 detik, lalu memakai cache. `seed` = letak bintik dan tahi lalat.
- Kulit foto MakeHuman: `wajah_hd(n, foto='kulit.png')` (UV asli `mh`; belum pernah dicoba dengan gambar asli).
- Wajah alami untuk perempuan muda: `wajah_halus` .45-.7, `badan` .1, `kulit` [.40, .235, .15]. Lihat 6-8 seed dulu lalu pilih satu.
- Baju: `hd.kain_hd(n, 'celana', 'denim')`, `hd.kardigan(n, (146, 110, 62))` (baju harus berlengan panjang; panggil sebelum `wajah_hd`).
- Kamera: `Cam(40, fstop=1.8)`, fokus di muka, goyang halus. Cahaya: satu POINT kecil 60-80 W dekat tokoh, pengisi biru 7-10 W dari samping, tanpa cahaya rata.
- Render: `hd.siap_render(720, 8)`, 24 fps tanpa frame antara; sesudahnya `hd.buram(A, B)` lalu `hd.warnai(im, f, pijar=.5)`.
- Terukur di chat (2 inti CPU): 26 detik per frame badan, sekitar 35 detik per frame jarak dekat, 8 sampel.
