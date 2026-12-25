# Watermark, layar pilihan A/B, dan hitung mundur

## Watermark (2D dan 3D)
Kiri atas sepanjang video (kecuali sampul): `watermark` + PART + judul. Diambil otomatis dari `title` ("Sandal Terbalik — Part 1").
Bisa ditulis sendiri: `"part": 1`, `"judul_pendek": "Tanjakan Emen"` (pakai kalau judulnya lebih dari ±60 huruf, supaya tidak terpotong).

## Layar pilihan (3D)
Adegan **terakhir** menjadi adegan pilihan. Tiap shot-nya dirender satu gambar dan **diam (freeze)** selama A/B dibacakan. Setelah narasi habis: jam hitung mundur + suara detik, lalu kartu "Tulis A atau B di komentar".

Bentuk 1, kartu di atas gambar (bawaan):
```json
"pilihan": {"adegan": "s15", "a": ["BALIK", "SANDALNYA"], "a_at": "Kubalik", "b": ["BANGUNKAN", "IBU DULU"], "b_at": "kubangunkan"}
```
Bentuk 2, layar terbelah atas/bawah:
```json
"pilihan": {"a": {"shot": "s15a", "teks": ["Buka", "lantainya"], "kata": "kubuka", "fokus": 0.5}, "b": {"shot": "s15b", "teks": ["Gandeng", "Tia"], "kata": "atau", "fokus": 0.4}}
```
Opsional: `hitung` (5 detik), `kartu` (4 detik), `lanjut` ("Part 2", bawaan = part + 1), `saat` (0-1, bagian shot yang dibekukan).

- Video bertambah `hitung + kartu` detik di luar `timeline.json`. Jangan menambah jeda panjang sendiri.
- Suara detik ditempel otomatis di akhir `cepat/audio.py` dan `cepat/sfx.py`. Manual: `python3 blender3d/cepat/detik.py video/<id>/public`.
- Hasil vote di awal Part 2 dst.: `"hasil": {"teks": "PILIHAN KALIAN: A", "detik": 3}`
- Tes: `python3 blender3d/cepat/render.py --set <set> --video video/<id>/public --out /tmp/h --lokal pilihan:0-300`
- Subtitle dialog tokoh berlabel otomatis kuning, narator putih.
