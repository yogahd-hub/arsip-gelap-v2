# pose.py: 44 gerakan badan siap pakai

Sumber: Mesh2Motion (https://github.com/Mesh2Motion/mesh2motion-app, commit 342da14). Animasinya CC0 1.0: bebas dipakai, tanpa wajib mencantumkan nama. Yang disimpan di sini hanya `gerak.npz` (415 KB).

Cara pakai ada di awal `pose.py`. Urutan tiap frame: `gerak()` / `jalan()` / `duduk_di()` -> `kepala`, `letak`, `pegang` -> `ekspresi` -> `rambut`. Sebelum kembali ke `n.diam()` atau `n.langkah()`, panggil `lepas(n)`.

| Untuk | Gerakan |
|---|---|
| Jalan | walk, walk-relaxed, walk-female, walk-cautious, walk-stealth, walk-backwards (pakai `mundur=1`), walk-carry, walk-injured, texting-walk, zombie-walk |
| Lari | jog, run-stealth, sprint |
| Sembunyi | crouch-idle, crouch-walk, crawl |
| Berdiri | idle-subtle, idle-listening, idle-talking, idle-talkingphone, idle-lantern, idle-torch |
| Takut | shiver, dodge-back, help-two-arms, sit-ground-crying |
| Benda dan pintu | knock, open-door, interact, pick-up, pickup-table, push |
| Berputar | turn-left-90, turn-right-90, turn-left-180 |
| Duduk, tidur | sitting-enter, sitting-idle, sitting-exit, sit-ground-idle, kneel, sleeping, laytoidle |
| Sosok | levitate-idle, zombie-idle |

## Kaki dan perabot
- Duduk di kursi/bangku: selalu `duduk_tepi(n, 'sitting-idle', t, x, y, z, rz)`, bukan `duduk_di`. Lutut otomatis lewat tepi depan, jadi betis tidak menembus dudukan (di Ibu Pulang Part 1 dulu 17,6 cm, sekarang sekitar 2 cm: pantat menekan dudukan).
- Bergegas di dalam rumah (jarak di bawah 3 meter): `walk` yang dipercepat. `run-stealth` dan `jog` membuat tokoh merunduk seperti kuda-kuda.

## Hasil uji (26 Des 2026): `python3 blender3d/uji_pose.py <set> <tokoh>`
- Rani, semua 44 gerakan: 43 aman. Tokoh lain: jas, kunti, ayah (sarung), ibu (gaun).
- Telapak yang menapak bergeser paling banyak sekitar 3 cm per putaran langkah (lari sekitar 4 cm).
- Rambut: tidak ada yang masuk badan atau baju. Lengan: paling dalam 0,2 cm.

## Batasan
- `crouch-walk`: telapak masih bergeser 10-24 cm per putaran. Bingkai dari pinggang ke atas.
- `crawl` ditolak otomatis untuk sarung, rok, gamis, dan gaun (kainnya menggembung).
- Gaun pendek: jongkok, memungut, duduk di lantai, dan tidur memperlihatkan bagian dalam rok. `pose.py` memberi peringatan.
- Sol sepatu bot bisa tenggelam sampai 1,5 cm, dan 3 cm waktu sprint.
- Jari tidak ikut dari sumber: selalu `rileks`, lalu timpa dengan pose dari `tangan.py`.
- Tangan yang harus menyentuh gagang, HP, atau meja tetap diarahkan dengan `letak` / `pegang`, lalu cek dengan `cek_tembus.py`.
- Tinggi kursi yang pas untuk tiap tokoh: `tinggi_duduk(n)`.
