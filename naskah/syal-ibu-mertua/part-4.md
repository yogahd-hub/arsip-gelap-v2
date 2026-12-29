# Syal Ibu Mertua (Part 4)

- **Premis:** Nadia menutup jendela. Bu Marni datang dengan garam dan membuka syalnya: bekas gigitan, karena tiap malam ia yang menghalangi Rena. Kalau kepala Rena tidak kembali sebelum matahari terbit, ia dan bayinya mati. Rahasia dan ending ada di `syal-ibu-mertua-peta-seri.md`; jangan dibocorkan di caption atau sampul.
- **Mood:** horor
- **Gaya suara:** narator wanita muda, Nadia menceritakan pengalamannya sendiri ke teman; suara penuh, jelas, tidak berbisik, tempo sedang. Suara Google TTS: Achernar. Tanpa efek. `vo_style` sama dengan `ibu_pulang1`, umur diganti 20 dan ditambah "bersuara cerah dan agak tinggi" (tanpa itu rekaman Jangan Berhenti Nari Part 3 terlalu rendah 17 kali)
- **Aturan rekaman:** seluruh narasi direkam SATU kali utuh (tanpa `vo_bagian`), nada sekitar 200 Hz (selisih paling jauh 5%), laju 2,2-2,5 kata per detik, 10 rekaman
- **Suara tokoh:**
  - NADIA: suara narator yang sama (Achernar), hanya untuk kalimat berlabel
  - RENA: wanita, 27 tahun, lembut dan sayang ke adiknya. Tetap lembut waktu jadi kuyang, kecuali di Part 5 s07 (marah). Suara Google TTS: Kore. Tanpa efek
  - BU MARNI: wanita, 58 tahun, datar, tegas, dingin, lalu lelah dan sedih mulai Part 4. Suara Google TTS: Gacrux. Tanpa efek
- **Tokoh** (sama persis di semua part; dibuat sekali di Part 1 lalu `tokoh.blend` yang sama dipakai terus):
  - Nadia: wanita, 20 tahun, Jawa, badan ramping, wajah oval, rambut hitam sebahu, kaus lengan panjang hijau toska kusam, celana kain krem. Di dalam rumah tanpa alas kaki
  - Rena: wanita, 27 tahun, hamil besar, mirip Nadia, rambut hitam SANGAT panjang sampai pinggang yang selalu digerai menutupi leher, daster biru muda. Garis tipis di lehernya tidak boleh terlihat sebelum Part 3
  - Bu Marni: wanita, 58 tahun. Harus jelas terlihat TUA: kerutan di dahi, sudut mata, dan pipi, rambut beruban disisir ke belakang dengan sanggul kecil (bukan seperti topi putih), baju kurung cokelat tua, kain sarung, SYAL COKELAT yang selalu melilit leher
  - Ibu tetangga dan bayinya: hanya Part 2, wanita 30 tahun, daster hijau. Tidak berbicara
  - **Rena sebagai kuyang:** kepala Rena yang melayang dengan rambut panjang berkibar, wajah pucat, mata gelap. Di bawah lehernya menjuntai UNTAIAN GELAP seperti akar basah, merah kehitaman, hampir siluet. **Jangan membuat organ yang rinci, jangan ada darah atau tetesan.** Mulai dari `_r_kuyang` di `hantu.py`, lalu gelapkan dan sederhanakan untaiannya. Part 1-2: wajahnya selalu tertutup rambut, supaya penonton tidak tahu itu Rena. Wajahnya baru terlihat di Part 3 s18
  - **Badan Rena tanpa kepala (Part 3-5):** selalu berselimut sampai dada, ujung lehernya halus dan tenggelam dalam bayangan gelap. Tanpa daging, tulang, atau darah. Perutnya naik turun pelan
- **Tempat** (dibuat sekali, sama di semua part):
  - A: bagian dalam rumah papan tua: dapur kecil dengan tungku kayu, meja makan, dan deretan botol cuka, menyambung ke lorong dengan tiga pintu kamar. Pintu kamar Rena di ujung lorong punya kunci besar di luar
  - B: kamar tidur papan 3x3 meter, satu kasur di dipan, satu jendela kaca berdaun, satu lemari. Kamar Nadia, Rena, dan Bu Marni memakai ruangan yang sama dengan perabot dan warna kain yang ditukar
  - C: halaman rumah papan di pinggir kebun, rumah tetangga di sebelahnya, langit malam dengan bulan
- **Yang baru di part ini:** Kuyang yang menyerang dari jarak dekat, dan botol minyak kecil yang harus dicari.
- **Aturan cerita di gambar (paling penting):**
  - Penonton harus mengira Bu Marni kuyangnya sampai Part 3 s06. Jadi di Part 1-2 Rena selalu terlihat manis dan lemah, dan Bu Marni selalu terlihat mencurigakan
  - Petunjuk yang harus kelihatan tapi tidak disorot: Rena tidak pernah mengikat rambut, botol cuka kosong makin banyak, pintu dikunci dari luar, garam dan pecahan kaca ada di bawah jendela RENA
  - Botol minyak hitam ada di antara deretan botol cuka di meja dapur sejak Part 1, terlihat kecil dan tidak disorot
  - Leher Bu Marni tanpa syal hanya terlihat di Part 2 s13, Part 4 s10, dan Part 5 s18. Bekasnya luka lama yang sudah kering, kemerahan, tanpa darah
  - Bayi tidak pernah disakiti atau disentuh kuyang. Di shot terakhir syalnya hanya terhampar longgar di dada bayi, TIDAK melilit lehernya
  - Kepala Rena yang digendong di Part 5: rambutnya menutupi bagian bawah leher sepenuhnya
- **Bunyi khas** (dibuat sekali di Part 1, dipakai di semua part, selalu lebih pelan dari narasi): "seretan basah" = kain basah diseret pelan di papan. Muncul setiap kuyangnya mendekat
- **Aturan gambar:**
  - Remang, agak pudar, bayangan biru kehijauan, lampu kuning kecil. Jangan memakai `"nada": "hangat"`. Wajah, tangan, dan hantunya tetap terbaca di HP
  - Narasi adalah suara di atas gambar. Mulut Nadia DIAM saat narasi dan hanya bergerak di kalimat berlabel `[NADIA]`. Pakai `"narator_tokoh": "NADIA"`; `"mulut": true` hanya di shot yang ada dialognya
  - Tidak ada tokoh yang menatap kamera. Arah pandang ditulis di tiap shot
  - Satu shot paling lama 4 detik, dan selalu ada satu gerakan yang terlihat
  - Kaki, lutut, dan betis tidak boleh menembus perabot. Duduk di kursi atau kasur memakai `duduk_tepi` atau `sikap(n, 'duduk', kursi=)`
  - Bergegas memakai `walk` yang dipercepat, bukan `run-stealth` atau `jog`. Air mata tipis dan bening
  - Aset: `orang.py` untuk tokoh, `hantu.py` (kuyang), `ruang.py` (`Ruang(..., lantai='papan', dinding='papan')`, `kamar`), `tempat.py`, `perabot.py`, `properti.py`. Tanpa aset bergaya kartun
  - Ukuran file akhir di bawah 100 MB
- **Judul sampul:** SIAPA YANG / GIGIT LEHER / BU MARNI?
- **Gambar sampul:** WIDE: Bu Marni merentangkan tangan di depan kasur Rena, kepala Rena berambut panjang melayang marah di balik jendela
- **Watermark:** "Syal Ibu Mertua", "Part 4", dan "Arsip Gelap" sepanjang video

| Adegan | Narasi | Yang terlihat | Jeda | Efek |
| :--- | :--- | :--- | :--- | :--- |
| s01 | Jendelanya kubanting. Rambutnya kejepit di sana. | ① [B] MEDIUM: Nadia membanting daun jendela sampai tertutup ② [@kubanting] CLOSE-UP: seuntai rambut panjang terjepit di celah jendela, masih bergerak-gerak | kubanting=0.4 · akhir=0.8 | hit @kubanting · musik hening |
| s02 | Namaku Nadia. Badan kakakku ada di kasur, dan kepalanya ada di luar. | ① [B] WIDE: Nadia bersandar menahan jendela, badan Rena berselimut di kasur | Nadia=0.4 · akhir=0.5 | none · musik hening |
| s03 | [RENA] "Buka dong, Dek. Di luar dingin banget." | ① [C] CLOSE-UP: kepala Rena di balik kaca jendela, berbicara lembut ke Nadia, mulutnya mengikuti suara | Dek=0.5 · akhir=0.9 | none · musik hening |
| s04 | Bu Marni masuk, bawa garam sama sapu lidi. Dia nggak kaget. | ① [B] MEDIUM: Bu Marni masuk tergesa dan menabur garam di sepanjang bingkai jendela | lidi=0.4 · akhir=0.5 | none · musik redup |
| s05 | [BU MARNI] "Badannya jangan disentuh. Jagain, jangan sampai geser." | ① [B] CLOSE-UP: Bu Marni berbicara ke Nadia sambil merapikan selimut Rena, mulutnya mengikuti suara | disentuh=0.4 · akhir=0.6 | none · musik hening |
| s06 | Kacanya pecah. Dia masuk dari atas. | ① [B] DARI BAWAH: kaca jendela atas pecah, kepala Rena meluncur masuk dengan rambut berkibar | pecah=0.5 · akhir=0.6 | kaca pecah @pecah · musik hening |
| s07 | Bu Marni langsung berdiri di depanku. Lehernya yang digigit. | ① [B] WIDE: Bu Marni merentangkan tangan melindungi Nadia, kepala Rena menerjang ke lehernya ② [@depanku] CLOSE-UP: gigi Rena mencengkeram syal cokelat | depanku=0.4 · akhir=0.8 | hit @Lehernya · musik hening |
| s08 | Garamnya dilempar. Dia jerit, terus terbang keluar lagi. | ① [B] MEDIUM: Bu Marni melempar segenggam garam, kepala Rena terpental ② [@jerit] WIDE: [C] kepala itu melesat ke langit gelap dengan rambut terurai | dilempar=0.3 · akhir=0.8 | jeritan @jerit · musik hening |
| s09 | Syalnya robek. Baru kali itu aku lihat lehernya dengan jelas. | ① [B] CLOSE-UP: syal robek jatuh ke lantai papan | robek=0.5 · akhir=0.7 | none · musik redup |
| s10 | Bukan garis. Itu bekas gigi, numpuk-numpuk, dari malam ke malam. | ① [B] MEDIUM: Bu Marni memegangi lehernya, bekas gigitan lama bertumpuk melingkar, tanpa darah ② [@numpuk-numpuk] CLOSE-UP: Nadia menutup mulut, matanya basah | garis=0.6 · akhir=0.9 | none · musik redup |
| s11 | [NADIA] "Kenapa Ibu nggak bilang?" [BU MARNI] "Kamu bakal percaya?" | ① [B] DARI BALIK BAHU: dari belakang Bu Marni, Nadia berbicara sambil menangis, mulutnya mengikuti suara ② [@bilang] CLOSE-UP: Bu Marni menjawab dengan senyum lelah, mulutnya mengikuti suara | bilang=0.6 · akhir=1.0 | none · musik redup |
| s12 | Kata Bu Marni, semuanya gara-gara minyak. Biar cantik terus, biar suaminya betah. | ① [B] MEDIUM: kilas balik, Rena mengoleskan minyak dari botol kecil ke lehernya di depan cermin | minyak=0.4 · akhir=0.6 | none · musik redup |
| s13 | Selama minyaknya masih ada, kepalanya bakal lepas terus. | ① [B] CLOSE-UP: kilas balik, botol kecil bening berisi minyak hitam, isinya tidak berkurang | ada=0.4 · akhir=0.8 | rumble @kepalanya · musik hening |
| s14 | Tiap malam Bu Marni nyari botolnya. Nggak pernah ketemu. | ① [A] WIDE: Bu Marni membuka laci dan lemari dengan lampu minyak, semuanya berantakan | botolnya=0.4 · akhir=0.6 | none · musik redup |
| s15 | [BU MARNI] "Kalau dia nggak pulang sebelum matahari terbit, dia mati, Nad. Bayinya juga." | ① [B] CLOSE-UP: Bu Marni berbicara ke Nadia, matanya ke jendela, mulutnya mengikuti suara ② [@mati] DARI ATAS: tangan Nadia di atas perut Rena yang bergerak pelan | Nad=0.7 · akhir=1.1 | none · musik hening |
| s16 | Aku nengok ke jam dinding. Udah jam empat pagi. | ① [A] DARI BAWAH: jam dinding tua menunjukkan pukul empat, jarumnya bergerak | akhir=1.0 | detak @dinding · musik hening |
| s17 | Di luar, dia muter-muter di atas rumah. Nangis, suaranya masih suara kakakku. | ① [C] WIDE: kepala Rena mengitari atap rumah papan di bawah langit yang mulai kebiruan | rumah=0.4 · akhir=0.8 | none · musik hening |
| s18 | Kalian jadi aku, pilih mana? Cari botol minyaknya dulu, atau langsung bukain jendela buat Mbak Rena? | ① [A] MEDIUM: lemari dan laci yang terbuka berantakan, tangan Nadia meraih ke dalamnya, tepat di tengah ② [@bukain] CLOSE-UP: [B] gagang jendela yang bergetar, tepat di tengah | mana=0.4 · akhir=0.6 | none · musik hening |

**Layar pilihan** (gambar freeze dengan efek detik)
- A: "CARI BOTOL / MINYAKNYA", menyala di kata "Cari"
- B: "BUKAIN / JENDELANYA", menyala di kata "bukain"
- Kartu akhir: "TULIS A ATAU B DI KOMENTAR". Jangan menulis "suara terbanyak" atau "PILIHAN KALIAN"
- Lanjut: Part 5 (tamat)

**Caption:** Matahari sebentar lagi terbit, dan kepala kakakku masih di luar. A cari botol minyaknya, atau B bukain jendelanya? (Cerita fiksi)
**Hashtag:** #ArsipGelap #ceritahoror #kuyang #animasi3d
