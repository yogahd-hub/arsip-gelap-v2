# Jangan Dihitung (Part 3)

- **Premis:** Tari mengumpulkan semua anak di kelas dan mencurigai Danu. Sepanjang gelap ia memegang tangan Danu. Waktu lampu menyala, Danu ada di pojok lain. Rahasia dan ending ada di `jangan-dihitung-peta-seri.md`; jangan dibocorkan di caption atau sampul.
- **Mood:** horor
- **Gaya suara:** narator wanita muda, Tari menceritakan pengalamannya sendiri ke teman; suara penuh, jelas, tidak berbisik, tempo sedang. Suara Google TTS: Achernar. Tanpa efek. `vo_style` sama dengan `ibu_pulang1`, umur diganti 24
- **Aturan rekaman:** seluruh narasi direkam SATU kali utuh (tanpa `vo_bagian`), nada sekitar 200 Hz (selisih paling jauh 5%), laju 2,2-2,5 kata per detik, 10 rekaman
- **Suara tokoh:**
  - TARI: suara narator yang sama (Achernar), hanya untuk kalimat berlabel
  - TARI BISIK: suara narator yang sama, berbisik tegang
  - LALA: anak perempuan, 10 tahun, ceria, manis, dan sopan. Tetap ceria walaupun sedang menakutkan. Suara Google TTS: Zephyr, nada dinaikkan. Tanpa efek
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
- **Yang baru di part ini:** Kelas malam hari dengan tikar, dan lengan panjang yang bisa ditelusuri dari pergelangan sampai bahu.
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
- **Judul sampul:** TERUS DARI TADI / AKU PEGANG / TANGAN SIAPA?
- **Gambar sampul:** MEDIUM: Tari duduk di lantai kelas memandangi tangan pucat berjari panjang yang menggenggam tangannya, lengannya memanjang ke dalam gelap
- **Watermark:** "Jangan Dihitung", "Part 3", dan "Arsip Gelap" sepanjang video

| Adegan | Narasi | Yang terlihat | Jeda | Efek |
| :--- | :--- | :--- | :--- | :--- |
| s01 | Malam itu, semua muridku kukumpulin di kelas. | ① [A] WIDE: malam, bangku didorong ke pinggir, lima anak duduk di tikar di tengah kelas, Tari berdiri di pintu | akhir=0.6 | none · musik redup |
| s02 | Namaku Tari. Salah satu muridku bukan anak, dan aku belum tahu yang mana. | ① [A] CLOSE-UP: wajah Tari dari samping, matanya bergeser dari satu anak ke anak lain ② [@belum] MEDIUM: lima anak di tikar balas memandang Tari | anak=0.4 · akhir=0.5 | none · musik redup |
| s03 | Ke orang tuanya, kubilang kemah sekolah. Pintu kukunci, jendela kuganjal meja. | ① [A] DARI ATAS: tangan Tari memutar kunci pintu kelas ② [@kukunci] WIDE: Tari mendorong meja sampai menempel ke bawah jendela | sekolah=0.3 · akhir=0.5 | none · musik normal |
| s04 | Nia, Wahyu, Putri, Danu, Lala. Kusuruh baring berjajar, biar kelihatan semua. | ① [A] MEDIUM: Tari menyelimuti Nia dan Wahyu yang berbaring di tikar ② [@berjajar] DARI ATAS: lima anak berbaring berjajar di tikar, Danu paling ujung | Lala=0.4 · akhir=0.5 | none · musik normal |
| s05 | Aku paling curiga sama Danu. Dari tadi dia melek terus. | ① [A] CLOSE-UP: mata Danu terbuka lebar, memandang ke arah meja guru, bukan ke Tari | Danu=0.4 · akhir=0.6 | none · musik redup |
| s06 | [LALA] "Ibu tidur aja. Biar aku yang jagain." Dia narik-narik lengan bajunya. | ① [A] MEDIUM: Lala duduk di tikar, berbicara ke Tari sambil tersenyum, mulutnya mengikuti suara ② [@Dia] CLOSE-UP: tangan Lala menarik ujung lengan seragamnya yang sekarang hanya sampai siku | jagain=0.4 · akhir=0.6 | none · musik redup |
| s07 | Kusuruh dia tidur. Terus aku duduk di sebelah Danu, kupegang tangannya. | ① [A] WIDE: Tari duduk bersandar di tembok di samping Danu ② [@sebelah] CLOSE-UP: tangan Tari menggenggam tangan kecil Danu di atas tikar | tidur=0.3 · akhir=0.5 | none · musik redup |
| s08 | Aku yakin banget dia orangnya. Kalau dia ke mana-mana, aku pasti tahu. | ① [A] MEDIUM: Tari bersandar, kelopak matanya mulai berat, tangannya tetap menggenggam | akhir=0.7 | none · musik redup |
| s09 | Jam sepuluh, lampunya mati. Terus ada yang ngetuk. | ① [A] WIDE: lampu kelas berkedip lalu padam, tinggal cahaya bulan biru dari jendela ② [@Terus] CLOSE-UP: wajah Tari tersentak, matanya mencari di dalam gelap | mati=0.8 · akhir=1.2 | ketukan bambu 4x @ngetuk · musik hening |
| s10 | Kali ini bunyinya bukan dari hutan. Dari papan tulis. | ① [A] MEDIUM: papan tulis gelap diterangi cahaya bulan ② [@hutan] CLOSE-UP: kuku panjang mengetuk papan tulis, pelan | hutan=0.6 · akhir=1.0 | hit @papan · musik hening |
| s11 | Empat ketukan. Habis itu sunyi lagi. | ① [A] DARI BAWAH: Tari menahan napas, matanya ke papan tulis yang sekarang kosong | ketukan=0.6 · akhir=1.0 | none · musik hening |
| s12 | [TARI BISIK] "Danu, jangan lepasin tangan Ibu." Dia nggak jawab. Tapi tangannya ngegenggam balik. | ① [A] MEDIUM: Tari berbisik tanpa menoleh, matanya tetap ke depan, mulutnya mengikuti suara ② [@Tapi] CLOSE-UP: di dalam gelap, jari-jari itu menutup pelan di punggung tangan Tari | jawab=0.5 · akhir=0.8 | none · musik hening |
| s13 | Kenceng banget. Jarinya kok panjang, ya. | ① [A] DARI ATAS: bayangan jari yang melingkari pergelangan Tari sampai bertemu ujungnya | banget=0.7 · akhir=1.1 | none · musik hening |
| s14 | Lampunya nyala. Danu ada di pojok kelas, jauh dari aku, lagi nangis. | ① [A] WIDE: lampu menyala, Danu meringkuk memeluk lutut di pojok seberang ② [@jauh] MEDIUM: wajah Tari membeku memandang Danu | nyala=0.6 · akhir=1.2 | hit @Danu · musik hening |
| s15 | Terus dari tadi, yang kupegang tangan siapa? | ① [A] CLOSE-UP: tangan Tari digenggam tangan pucat berjari panjang | tadi=0.5 · akhir=1.3 | none · musik hening |
| s16 | Kuikutin pelan-pelan. Pergelangannya. Sikunya. Terus lengannya, nggak habis-habis. | ① [A] MEDIUM: kamera mengikuti lengan pucat itu di atas tikar, melewati Putri yang tidur ② [@Terus] DARI ATAS: lengan itu berkelok melintasi lantai kelas sampai ke depan | pelan-pelan=0.4 · Sikunya=0.5 · akhir=1.0 | rumble @lengannya · musik hening |
| s17 | Di ujungnya ada Lala. Dia duduk di meja guru, senyum. | ① [A] CLOSE-UP: lengan panjang itu masuk ke lengan seragam SD yang kependekan ② [@duduk] WIDE: Lala duduk di atas meja guru dengan kaki berayun, tersenyum ke Tari | Lala=0.8 · akhir=1.1 | hit @Lala · musik hening |
| s18 | [LALA] "Kan Ibu yang mulai ngitung duluan." | ① [A] MEDIUM: Lala berbicara dengan riang ke Tari, mulutnya mengikuti suara, lengannya ditarik pulang pelan-pelan | akhir=1.2 | none · musik hening |
| s19 | Aku nengok ke tikar. Wahyu ada, Putri ada. Nia sudah nggak ada. | ① [A] DARI ATAS: Wahyu dan Putri terbangun di tikar, selimut Nia kempis kosong ② [@Putri] CLOSE-UP: tangan Tari menekan selimut Nia yang kosong | tikar=0.3 · akhir=0.8 | none · musik hening |
| s20 | Kalian jadi aku, pilih mana? Lari ke rumah Pak Karso, atau sembunyi di gudang sekolah? | ① [A] MEDIUM: pintu kelas terbuka ke halaman gelap, lampu rumah Pak Karso menyala di kejauhan, tepat di tengah ② [@sembunyi] CLOSE-UP: pintu gudang kecil di samping lemari kelas, gagangnya di tengah | mana=0.4 · akhir=0.6 | none · musik hening |

**Layar pilihan** (gambar freeze dengan efek detik)
- A: "LARI KE RUMAH / PAK KARSO", menyala di kata "Lari"
- B: "SEMBUNYI / DI GUDANG", menyala di kata "sembunyi"
- Kartu akhir: "TULIS A ATAU B DI KOMENTAR". Jangan menulis "suara terbanyak" atau "PILIHAN KALIAN"
- Lanjut: Part 4

**Caption:** Lampunya nyala, dan Danu ada di pojok lain. A lari ke rumah Pak Karso, atau B sembunyi di gudang? (Cerita fiksi)
**Hashtag:** #ArsipGelap #ceritahoror #wewegombel #animasi3d
