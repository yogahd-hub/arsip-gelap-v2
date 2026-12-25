# Dialog dengan suara tokoh sendiri

Berlaku untuk `vo_mode: "utuh"`. Naskah tanpa label tetap satu suara seperti biasa.

**Narasi** (di `episode.json`): `Lalu corongnya berbunyi, [BIMA, corong] "Yah, tolong."`
- Label hanya berlaku untuk satu kutipan tepat sesudahnya, lalu kembali ke narator. Kutipan tanpa label dibaca narator.
- Efek opsional setelah koma: `telepon`, `corong`, `jauh`.
- Label tidak masuk subtitle. `jeda` dan `at` tetap memakai kata biasa.

**Suara tokoh** (di `episode.json`, wajib untuk tiap label):
```json
"voices": {"BIMA": {"voice": "Puck", "style": "remaja laki-laki, suara ringan, pelan dan datar"}}
```
Opsional per tokoh: `speed`, `nada` (semiton, bawaan +1.5 untuk horor), `keras` (dB).

**Alur:** push episode.json -> `audio/babak*_n.wav` (narator) + `audio/dialog_<tokoh>_n.wav` -> `vo_utuh.py` menyisipkannya.
Take rusak: hapus berkas `.wav` dan `.hash`-nya, lalu push ulang. Contoh jadi: `episodes/jangan_sebut3d`.
