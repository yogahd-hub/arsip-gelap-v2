# Perlengkapan adegan 3D

Benda, tokoh, hantu, sikap, ekspresi, dan tempat tinggal dipanggil. Tempat, wajah, dan baju wajib baru di tiap CERITA atau SERI baru: ganti `seed`, ukuran, warna, bahan, dan gaya.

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

## Tokoh segala usia (orang.py)
Di chat, sebelum menulis adegan (butuh MPFB, diunduh otomatis; render cukup `tokoh.blend` + `tokoh.json`):
```
python3 blender3d/orang.py blender3d/<set> rara="anak SD perempuan" pakde="kakek:72" sinta="pemudi:23:7" mbak="kuntilanak"
```
Bentuknya `nama="jenis"`, `"jenis:umur"`, `"jenis:umur:seed"`, atau `"jenis@ras"`. Tanpa seed, wajah dan baju ditentukan nama folder set + nama tokoh, jadi set baru = wajah baru. Untuk part lanjutan jangan dibuat ulang: salin `tokoh.blend` dan `tokoh.json` part sebelumnya, dan pakai `seed` tempat yang sama. `python3 blender3d/orang.py daftar` = semua jenis.
```python
from orang import orang, bertongkat
n = orang('rara', (0, 2, 0))          # pengganti Manusia(TB, ...): warna, pola, tinggi badan sudah terpasang; n.umur, n.tinggi
```
Jenis: balita laki-laki, balita perempuan, anak laki-laki, anak perempuan, anak SD laki-laki, anak SD perempuan, anak SD berkerudung, pramuka laki-laki, pramuka perempuan, anak ngaji laki-laki, anak ngaji perempuan, siswa SMP, siswi SMP, siswa SMA, siswi SMA, siswi SMA berkerudung, remaja laki-laki, remaja perempuan, pemuda, pemudi, pemudi berkerudung, karyawan, karyawati, bapak, bapak sarung, ibu, ibu daster, ibu berkerudung, kakek, kakek sarung, nenek, nenek berkerudung, ustaz, ustazah, santri, santriwati, guru laki-laki, guru perempuan, dokter laki-laki, dokter perempuan, perawat laki-laki, perawat perempuan, satpam, hansip, montir, tukang, pengemudi, pedagang laki-laki, pedagang perempuan, petani laki-laki, petani perempuan, nelayan, pendaki laki-laki, pendaki perempuan.
Usia 60 ke atas otomatis sedikit bungkuk (`tua=False` mematikan). Tongkat: `tk = tongkat(); bertongkat(n, tk, t)` setelah `sikap`.

## Hantu (hantu.py)
```python
from hantu import hantu, Pocong_, HantuSeprai, Banaspati
k = hantu('mbak', (0, 4, 0)); sikap(k, 'melayang', t, gaya='meraih'); wajah(k, 'marah', 1); k.rambut(t, .5)
p = Pocong_((1, 3, 0), mata='merah'); p.update(t, lompat=[.6, 1.3, 2.0], dari=(1, 5), ke=(1, 2))
h = HantuSeprai((0, 4, 0)); h.update(t); b = Banaspati((0, 4, 1.6)); b.update(t, p=(x, y, z))
```
`k.rambut(...)` wajib tiap frame: kuku, gaun, topi, tulang, dan bulu ikut digerakkan di sana.
- Indonesia: kuntilanak, kuntilanak merah, sundel bolong, suster ngesot, wewe gombel, tuyul, arwah anak perempuan, arwah anak laki-laki, nenek gentayangan, noni belanda, tentara tanpa kepala, kuyang, genderuwo, buto ijo, leak, hantu air, jerangkong, pocong, banaspati.
- Luar negeri: vampir, zombie laki-laki, zombie perempuan, jiangshi, yurei, la llorona, banshee, penyihir, mumi, pengantin hantu, manusia serigala, badut, orang-orangan sawah, kepala labu, malaikat maut, wendigo, bayangan, hantu seprai.
- Sikap tambahan (semua tokoh juga bisa, asal hantu.py diimpor): `melayang` (`tinggi=.28`, `gaya='gantung'|'meraih'`), `merangkak` (`dari=, ke=, cepat=2`), `ngesot` (`dari=, ke=`), `zombie` (dengan `ke=` berjalan), `tangan ke depan` (`lompat=[detik mendarat]`), `menerkam`.
- Warga biasa berubah jadi hantu: `hantu('sinta', jenis='zombie perempuan')`.
- Riasan lepas: `mata(n, 'putih'|'hitam'|'nyala', warna, kuat)`, `cekung(n)`, `urat(n)`, `kuku(n)`, `darah(n)`, `poni(n)`, `gaun(n)`, `taring(n)`, `bolong(n)`, `bulu(n)`, `tulang(n)`, `jubah(n)`.
- Poni menutup sisi kiri tubuhnya; bidik dari sisi kanan tubuhnya supaya wajah terlihat.

## Tempat (tempat.py)
```python
from tempat import *
R = kelas(seed=4, hari='malam', tanpa=('depan',)); c = Cam(R.kamera[2]); c.at(*R.kamera[:2])
L = makam(seed=2, hari='malam'); L.angin(t); L.nyala(kedip(t)); L.taruh('batu', 1, 3); L.isi['pohon']
```
- Dalam (hasilnya `Ruang`): kamar_mandi, kos, gudang, kelas (`R.siswa` = kursi), mushola (`R.saf`), warung, kamar_pasien, lorong_rumah_sakit, kantor, rumah_kosong.
- Luar (hasilnya `Luar`): jalan_kampung (`pos=True` pos ronda), gang, jalan_raya (`lingkungan='kota'|'hutan'|'kampung'`, `basah=`, `mobil=`), makam, sawah (`padi='hijau'|'kuning'|'muda'`), hutan, belakang_rumah, halaman_sekolah (`tulisan=`), sungai (`jembatan=`), pantai.
- `hari`: malam, gelap, sore, siang. `R.kamera` / `L.kamera` = (posisi, sasaran, lensa) untuk memulai.
- Di luar ruangan kamera melihat ke +y; tokoh paling aman di x = `L.jalur(y)`, y 2 sampai 6. `L.angin(t)` juga menggerakkan air sungai dan laut.

## Benda tambahan (properti.py, `from properti import *`)
Semua juga bisa lewat `R.taruh('tv', 'kiri', 2)` dan `L.taruh('motor', 1, 3)`.
- Rumah: tv (datar, tabung), kulkas, kipas, komputer, radio, mesin_cuci, cermin, sapu, tangga, kardus, karung, toples, tempat_sampah, koper, payung, senter, tongkat, tas, bola, boneka, jemuran.
- Kamar mandi: kloset (jongkok, duduk), bak_mandi, wastafel, handuk. Sekolah/ibadah: papan_tulis (`tulisan=`), buku, sajadah, mimbar, beduk, kentongan. Rumah sakit/warung: infus, kursi_roda, etalase, gerobak.
- Jalan: sepeda, motor, mobil, lampu_jalan (tiang, kampung), tiang_listrik, kabel(a, b), papan_nama, gapura, pos_ronda, rumah_luar, tiang_bendera, drum. Alam: nisan (batu, kayu, keramik; `nama=`), sumur, gubuk, batu.
- `salin(benda, x, y, putar=, skala=)` = salinan ringan untuk pohon, nisan, atau rumah yang banyak.

## Batasan
- Sarung, gamis, dan gaun menggembung saat jongkok: bingkai dari pinggang ke atas.
- Tokoh yang tidur sebaiknya tanpa sepatu; solnya masuk kasur beberapa cm.
- Pantat menekan dudukan keras sampai 2 cm (sama dengan duduk_tepi). Jok, dudukan plastik, kasur, dan bantal kasur ditandai `tempel`, jadi dilewati cek_tembus.py.
- `cek_tembus.py` bisa melaporkan `lowerarm x celana (badan sendiri)` saat tangan di paha pada baju longgar; lihat gambarnya dulu.
- Uji ulang setelah mengubah perlengkapan: `python3 blender3d/uji_perlengkapan.py benda` `... ruang 10`, dan `... tempat 6`.
- Gaun hantu dan jubah dibuat untuk berdiri, berjalan, dan melayang; duduk atau jongkok kurang rapi.
- `cek_tembus.py` pada sikap ngesot melaporkan ujung jari masuk lantai sampai 3 cm; tidak terlihat di gambar.
