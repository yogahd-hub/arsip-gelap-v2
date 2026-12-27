# Jangan Dihitung (Part 5, tamat)

- **Premis:** Tari dan Pak Karso masuk hutan dan memanggil nama anak-anak. Di pinggir hutan Tari harus menghitung sampai pas, tapi yang keluar ada enam. Pak Karso akhirnya menjemput Lala. Rahasia dan ending ada di `jangan-dihitung-peta-seri.md`; jangan dibocorkan di caption atau sampul.
- **Mood:** horor
- **Gaya suara:** narator wanita muda, Tari menceritakan pengalamannya sendiri ke teman; suara penuh, jelas, tidak berbisik, tempo sedang. Suara Google TTS: Achernar. Tanpa efek. `vo_style` sama dengan `ibu_pulang1`, umur diganti 24
- **Aturan rekaman:** seluruh narasi direkam SATU kali utuh (tanpa `vo_bagian`), nada sekitar 200 Hz (selisih paling jauh 5%), laju 2,2-2,5 kata per detik, 10 rekaman
- **Suara tokoh:**
  - TARI: suara narator yang sama (Achernar), hanya untuk kalimat berlabel
  - PAK KARSO: pria, 62 tahun, Jawa, suara berat, pelan, dan lelah. Suara Google TTS: Algenib. Tanpa efek
  - GILANG: anak laki-laki, 8 tahun, polos dan manja. Suara Google TTS: Leda, nada dinaikkan. Tanpa efek
  - LALA: anak perempuan, 10 tahun, ceria, manis, dan sopan. Tetap ceria walaupun sedang menakutkan. Suara Google TTS: Zephyr, nada dinaikkan. Tanpa efek
  - DANU: anak laki-laki, 10 tahun, pelan dan serius, jarang bicara. Suara Google TTS: Leda. Tanpa efek
- **Tokoh** (sama persis di semua part; dibuat sekali di Part 1 lalu `tokoh.blend` yang sama dipakai terus):
  - Tari: wanita, 24 tahun, Jawa, badan sedang, wajah oval, rambut hitam sebahu diikat setengah, kemeja biru muda lengan panjang yang pas sampai pergelangan, rok panjang hitam, sepatu pantofel hitam
  - Pak Karso: pria, 62 tahun, badan kurus agak bungkuk, rambut putih pendek, kumis tipis, kemeja cokelat pudar, celana kain hitam, sandal
  - Gilang: anak laki-laki, 8 tahun, rambut cepak, seragam SD (kemeja putih, celana merah), sandal biru
  - Nia: anak perempuan, 8 tahun, rambut bob, seragam SD (kemeja putih, rok merah)
  - Wahyu: anak laki-laki, 9 tahun, badan gemuk, seragam SD
  - Putri: anak perempuan, 9 tahun, rambut dikuncir kuda, seragam SD
  - Danu: anak laki-laki, 10 tahun, badan kurus, rambut agak panjang menutupi dahi, seragam SD
  - Lala: anak perempuan, 10 tahun, rambut dikepang dua, seragam SD yang warnanya sedikit lebih kusam. **Lengan seragamnya kependekan, dan makin pendek di tiap part:** Part 1 di atas pergelangan, Part 2 setengah lengan bawah, Part 3 di siku, Part 5 di bahu
  - Ibu Gilang: wanita, 34 tahun, daster cokelat, rambut digelung. Tidak berbicara
  - **Wewe gombel (wujud asli, Part 4 s14 dan Part 5 s15):** sangat tinggi, tua, rambut putih panjang awut-awutan, kebaya dan kain lurik lusuh yang menutup seluruh badan, kulit pucat, dua lengan yang sangat panjang sampai menyentuh lantai, kuku panjang. Harus langsung dikenali
- **Tempat** (ambil dari aset, seed dan warnanya tetap sama di semua part):
  - A: kelas tunggal sekolah desa, dinding dua warna, papan tulis, meja guru, enam bangku murid, jendela kaca menghadap halaman, lampu neon
  - B: halaman sekolah, teras kelas, gerbang kecil, hutan bambu tinggi tepat di belakangnya
  - C: kamar Tari di samping sekolah, satu kasur, satu jendela bergorden menghadap halaman B
  - D: dalam hutan bambu, jalan setapak sempit
  - E: jemuran di samping rumah Gilang (sudut kecil, hanya Part 2)
  - F: rumah Pak Karso, satu ruangan berdinding papan, satu meja, satu lampu teplok, foto di dinding (hanya Part 4)
- **Yang baru di part ini:** Rumpun bambu tempat anak-anak disimpan, Lala yang berubah jadi wewe gombel, dan Tari kedua di shot terakhir.
- **Aturan cerita di gambar (paling penting, karena penonton pasti ikut menghitung):**
  - Jumlah anak yang terlihat harus benar di setiap shot kelas. Part 1: enam. Part 2: lima (tanpa Gilang). Part 3: lima, lalu setelah lampu menyala tanpa Nia. Part 5 s05, s19-s22: lima (tanpa Lala). Part 5 s12: enam
  - Shot yang memuat semua anak cukup yang tertulis. Shot lain dibingkai pada 1-3 orang supaya render ringan
  - Lengan seragam Lala yang kependekan harus terbaca di tiap part, tapi jangan disorot sebelum Part 3
  - Lengan panjang: satu lengan mulus tanpa sambungan atau siku tambahan yang aneh, kulit pucat, jari panjang. Tidak boleh menembus lantai, tikar, atau bangku
  - Anak-anak TIDAK terluka. Tanpa darah, tanpa luka, tanpa adegan menyakiti. Mereka hanya digandeng, hilang, lalu ditemukan utuh
  - Bunyi khas "ketukan bambu": kayu bambu kosong diketuk, satu ketukan tiap 0,5 detik kecuali naskah meminta lebih pelan. Dibuat sekali di Part 1 lalu berkasnya dipakai di semua part. Jumlah ketukan HARUS sama dengan angka di kolom Efek
- **Aturan gambar:**
  - Remang, agak pudar, bayangan biru kehijauan, lampu kuning kecil. Jangan memakai `"nada": "hangat"`. Wajah, tangan, dan hantunya tetap terbaca di HP
  - Narasi adalah suara di atas gambar. Mulut Tari DIAM saat narasi dan hanya bergerak di kalimat berlabel `[TARI]`. Pakai `"narator_tokoh": "TARI"`; `"mulut": true` hanya di shot yang ada dialognya
  - Tidak ada tokoh yang menatap kamera. Arah pandang ditulis di tiap shot
  - Satu shot paling lama 4 detik, dan selalu ada satu gerakan yang terlihat
  - Kaki, lutut, dan betis tidak boleh menembus perabot. Duduk di kursi memakai `duduk_tepi` atau `sikap(n, 'duduk', kursi=)`
  - Bergegas memakai `walk` yang dipercepat, bukan `run-stealth` atau `jog`
  - Aset: `orang.py` untuk tokoh, `tempat.py` (`kelas`, `halaman_sekolah`, `hutan(jenis='bambu')`), `ruang.py` (`kamar`), `perabot.py`, `properti.py`, `hantu.py` (wewe gombel). Tanpa aset bergaya kartun
  - Ukuran file akhir di bawah 100 MB
- **Judul sampul:** YANG KELUAR / KOK ADA / ENAM?
- **Gambar sampul:** WIDE: Tari menghadap barisan anak di pinggir hutan bambu, anak paling ujung menggandeng tangannya, di belakang mereka bayangan tinggi berlengan panjang
- **Watermark:** "Jangan Dihitung", "Part 5", dan "Arsip Gelap" sepanjang video

| Adegan | Narasi | Yang terlihat | Jeda | Efek |
| :--- | :--- | :--- | :--- | :--- |
| s01 | Aku masuk ke hutan bambu. Pak Karso ikut. | ① [D] WIDE: Tari membawa senter dan Pak Karso membawa lampu teplok, berjalan di antara bambu tinggi | bambu=0.4 · akhir=0.6 | none · musik redup |
| s02 | Namaku Tari. Lima muridku hilang, dan cuma kami berdua yang masih ingat. | ① [D] CLOSE-UP: wajah Tari dari samping, matanya mencari di sela bambu ② [@cuma] DARI BALIK BAHU: dari belakang Pak Karso, Tari di depannya menoleh sebentar kepadanya | akhir=0.4 | none · musik redup |
| s03 | Dia cuma nyimpen anak yang nggak dicari. Jadi kucari. Kupanggil namanya satu-satu. | ① [D] MEDIUM: Tari mengangkat senter tinggi-tinggi sambil terus berjalan ② [@kucari] CLOSE-UP: tangan Tari menggenggam sandal biru Gilang | dicari=0.4 · akhir=0.4 | none · musik redup |
| s04 | [TARI] "Gilang! Nia! Wahyu! Putri! Danu!" Di kakiku, ada sandal biru sebelah kanan. | ① [D] MEDIUM: Tari berteriak ke arah hutan, mulutnya mengikuti suara ② [@kakiku] DARI ATAS: sandal biru kecil di tanah, pasangan dari yang ia pegang | Danu=0.9 · akhir=0.7 | none · musik hening |
| s05 | Mereka ada di situ. Duduk berjajar di tengah bambu, kayak lagi di kelas. | ① [D] WIDE: cahaya senter mengenai lima anak yang duduk rapi berjajar di tanah ② [@tengah] CLOSE-UP: wajah Gilang, matanya terbuka tapi kosong | situ=0.6 · akhir=0.9 | none · musik hening |
| s06 | Tiap kusebut namanya, dia kedip, terus berdiri. [GILANG] "Bu Guru kok lama jemputnya?" | ① [D] MEDIUM: Tari berlutut di depan Nia dan Putri, mereka berkedip lalu berdiri ② [@Guru] CLOSE-UP: Gilang berbicara dengan polos ke Tari, mulutnya mengikuti suara | berdiri=0.4 · akhir=0.6 | none · musik normal |
| s07 | Kami jalan gandengan. Dari belakang, ketukannya mulai lagi. | ① [D] WIDE: Tari di depan, anak-anak bergandengan di belakangnya, Pak Karso paling belakang ② [@belakang] DARI BAWAH: di antara pucuk bambu, bayangan tinggi bergerak mengikuti mereka | gandengan=0.5 · akhir=0.8 | ketukan bambu 5x @ketukannya · musik hening |
| s08 | [PAK KARSO] "Hitung mereka keluar, Bu. Harus pas lima." | ① [D] CLOSE-UP: Pak Karso berbicara ke Tari, matanya ke bambu di belakang, mulutnya mengikuti suara | Bu=0.4 · akhir=0.6 | none · musik redup |
| s09 | Kalau lebih, yang keluar bukan cuma anak-anak. | ① [B] WIDE: pinggir hutan dari arah sekolah, celah gelap di antara bambu | lebih=0.4 · akhir=0.7 | none · musik hening |
| s10 | Kusentuh kepalanya satu-satu. Satu. Dua. Tiga. Empat. Lima. | ① [B] MEDIUM: tangan Tari menyentuh kepala Gilang, Nia, dan Wahyu yang keluar dari hutan ② [@Dua] CLOSE-UP: tangannya menyentuh kepala Putri, lalu Danu | satu-satu=0.4 · akhir=0.9 | none · musik hening |
| s11 | Terus ada satu lagi yang keluar. | ① [B] DARI BAWAH: sepasang kaki kecil bersepatu hitam melangkah keluar dari gelap | akhir=1.0 | hit @satu · musik hening |
| s12 | [LALA] "Enam, Bu." Dia megang tanganku. Lengan bajunya makin pendek. | ① [B] MEDIUM: Lala tersenyum mendongak ke Tari, mulutnya mengikuti suara ② [@megang] CLOSE-UP: jari Lala menggenggam tangan Tari, lengan seragamnya tinggal di bahu | Bu=0.8 · akhir=0.9 | none · musik hening |
| s13 | Pak Karso maju. Dia berlutut di depan Lala. | ① [B] WIDE: Pak Karso meletakkan lampunya di tanah lalu berlutut di depan Lala | maju=0.4 · akhir=0.7 | none · musik redup |
| s14 | Dua puluh tahun, dia cuma berani lihat dari jauh. [PAK KARSO] "Bapak jemput kamu, Nak." | ① [B] CLOSE-UP: wajah Pak Karso basah, memandang Lala ② [@Bapak] DARI BALIK BAHU: dari belakang Lala, Pak Karso membuka kedua tangannya, mulutnya mengikuti suara | jauh=0.7 · akhir=1.0 | none · musik redup |
| s15 | Senyumnya hilang. Badannya naik, naik terus, sampai setinggi bambu. | ① [B] CLOSE-UP: senyum Lala memudar, rambutnya memutih dari akar ② [@Badannya] DARI BAWAH: sosok itu memanjang jadi wewe gombel, menjulang di atas Pak Karso | hilang=0.7 · akhir=0.9 | rumble @Badannya · musik hening |
| s16 | Tangannya ngelilingin Pak Karso, tiga kali. Pak Karso malah meluk balik. | ① [B] MEDIUM: lengan panjang melingkari badan Pak Karso berkali-kali ② [@tiga] CLOSE-UP: Pak Karso memejamkan mata dan memeluk sosok itu, wajahnya tenang | kali=0.6 · akhir=0.9 | none · musik hening |
| s17 | Bambunya nutup. Dua-duanya hilang. Tinggal lampunya, masih nyala. | ① [B] WIDE: batang-batang bambu merapat menelan keduanya, daun beterbangan, anak-anak memeluk Tari ② [@Tinggal] DARI ATAS: lampu teplok menyala sendirian di tanah | nutup=0.5 · hilang=0.8 · akhir=1.2 | hit @nutup · musik hening |
| s18 | Paginya, semua ibu sudah ingat. Ibunya Gilang nungguin di gerbang, nggak mau pulang. | ① [B] MEDIUM: pagi, ibu Gilang memeluk Gilang yang berseragam di gerbang sekolah ② [@nungguin] WIDE: anak-anak berjalan masuk ke sekolah, ibu itu tetap berdiri di gerbang | ingat=0.4 · akhir=0.5 | none · musik normal |
| s19 | Kubuka daftar absen. Namanya lima. Angkanya juga lima. | ① [A] CLOSE-UP: buku absen dengan lima nama dan tulisan "Jumlah murid: 5" | absen=0.3 · akhir=0.5 | none · musik normal |
| s20 | Kuhitung anaknya, pelan-pelan. Lima. Akhirnya pas. | ① [A] WIDE: lima anak duduk di bangkunya, terang dan jelas, Tari di depan kelas ② [@pelan-pelan] MEDIUM: Tari tersenyum lega, menutup buku absen | Lima=0.6 · akhir=0.9 | none · musik normal |
| s21 | Terus Danu ngangkat tangan. Mukanya bingung. | ① [A] CLOSE-UP: Danu mengangkat tangan, matanya melewati Tari, ke arah belakangnya | akhir=0.9 | none · musik hening |
| s22 | [DANU] "Bu, kok gurunya ada dua?" | ① [A] MEDIUM: Danu bertanya dengan bingung, mulutnya mengikuti suara ② [setelah kata terakhir, selama jeda akhir] WIDE: dari bangku anak-anak, Tari berdiri di depan kelas, dan di belakangnya, di samping papan tulis, ada Tari kedua yang tersenyum, lengan bajunya kependekan | akhir=3.4 | ketukan bambu 1x @dua · musik hening |

**Layar pilihan:** tidak ada.
**Kartu akhir:** "TAMAT", 3 detik

**Caption:** Sekarang hitungannya harus pas. Part terakhir Jangan Dihitung. Kalian hitung juga sampai selesai, ya. (Cerita fiksi)
**Hashtag:** #ArsipGelap #ceritahoror #wewegombel #animasi3d
