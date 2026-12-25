# Layar pilihan A/B (seri bersambung)

Di `episode.json`:
```json
"pilihan": {
  "a": {"shot": "s15a", "teks": ["Buka", "lantainya"], "kata": "kubuka", "fokus": 0.5},
  "b": {"shot": "s15b", "teks": ["Gandeng", "Tia"], "kata": "atau", "fokus": 0.4},
  "hitung": 5, "kartu": 5, "lanjut": "Part 2"
},
"hasil": {"teks": "PILIHAN KALIAN: A", "detik": 3}
```
- **Adegan terakhir** otomatis menjadi layar terbelah: atas = A, bawah = B. Tiap sisi menyala saat `kata` diucapkan.
- Gambarnya diambil dari frame ke-80% (`saat`: 0.8) shot yang disebut, jadi cukup dua gambar yang dirender. `fokus` = pusat potongan dari atas (0) ke bawah (1).
- Setelah narasi habis: hitung mundur `hitung` detik (dengan detak), lalu kartu "Tulis A atau B di komentar" `kartu` detik. Video bertambah `hitung + kartu` detik di luar `timeline.json`.
- `hasil` (opsional, Part 2 dst.): pemenang vote sebelumnya, tampil di adegan pertama.
- Tiap sisi hanya terlihat setengah layar: taruh wajah/tangan penting di tengah shot, bukan di tepi.
- Tes: `python3 blender3d/cepat/render.py --set <set> --video video/<id>/public --out /tmp/h --lokal pilihan:0-300`
- Subtitle dialog tokoh berlabel otomatis kuning, narator putih.
