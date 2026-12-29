# Syal Ibu Mertua (Part 2)

- **Premis:** Nadia yakin Bu Marni itu kuyang. Rena bilang ia dikurung dan minta dikeluarkan. Waktu Bu Marni tertidur, Nadia melonggarkan syalnya dan melihat bekas luka melingkar di lehernya. Rahasia dan ending ada di `syal-ibu-mertua-peta-seri.md`; jangan dibocorkan di caption atau sampul.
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
- **Yang baru di part ini:** Leher Bu Marni tanpa syal: bekas gigitan lama yang melingkar.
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
- **Judul sampul:** DI BALIK / SYALNYA / ADA APA?
- **Gambar sampul:** CLOSE-UP: jari Nadia menarik syal cokelat dari leher Bu Marni yang tertidur, garis merah melingkar mulai terlihat
- **Watermark:** "Syal Ibu Mertua", "Part 2", dan "Arsip Gelap" sepanjang video

| Adegan | Narasi | Yang terlihat | Jeda | Efek |
| :--- | :--- | :--- | :--- | :--- |
| s01 | Bu Marni berdiri di belakangku, dan kakinya penuh lumpur. | ① [B] MEDIUM: Bu Marni di ambang pintu memegang sapu lidi, Nadia mundur ke kasur ② [@belakangku] CLOSE-UP: kaki Bu Marni berlumpur sampai mata kaki | belakangku=0.5 · akhir=0.7 | none · musik hening |
| s02 | Namaku Nadia. Dan aku yakin, ibu mertua kakakku itu kuyang. | ① [B] MEDIUM: wajah Nadia pucat, matanya tidak lepas dari syal di leher Bu Marni | Nadia=0.4 · yakin=0.3 · akhir=0.7 | none · musik redup |
| s03 | [BU MARNI] "Balik ke kamar. Jendelanya jangan dibuka." | ① [B] DARI BALIK BAHU: dari belakang Nadia, Bu Marni berbicara dingin, mulutnya mengikuti suara | kamar=0.4 · akhir=0.7 | none · musik hening |
| s04 | Kata orang, kuyang itu manusia biasa. Malam, kepalanya lepas dari badan. | ① [C] WIDE: siang, Nadia berbicara dengan ibu tetangga di pagar kebun ② [@Malam] CLOSE-UP: tangan ibu tetangga menggambar garis melingkar di lehernya sendiri | biasa=0.4 · akhir=0.6 | none · musik redup |
| s05 | Yang dia cari, rumah yang ada bayinya. Tandanya cuma satu, ada garis di leher. | ① [C] MEDIUM: ibu tetangga menggendong bayinya yang lemas dan pucat, Nadia memandang bayi itu | bayinya=0.4 · akhir=0.7 | none · musik redup |
| s06 | Pantesan. Syal Bu Marni nggak pernah dilepas, sekali pun nggak. | ① [A] DARI BALIK BAHU: dari belakang Nadia, Bu Marni mencuci piring, syalnya terlilit rapat | akhir=0.9 | none · musik hening |
| s07 | Aku ngomong ke Mbak Rena lewat pintu. [RENA] "Dia ngurung aku tiap malam, Dek." | ① [A] MEDIUM: Nadia berjongkok di depan pintu yang terkunci ② [@ngurung] CLOSE-UP: mata Rena di celah pintu, berbicara ke Nadia, mulutnya mengikuti suara | pintu=0.4 · akhir=0.6 | none · musik redup |
| s08 | Mukanya pucat. Rambutnya digerai, padahal keringetan. Lehernya pegel, katanya. | ① [A] WIDE: Rena mengusap leher di balik rambutnya yang tergerai | pucat=0.4 · keringetan=0.3 · akhir=0.5 | none · musik redup |
| s09 | [RENA] "Bawa aku pergi, Dek. Sebelum anakku diambil." | ① [A] MEDIUM: jari Rena keluar dari celah bawah pintu dan menggenggam jari Nadia, suaranya memohon ② [@Dek] CLOSE-UP: Rena berbicara dengan mata basah, mulutnya mengikuti suara | Dek=0.5 · akhir=0.7 | none · musik redup |
| s10 | Aku harus lihat leher Bu Marni dulu. Biar yakin. | ① [A] WIDE: siang, Nadia berdiri di lorong memandangi Bu Marni yang sedang melipat baju | dulu=0.4 · akhir=0.5 | none · musik redup |
| s11 | Sorenya dia ketiduran di kursi. Aku jalan jinjit, pelan-pelan. | ① [A] DARI BAWAH: kaki Nadia berjinjit di lantai papan ② [@kursi] WIDE: Bu Marni tertidur di kursi kayu dengan kepala miring, Nadia mendekat dari belakang | kursi=0.4 · akhir=0.7 | derit @jinjit · musik hening |
| s12 | Kupegang ujung syalnya. Kutarik sedikit demi sedikit. | ① [A] CLOSE-UP: dua jari Nadia menjepit ujung syal dan menariknya | syalnya=0.5 · akhir=1.0 | none · musik hening |
| s13 | Ada garis merah, melingkar di lehernya. | ① [A] DARI ATAS: syal melonggar, bekas luka kemerahan melingkar terlihat di leher Bu Marni | merah=0.4 · akhir=1.2 | hit @merah · musik hening |
| s14 | Tangannya langsung nyambar tanganku. [BU MARNI] "Kamu lihat apa?" | ① [A] CLOSE-UP: tangan keriput mencengkeram pergelangan Nadia ② [@nyambar] MEDIUM: mata Bu Marni terbuka lebar memandang Nadia, berbicara, mulutnya mengikuti suara | tanganku=0.4 · akhir=1.1 | hit @nyambar · musik hening |
| s15 | [NADIA] "Nggak lihat apa-apa, Bu." Dia nggak percaya. | ① [A] DARI BALIK BAHU: dari belakang Bu Marni, Nadia menggeleng dan berbicara, mulutnya mengikuti suara | Bu=0.5 · akhir=0.7 | none · musik hening |
| s16 | Malam itu, kuncinya dia gantung di dekat tungku dapur. | ① [A] MEDIUM: Bu Marni menggantung kunci besar di paku dekat tungku, matanya melirik ke lorong | akhir=0.6 | none · musik redup |
| s17 | Mbak Rena ngetuk tembok kamarku. [RENA] "Jam dua belas, Dek. Bukain, tapi jangan masuk dulu." | ① [B] CLOSE-UP: Nadia menempelkan telinga ke tembok papan ② [@belas] MEDIUM: di balik tembok, Rena berbisik ke celah papan dalam gelap, mulutnya mengikuti suara | kamarku=0.3 · akhir=0.8 | ketukan tembok @ngetuk · musik hening |
| s18 | Aku nggak nanya, kenapa nggak boleh masuk. | ① [B] DARI ATAS: Nadia duduk memeluk lutut di kasur, memandang jam dinding | akhir=1.0 | none · musik hening |
| s19 | Kalian jadi aku, pilih mana? Keluarin Mbak Rena malam ini, atau awasi Bu Marni dulu? | ① [A] MEDIUM: pintu kamar Rena yang terkunci di ujung lorong, gagangnya di tengah ② [@awasi] CLOSE-UP: [B] Bu Marni berbaring menghadap tembok dengan syalnya, tepat di tengah | mana=0.4 · akhir=0.6 | none · musik hening |

**Layar pilihan** (gambar freeze dengan efek detik)
- A: "KELUARIN / MBAK RENA", menyala di kata "Keluarin"
- B: "AWASI / BU MARNI", menyala di kata "awasi"
- Kartu akhir: "TULIS A ATAU B DI KOMENTAR". Jangan menulis "suara terbanyak" atau "PILIHAN KALIAN"
- Lanjut: Part 3

**Caption:** Di lehernya ada bekas melingkar. A keluarin Mbak Rena malam ini, atau B awasi Bu Marni dulu? (Cerita fiksi)
**Hashtag:** #ArsipGelap #ceritahoror #kuyang #animasi3d
