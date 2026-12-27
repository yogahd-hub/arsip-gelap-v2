# Gaya HD (tekstur.py + hd.py)
Dipelajari dari video rujukan: 720x1280, 24 fps, semua frame asli, satu sumber cahaya hangat di ruang gelap, latar kabur, tekstur padat, buram gerak.
BELUM tersambung ke cepat/render.py. Contoh lengkap: hd_contoh/adegan.py.
- `hd.bahan('nama', 'tembok', uk=2.6, timbul=.02, cat=(150, 126, 96))`: tembok, papan, ubin, plafon, rajut, denim, katun, tanah. Gambar dibuat sekali (1-9 detik) ke folder TEKSTUR (bawaan /tmp/tekstur_ag).
- Tokoh: `hd.kulit_hd(n)`, `hd.rambut_hd(n)`, `hd.kain_hd(n, 'celana', 'denim')`, `hd.kardigan(n, (146, 110, 62))` (baju harus berlengan panjang), `al = hd.alis(n)` lalu `al()` tiap frame sesudah `n.rambut()`.
- Kamera: `Cam(40, fstop=1.8)`, fokus di muka, goyang halus. Cahaya: satu POINT kecil 60-80 W dekat tokoh, pengisi biru 7-10 W dari samping, tanpa cahaya rata.
- Render: `hd.siap_render(720, 8)`, 24 fps tanpa frame antara; sesudahnya `hd.buram(A, B)` lalu `hd.warnai(im, f, pijar=.5)`.
- Terukur di chat (2 inti CPU): 26 detik per frame, 8 sampel.
