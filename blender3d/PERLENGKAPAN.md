# Perlengkapan adegan 3D

Benda, sikap, ekspresi, dan ruangan tinggal dipanggil. Tempat, wajah, dan baju wajib baru di tiap CERITA atau SERI baru: ganti `seed`, ukuran, warna, bahan, dan gaya.

**Part lanjutan dalam satu seri:** tokoh, wajah, rambut, baju, dan tempat HARUS sama dengan part sebelumnya, kecuali naskah meminta lain. Pakai dulu set dan `tokoh.blend` seri itu; perlengkapan di sini hanya untuk yang belum ada.

**Nama render:** awali pesan commit render dengan `VIDEO: <Judul Seri> Part <n>`. Nama rilis dan berkas dibuat otomatis dari `title` di episode.json (`<Judul Seri> — Part <n>`).

```python
from kit import *; from alat import *; from manusia import Manusia
from perabot import *; from ruang import *; from pose import sikap, wajah, tatap, berdiri_di

def s01a():
    R = ruang_tamu(seed=7, hari='malam', tanpa=('depan',)); n = Manusia(TB, 'rani'); k = R.isi['sofa']; c = Cam(35)
    def u(t, d):
        sikap(n, 'duduk', t, kursi=k); tatap(n, R.pintu[0].ketuk(), ease(t - 1)); wajah(n, 'cemas', .8, t); n.rambut(t); c.at((.6, -.8, 1.5), (0, 2.5, .9))
    return u
```
Urutan tiap frame: `sikap` -> `tatap` -> `wajah` -> `rambut` (selalu terakhir).

**Aturan bersama**
- Alas benda di z = 0, muka menghadap -Y seperti Manusia. `putar` benda = derajat, `rz` tokoh = radian.
- `warna` = nama (`WARNA` di perabot.py) atau `(r, g, b)`. `ukuran` = `(lebar, dalam, tinggi)` meter; pintu, jendela, bingkai `(lebar, tinggi)`; piring, gelas, sandal, pot, jam, ember satu angka.
- Impor dengan `import perabot as P` kalau di scenes.py ada fungsi bernama sama (`pintu`, `meja`, ...).
- Semua benda: `.taruh(x, y, z, putar)`, `.titik(x, y, z)` lokal ke dunia, `.di(x, y)` titik di atas permukaannya, `.e` empty induk.
- `suasana(...)` harus dipanggil sebelum membuat benda. `Ruang` dan ruangan jadi sudah memanggilnya lewat `hari=`.

## Benda (perabot.py)
| Benda | Contoh | Gaya |
|---|---|---|
| Pintu | `p = pintu(0, 4, gaya='tua', warna='cokelat', buka=30); p.buka(60)` | tua, panel, polos, kaca, krepyak, besi, mandi; `daun=2`, `nomor=7`, `grendel=True`, `ayun='luar'` |
| Jendela | `j = jendela(1, 4, gaya='nako', tirai='krem', cahaya='malam'); j.sibak(.5)` | kaca, kotak, krepyak, nako, mati; `teralis=True` |
| Gorden | `gorden(1, 3.9, .8, lebar=1.4, tinggi=1.4, warna='merah tua', buka=.4)` | |
| Meja | `m = meja(0, 2, gaya='tamu', taplak='krem'); piring(*m.di(.1, 0), isi='nasi')` | kayu, tamu, bulat, belajar, nakas, plastik, dapur |
| Kursi | `k = kursi(1, 2, putar=-90, gaya='rotan')` | kayu, makan, tamu, rotan, plastik, bangku, bakso, sofa, kantor |
| Kasur | `kasur(0, 3, gaya='besi', sprei='biru muda', guling=True, selimut='merah')` | ranjang, lantai, besi, dipan |
| Lemari | `l = lemari(-1, 3, gaya='kaca'); l.buka(0, 45)` | kayu, kaca, cermin, plastik, kecil |
| Rak | `r = rak(0, 3, gaya='piring', isi=True)`; tinggi papan di `r.papan` | kayu, bambu, piring, dinding |
| Piring | `piring(*m.di(), gaya='blirik', isi='gorengan')` | polos, blirik, mangkuk; isi nasi, gorengan, kue, buah |
| Gelas | `gelas(*m.di(.2, 0), gaya='bening', isi='kopi')` | bening, cangkir, blirik, tinggi |
| Sandal | `s = sandal(0, 0, letak='terbalik', warna='hijau'); s.kaki[0].location.x += .1` | jepit, selop; letak rapi, terbalik, berantakan, satu |
| Lampu | `l = lampu(0, 2, 2.6, gaya='kap', kuat=.8); l.nyala(kedip(t))`; api: `l.api(t)` | bohlam, kap, gantung, neon, dinding, teplok, meja, tiang, lentera, lilin |
| Jam | `a = jam(0, 3.95, 2, gaya='bandul', pukul='02:00'); a.setel('02:01')` | bulat, kotak, bandul, digital |
| Pagar | `g = pagar(0, -5, gaya='bambu', panjang=8, gerbang=1); g.buka(40)` | kayu, bambu, besi, tembok |
| Pot | `pot(1, 0, tanaman='palem', warna='putih')` | puring, lidah mertua, palem, bunga, kering |
| Pohon | `h = pohon(-3, -4, gaya='pisang', seed=3); h.angin(t)` | rindang, beringin, pisang, kelapa, bambu, semak, kering |
| Alas | `alas(0, 2, gaya='karpet', ukuran=(2, 1.4))` | tikar, karpet, keset |
| Bingkai | `bingkai(0, 3.95, 1.6, gambar='foto.jpg')`; di meja: `diri=True` | |
| Lainnya | `kompor(*m.di(), api=True)`, `galon(1, 1)`, `ember(1, 0, gayung=True)`, `bantal(0, 1, .2)`, `h = hp(gambar='chat.png')` | |

## Sikap (pose.py): `sikap(n, 'nama', t, ...)`
Berlaku untuk semua: `di=(x, y)`, `hadap=(x, y)` atau `rz=`, dan `lanjut=('sikap lain', q, dict(pilihannya))` untuk perpindahan halus (q 0..1).

| Sikap | Contoh |
|---|---|
| berdiri | `sikap(n, 'berdiri', t, di=(0, 2), hadap=(0, 0), gaya='mendengar')` (biasa, mendengar, bicara, gemetar) |
| jalan | `sikap(n, 'jalan', t, dari=(0, 4), ke=(0, 1), gaya='hati-hati')` (biasa, santai, perempuan, hati-hati, mengendap, pincang, membawa) |
| lari | `sikap(n, 'lari', t, dari=(0, 8), ke=(0, 1))` (biasa, kencang); jarak di bawah 3 m pakai jalan dengan `detik=` pendek |
| duduk | `sikap(n, 'duduk', t, kursi=k)`; di sofa geser dengan `geser=.3`; `maju=10` condong |
| jongkok | `sikap(n, 'jongkok', t, tangan='lantai')` (lutut, lantai, None) |
| membungkuk | `sikap(n, 'membungkuk', t, kuat=.8, tangan='lutut')` |
| menoleh | `sikap(n, 'menoleh', t, arah='belakang', kuat=ease(t))` (kiri, kanan, belakang, belakang kanan, atas, bawah, atau titik) |
| mengintip | `sikap(n, 'mengintip', t, sisi='kanan', kuat=ease(t), tepi=(x, y, 1.3))` |
| mengetuk | `berdiri_di(n, p, .55); sikap(n, 'mengetuk', t, pintu=p, ketukan=(.4, .7, 1.0))` |
| memegang hp | `sikap(n, 'memegang hp', t, hp=h, kursi=k)`; menelepon: `gaya='telepon'` |
| mundur takut | `sikap(n, 'mundur takut', t, dari=(0, 1), ke=(0, 2.5))` |
| lainnya | berlutut, meringkuk, duduk lantai, gemetar, menutup mulut, `menunjuk` (`titik=`), `tidur` (`kasur=`, `miring=55`) |

- `tatap(n, (x, y, z), q)`: kepala dan badan menoleh ke titik, di atas sikap apa pun. Juga `tatap(n, (derajat kiri, derajat bawah), q)`.
- Tangan bebas masih bisa ditimpa sesudahnya dengan `n.letak` / `n.pegang` (lihat tangan.py), didahului `bpy.context.view_layer.update()`.
- Sebelum kembali ke `n.diam()` atau `n.langkah()`: `lepas(n)`. Ke-44 gerakan lama tetap ada, lihat GERAK.md.

## Ekspresi: `wajah(n, 'nama', kuat, t)`
biasa, senyum, kaget, takut, cemas, marah, sedih, kosong; tambahan teriak, tertawa, menangis, jijik, tidur.
- Perpindahan: `wajah(n, 'cemas', 1, t, lanjut=('kaget', q))`. Dengan `t`, mata berkedip sendiri.
- Mulut dari suara: `wajah(n, 'takut', .7, t, bicara=buka)`; gerak mulut umum: `bicara=True`.

## Ruangan (ruang.py)
| Ruangan | Contoh |
|---|---|
| Ruang tamu | `R = ruang_tamu(seed=7, warna='hijau muda', lantai='tegel')` |
| Kamar | `R = kamar(seed=3, hari='gelap', dinding='papan')` |
| Dapur | `R = dapur(seed=4, lampu='neon')` |
| Teras | `R = teras(seed=2, hari='malam')`; halaman dan pagar di y negatif |
| Lorong | `R = lorong(seed=5, lebar=1.5, panjang=8)` |
| Dari nol | `R = Ruang(3.6, 4.2, 2.7, dinding='setengah', lantai='ubin', pintu=[dict(di='belakang', pos=-1, gaya='tua')], jendela=[dict(di='kiri', pos=2, gaya='kaca')], lampu='bohlam')` |

- Koordinat: x dari -lebar/2 sampai lebar/2, y dari 0 (`'depan'`, sisi kamera) sampai panjang (`'belakang'`). `pos` = x untuk depan/belakang, y untuk kiri/kanan.
- Dinding: cat, papan, setengah, anyaman, ubin, dua warna. Lantai: ubin, keramik, tegel, papan, parket, semen, tanah. Plafon: polos, papan, anyaman, None. Hari: malam, gelap, sore, siang.
- `tanpa=('depan', 'plafon')` membuka sisi untuk kamera. `isi=False` = kosong.
- `R.pintu[0]`, `R.jendela[0]`, `R.lampu[0]`, `R.isi['meja']`, `R.nyala(kedip(t))`.
- `R.taruh('lemari', 'kanan', 2.2, gaya='kaca')`: punggung menempel dinding. Tanpa angka = cari tempat kosong. Hasil `None` berarti tidak muat atau menutup pintu.
- Di balik pintu ada ruang gelap supaya langit tidak terlihat. Kalau di sana ada ruangan lain: `dict(di=..., gelap=False)`.

## Batasan
- Sarung, gamis, dan gaun menggembung saat jongkok: bingkai dari pinggang ke atas.
- Tokoh yang tidur sebaiknya tanpa sepatu; solnya masuk kasur beberapa cm.
- Pantat menekan dudukan keras sampai 2 cm (sama dengan duduk_tepi). Jok, dudukan plastik, kasur, dan bantal kasur ditandai `tempel`, jadi dilewati cek_tembus.py.
- `cek_tembus.py` bisa melaporkan `lowerarm x celana (badan sendiri)` saat tangan di paha pada baju longgar; lihat gambarnya dulu.
- Uji ulang setelah mengubah perlengkapan: `python3 blender3d/uji_perlengkapan.py benda` dan `... ruang 10`.
