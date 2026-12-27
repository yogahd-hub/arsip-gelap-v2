# Jangan Dihitung (Part 4)

- **Premis:** Tari lari membawa tiga anak ke rumah Pak Karso, satu per satu tetap diambil. Pak Karso mengaku Lala itu wajah anaknya yang hilang dua puluh tahun lalu, dan yang memakainya wewe gombel. Rahasia dan ending ada di `jangan-dihitung-peta-seri.md`; jangan dibocorkan di caption atau sampul.
- **Mood:** horor
- **Gaya suara:** narator wanita muda, Tari menceritakan pengalamannya sendiri ke teman; suara penuh, jelas, tidak berbisik, tempo sedang. Suara Google TTS: Achernar. Tanpa efek. `vo_style` sama dengan `ibu_pulang1`, umur diganti 24
- **Aturan rekaman:** seluruh narasi direkam SATU kali utuh (tanpa `vo_bagian`), nada sekitar 200 Hz (selisih paling jauh 5%), laju 2,2-2,5 kata per detik, 10 rekaman
- **Suara tokoh:**
  - TARI: suara narator yang sama (Achernar), hanya untuk kalimat berlabel
  - PAK KARSO: pria, 62 tahun, Jawa, suara berat, pelan, dan lelah. Suara Google TTS: Algenib. Tanpa efek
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
- **Yang baru di part ini:** Rumah Pak Karso (satu ruangan, lampu teplok), foto lama Lala, dan wujud asli wewe gombel.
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
- **Judul sampul:** SIAPA YANG / PAKAI MUKA / LALA?
- **Gambar sampul:** WIDE: wewe gombel berambut putih membungkuk masuk lewat pintu rumah, kedua lengannya menyentuh lantai, Tari memeluk Danu di depannya
- **Watermark:** "Jangan Dihitung", "Part 4", dan "Arsip Gelap" sepanjang video

| Adegan | Narasi | Yang terlihat | Jeda | Efek |
| :--- | :--- | :--- | :--- | :--- |
| s01 | Aku lari bawa tiga anak. Sampainya cuma dua. | ① [B] WIDE: Tari dan tiga anak bergandengan melintasi halaman gelap, terlihat dari depan (`walk` dipercepat) | anak=0.5 · akhir=0.8 | none · musik hening |
| s02 | Namaku Tari. Ketua kelasku bukan anak, dan tangannya bisa sampai ke mana aja. | ① [B] MEDIUM: Tari menoleh ke belakang sambil terus berjalan ② [@tangannya] CLOSE-UP: di pintu kelas yang jauh, jari-jari panjang muncul memegang kusen | akhir=0.5 | none · musik redup |
| s03 | Aku gandeng Putri. Putri gandeng Danu. Danu gandeng Wahyu. | ① [B] DARI BAWAH: barisan empat tangan yang saling bergandengan, dari Tari sampai Wahyu di ujung | akhir=0.5 | none · musik redup |
| s04 | Terus ada tiga ketukan. Pas kutengok, tangan Danu sudah megang angin. | ① [B] CLOSE-UP: wajah Tari menegang mendengar ketukan, lalu menoleh ② [@tangan] MEDIUM: tangan Danu terulur ke belakang, menggenggam kosong | ketukan=1.0 · akhir=1.0 | ketukan bambu 3x @ketukan · musik hening |
| s05 | Pak Karso bukain pintu. Dia nggak kaget sama sekali. | ① [F] WIDE: Pak Karso membuka pintu rumah membawa lampu teplok, Tari, Putri, dan Danu masuk ② [@nggak] CLOSE-UP: wajah Pak Karso datar diterangi api kecil | pintu=0.3 · akhir=0.5 | none · musik redup |
| s06 | Di dindingnya ada foto anak perempuan, pakai seragam. Mukanya persis Lala. | ① [F] MEDIUM: Tari mengangkat lampu teplok ke dinding ② [@pakai] CLOSE-UP: foto lama berbingkai, Lala berseragam SD tersenyum, lengan bajunya pas | seragam=0.5 · akhir=0.9 | none · musik hening |
| s07 | [PAK KARSO] "Itu anak saya. Dua puluh tahun lalu, saya yang ngitung." | ① [F] DARI BALIK BAHU: dari belakang Tari, Pak Karso berdiri di samping foto, mulutnya mengikuti suara ② [@tahun] CLOSE-UP: jari Pak Karso menyentuh kaca foto | lalu=0.4 · akhir=0.9 | none · musik redup |
| s08 | Angka di daftar absen itu juga dia yang nulis. Diam-diam, tiap pagi. | ① [A] MEDIUM: kilas balik, pagi buta, Pak Karso menulis di buku absen di meja guru | nulis=0.4 · akhir=0.6 | none · musik redup |
| s09 | [PAK KARSO] "Yang di kelas itu Wewe Gombel. Dia pakai muka anak saya." | ① [F] CLOSE-UP: Pak Karso berbicara ke Tari, matanya basah, mulutnya mengikuti suara ② [@pakai] WIDE: [A] kilas balik, Lala duduk sendirian di kelas kosong, tersenyum ke jendela | Gombel=0.7 · akhir=0.9 | rumble @Wewe · musik hening |
| s10 | [TARI] "Jadi Bapak tahu, tapi diam aja?" | ① [F] MEDIUM: Tari memeluk kedua anak itu, berbicara dengan marah ke Pak Karso, mulutnya mengikuti suara | akhir=0.7 | none · musik hening |
| s11 | [PAK KARSO] "Cuma di kelas itu saya bisa lihat muka dia lagi." | ① [F] CLOSE-UP: Pak Karso menunduk memandangi foto, mulutnya mengikuti suara | akhir=1.0 | none · musik redup |
| s12 | Dari atap, ada dua ketukan. Apinya langsung mati. | ① [F] DARI BAWAH: langit-langit papan, debu jatuh dari sela-selanya ② [@ketukan] CLOSE-UP: api lampu teplok padam | ketukan=0.9 · akhir=0.8 | ketukan bambu 2x @ketukan · musik hening |
| s13 | Pas nyala lagi, yang kupeluk tinggal Danu. | ① [F] MEDIUM: korek menyala di tangan Pak Karso, Tari memeluk Danu, di sisi lainnya kosong | lagi=0.3 · akhir=1.0 | none · musik hening |
| s14 | Terus pintunya kebuka. Dia masuk sambil nunduk, saking tingginya. | ① [F] WIDE: pintu terbuka, sosok sangat tinggi membungkuk melewati kusen ② [@sambil] DARI BAWAH: wewe gombel berdiri, kepalanya menyentuh langit-langit | kebuka=0.6 · akhir=1.0 | derit @kebuka · hit @masuk · musik hening |
| s15 | Rambutnya putih, awut-awutan. Dua tangannya nyeret di lantai. | ① [F] CLOSE-UP: wajah tua keriput di balik rambut putih, matanya menyala redup ② [@tangannya] DARI ATAS: kuku panjang kedua tangannya menggores lantai mendekati Tari | awut-awutan=0.4 · akhir=1.0 | none · musik hening |
| s16 | Buat pertama kalinya, Danu ngomong. [DANU] "Bu Tari, jangan lupain aku, ya." | ① [F] MEDIUM: Tari memeluk Danu erat, Danu mendongak ke wajahnya ② [@Bu] CLOSE-UP: Danu berbicara pelan ke Tari, matanya basah, mulutnya mengikuti suara | ngomong=0.5 · akhir=1.0 | none · musik hening |
| s17 | Satu ketukan. Habis itu, pelukanku kosong. | ① [F] WIDE: Tari berlutut sendirian di tengah ruangan, kedua lengannya masih melingkar | ketukan=1.1 · akhir=1.4 | ketukan bambu 1x @ketukan · musik hening |
| s18 | [PAK KARSO] "Mereka masih hidup, Bu. Dia cuma nyimpen anak yang nggak dicari." | ① [F] CLOSE-UP: Pak Karso berlutut di samping Tari sambil berbicara, mulutnya mengikuti suara ② [@nyimpen] MEDIUM: Tari mengangkat wajah, memandang pintu yang terbuka ke arah hutan | Bu=0.6 · akhir=0.8 | none · musik redup |
| s19 | Makanya semua orang dibikin lupa. Biar nggak ada yang nyari. | ① [B] WIDE: desa malam hari, jendela-jendela rumah gelap, semua orang tidur | lupa=0.5 · akhir=0.8 | none · musik redup |
| s20 | Kalian jadi aku, pilih mana? Masuk ke hutan sekarang, atau pulang sendirian naik bus pagi? | ① [D] MEDIUM: jalan setapak hutan bambu diterangi senter, celah gelapnya di tengah ② [@pulang] CLOSE-UP: [F] tas Tari di dekat pintu, tangannya terulur ke talinya, tasnya di tengah | mana=0.4 · akhir=0.6 | none · musik hening |

**Layar pilihan** (gambar freeze dengan efek detik)
- A: "MASUK HUTAN / SEKARANG", menyala di kata "Masuk"
- B: "PULANG / SENDIRIAN", menyala di kata "pulang"
- Kartu akhir: "TULIS A ATAU B DI KOMENTAR". Jangan menulis "suara terbanyak" atau "PILIHAN KALIAN"
- Lanjut: Part 5 (tamat)

**Caption:** Dia cuma nyimpen anak yang nggak dicari. A masuk hutan sekarang, atau B pulang sendirian naik bus pagi? (Cerita fiksi)
**Hashtag:** #ArsipGelap #ceritahoror #wewegombel #animasi3d
