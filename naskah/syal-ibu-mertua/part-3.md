# Syal Ibu Mertua (Part 3)

- **Premis:** Tengah malam Nadia mencuri kunci dan membuka kamar Rena. Di kasur ada badan kakaknya yang masih bernapas, tanpa kepala. Yang kuyang bukan Bu Marni. Rahasia dan ending ada di `syal-ibu-mertua-peta-seri.md`; jangan dibocorkan di caption atau sampul.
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
- **Yang baru di part ini:** Badan Rena tanpa kepala (ujung lehernya gelap dan halus, tanpa darah), dan wajah kuyang yang akhirnya terlihat jelas.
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
- **Judul sampul:** BADANNYA ADA. / KEPALANYA / MANA?
- **Gambar sampul:** MEDIUM: Nadia memegang lampu di samping kasur, di atasnya badan perempuan hamil berselimut, bantalnya kosong
- **Watermark:** "Syal Ibu Mertua", "Part 3", dan "Arsip Gelap" sepanjang video

| Adegan | Narasi | Yang terlihat | Jeda | Efek |
| :--- | :--- | :--- | :--- | :--- |
| s01 | Jam dua belas, kuncinya kuambil dari dapur. | ① [A] CLOSE-UP: tangan Nadia mengangkat kunci besar dari paku di dekat tungku | akhir=0.7 | none · musik hening |
| s02 | Namaku Nadia. Malam ini aku mau ngeluarin kakakku dari rumah mertuanya. | ① [A] MEDIUM: Nadia berjalan pelan di lorong membawa kunci dan lampu kecil | Nadia=0.4 · akhir=0.4 | none · musik redup |
| s03 | Tasnya udah kusiapin. Motor tetangga udah kupinjam. | ① [A] CLOSE-UP: tas kain di dekat pintu depan ② [@Motor] WIDE: [C] motor terparkir di halaman gelap | akhir=0.4 | none · musik redup |
| s04 | Di luar, bayi tetangga mulai nangis lagi. | ① [A] DARI BAWAH: Nadia berhenti dan menoleh ke jendela lorong | luar=0.3 · akhir=1.0 | bayi menangis jauh @nangis · musik hening |
| s05 | Berarti kuyangnya lagi keluar. Bu Marni lagi keluar. Ini waktunya. | ① [A] MEDIUM: Nadia bergegas ke ujung lorong (`walk` dipercepat), wajahnya mantap | akhir=0.4 | none · musik redup |
| s06 | Terus aku lewat kamar Bu Marni. Dia ada di kasur, lagi ngorok. | ① [A] DARI BALIK BAHU: dari belakang Nadia, pintu kamar Bu Marni yang terbuka ② [@Dia] CLOSE-UP: Bu Marni tidur telentang, kepalanya utuh di bantal, syalnya naik turun | Marni=0.5 · akhir=1.3 | hit @Dia · musik hening |
| s07 | Kepalanya masih nempel. Terus, yang terbang di luar itu siapa? | ① [A] MEDIUM: wajah Nadia, matanya bergerak dari Bu Marni ke pintu di ujung lorong | nempel=0.8 · akhir=1.2 | none · musik hening |
| s08 | Buru-buru kubuka kamar Mbak Rena. Kupanggil, nggak ada jawaban. | ① [A] DARI ATAS: kunci berputar di lubangnya ② [@Kupanggil] MEDIUM: pintu terbuka sedikit, wajah Nadia di celahnya | Rena=0.4 · akhir=0.9 | derit @kubuka · musik hening |
| s09 | Dia udah bilang, jangan masuk dulu. Tapi aku masuk. | ① [B] WIDE: kamar gelap, Nadia melangkah masuk membawa lampu kecil, jendelanya terbuka | dulu=0.6 · akhir=0.7 | none · musik hening |
| s10 | Kamarnya bau cuka. Dia ada di kasur, selimutan sampai dada. | ① [B] CLOSE-UP: baskom berisi cuka di lantai samping kasur ② [@kasur] MEDIUM: badan Rena di kasur dari kaki sampai dada, perut besarnya naik turun pelan | cuka=0.5 · akhir=0.7 | none · musik hening |
| s11 | Perutnya naik turun. Dia masih napas. | ① [B] DARI BALIK BAHU: dari belakang Nadia, tangan Rena terkulai di tepi kasur, Nadia menggenggamnya | turun=0.4 · akhir=0.8 | none · musik hening |
| s12 | Lampunya kuangkat pelan-pelan, ke arah mukanya. | ① [B] CLOSE-UP: lampu kecil di tangan Nadia naik perlahan, cahayanya merayap dari dada ke leher | akhir=1.5 | none · musik hening |
| s13 | Nggak ada mukanya. Bantalnya kosong. Lehernya berhenti di situ. | ① [B] DARI ATAS: badan Rena berselimut, lehernya berakhir di bayangan gelap, bantalnya kosong | mukanya=0.7 · kosong=0.7 · akhir=1.8 | hit @Nggak · musik hening |
| s14 | Badan kakakku masih napas, tapi kepalanya nggak ada. | ① [B] MEDIUM: Nadia terduduk di lantai, menutup mulut dengan kedua tangan | napas=0.4 · akhir=1.0 | none · musik hening |
| s15 | Bukan Bu Marni. Dari awal, bukan Bu Marni. | ① [B] CLOSE-UP: wajah Nadia, air mata turun ② [@awal] WIDE: [A] kilas balik, Bu Marni mengunci pintu kamar Rena dari luar | akhir=0.8 | none · musik redup |
| s16 | Pintunya dikunci, garam, pecahan kaca. Itu bukan buat ngurung. Itu buat nahan. | ① [C] DARI ATAS: garam di bawah jendela yang tersibak, ada celah bersih selebar satu tangan | kaca=0.4 · ngurung=0.4 · akhir=0.9 | none · musik hening |
| s17 | Di jendela, ada bunyi basah diseret. Ada yang pulang. | ① [B] CLOSE-UP: bingkai jendela, ujung rambut basah merayap masuk ② [@diseret] MEDIUM: Nadia menoleh pelan ke jendela | diseret=0.7 · akhir=1.0 | seretan basah @basah · musik hening |
| s18 | [RENA] "Dek, kan udah kubilang. Jangan masuk dulu." | ① [B] WIDE: kepala Rena melayang di jendela, rambutnya tergerai, tersenyum ke Nadia, untaian gelap menjuntai di luar, mulutnya mengikuti suara | kubilang=0.6 · akhir=1.8 | none · musik hening |
| s19 | Kalian jadi aku, pilih mana? Tutup jendelanya sekarang juga, atau teriak bangunin Bu Marni di kamarnya? | ① [B] MEDIUM: tangan Nadia terulur ke daun jendela, daun jendelanya di tengah ② [@bangunin] CLOSE-UP: [A] pintu kamar Bu Marni di lorong gelap, tepat di tengah | mana=0.4 · akhir=0.6 | none · musik hening |

**Layar pilihan** (gambar freeze dengan efek detik)
- A: "TUTUP / JENDELANYA", menyala di kata "Tutup"
- B: "BANGUNIN / BU MARNI", menyala di kata "bangunin"
- Kartu akhir: "TULIS A ATAU B DI KOMENTAR". Jangan menulis "suara terbanyak" atau "PILIHAN KALIAN"
- Lanjut: Part 4

**Caption:** Aku salah orang. A tutup jendelanya sekarang, atau B bangunin Bu Marni? (Cerita fiksi)
**Hashtag:** #ArsipGelap #ceritahoror #kuyang #animasi3d
