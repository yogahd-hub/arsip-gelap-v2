# Syal Ibu Mertua (Part 5, tamat)

- **Premis:** Nadia menemukan minyaknya dan membuangnya ke api. Kepala Rena jatuh lemah, dan Nadia menggendongnya kembali ke badannya sebelum matahari masuk. Rena selamat dan melahirkan. Sebulan kemudian ada garis di leher bayinya. Rahasia dan ending ada di `syal-ibu-mertua-peta-seri.md`; jangan dibocorkan di caption atau sampul.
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
- **Yang baru di part ini:** Tungku api dapur, garis cahaya matahari yang merayap di lantai, dan bayi yang dibedong.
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
- **Judul sampul:** SEBELUM / MATAHARINYA / TERBIT
- **Gambar sampul:** MEDIUM: Nadia berlutut memeluk kepala Rena yang berambut panjang di dadanya, cahaya pagi mulai masuk dari jendela di belakangnya
- **Watermark:** "Syal Ibu Mertua", "Part 5", dan "Arsip Gelap" sepanjang video

| Adegan | Narasi | Yang terlihat | Jeda | Efek |
| :--- | :--- | :--- | :--- | :--- |
| s01 | Sisa setengah jam sebelum matahari terbit. | ① [A] CLOSE-UP: jam dinding, lalu tangan Nadia menarik laci | akhir=0.6 | detak @setengah · musik hening |
| s02 | Namaku Nadia. Kepala kakakku masih di luar, dan minyaknya belum ketemu. | ① [A] WIDE: Nadia dan Bu Marni membongkar dapur dan lorong dengan lampu minyak | Nadia=0.4 · akhir=0.4 | none · musik redup |
| s03 | Lemari, kasur, bawah lantai, semuanya udah pernah dicari Bu Marni. | ① [B] DARI ATAS: isi lemari dan bantal berserakan di lantai | akhir=0.4 | none · musik redup |
| s04 | Terus aku ingat. Cuka sebotol, sehari habis. | ① [A] MEDIUM: Nadia berhenti, matanya beralih ke deretan botol cuka ② [@Cuka] CLOSE-UP: kilas balik, tangan Rena menuang cuka ke mangkuk | ingat=0.6 · akhir=0.7 | none · musik hening |
| s05 | Di antara botol cuka itu, ada satu yang isinya hitam. | ① [A] DARI ATAS: deretan botol di meja dapur, jari Nadia menggeser satu per satu sampai berhenti di botol berisi minyak hitam | itu=0.5 · akhir=1.0 | hit @hitam · musik hening |
| s06 | Dia langsung tahu. Jeritannya sampai bikin atap getar. | ① [C] WIDE: kepala Rena berbalik di langit dan menukik ke arah dapur ② [@Jeritannya] DARI BAWAH: langit-langit papan bergetar, debu berjatuhan | tahu=0.4 · akhir=0.5 | jeritan @Jeritannya · musik hening |
| s07 | [RENA] "Jangan dibuang, Dek! Nanti aku jelek lagi!" | ① [A] CLOSE-UP: wajah Rena di jendela dapur, marah dan memohon, berbicara ke Nadia, mulutnya mengikuti suara | Dek=0.3 · akhir=0.6 | none · musik hening |
| s08 | Kutuang ke tungku. Apinya langsung naik. | ① [A] MEDIUM: Nadia menuang minyak hitam ke api tungku, api menyala tinggi | tungku=0.4 · akhir=0.9 | api besar @Apinya · musik hening |
| s09 | Terus dia jatuh. Kayak buah jatuh dari pohon. Gelinding di lantai. | ① [A] WIDE: kepala Rena jatuh dari udara ke lantai dapur, rambutnya menutupi wajah ② [@buah] CLOSE-UP: kepala itu berhenti di dekat kaki Nadia | dia=0.3 · akhir=1.0 | benda jatuh @Gelinding · musik hening |
| s10 | Matanya kebuka. Kali ini, itu beneran kakakku. | ① [A] MEDIUM: rambut tersibak, wajah Rena yang biasa memandang Nadia, menangis | kebuka=0.6 · akhir=0.8 | none · musik redup |
| s11 | [RENA] "Dek, aku takut. Badanku di mana?" | ① [A] DARI ATAS: Rena berbicara lirih ke Nadia, mulutnya mengikuti suara | takut=0.5 · akhir=0.9 | none · musik redup |
| s12 | Kugendong kepala kakakku, kupeluk di dada, terus aku jalan. | ① [A] MEDIUM: Nadia memeluk kepala Rena di dadanya, rambut panjangnya menjuntai menutupi leher ② [@kupeluk] WIDE: Nadia berjalan cepat di lorong, cahaya pagi mulai masuk dari celah papan | kakakku=0.3 · akhir=0.6 | none · musik hening |
| s13 | Mataharinya udah mulai masuk ke kamar. Garis cahayanya merayap ke kasur. | ① [B] DARI ATAS: garis cahaya kuning bergerak di lantai papan menuju kasur Rena | kamar=0.3 · akhir=0.7 | none · musik hening |
| s14 | Bu Marni nutupin jendelanya pakai badan. [BU MARNI] "Cepat, Nad!" | ① [B] WIDE: Bu Marni merentangkan tangan di depan jendela, punggungnya kena cahaya ② [@pakai] CLOSE-UP: Bu Marni berteriak ke Nadia, mulutnya mengikuti suara | badan=0.2 · akhir=0.4 | none · musik hening |
| s15 | Kutaruh di bantal, kurapetin ke lehernya. Terus napasnya berhenti. | ① [B] DARI ATAS: tangan Nadia merapatkan kepala Rena ke badannya, tertutup selimut dan rambut ② [@lehernya] MEDIUM: perut Rena berhenti naik turun, Nadia membeku | bantal=0.3 · lehernya=0.6 · akhir=1.8 | none · musik hening |
| s16 | [NADIA] "Mbak. Mbak Rena. Bangun, Mbak. Tolong." | ① [B] CLOSE-UP: Nadia berbicara sambil menangis, memegang pipi Rena, mulutnya mengikuti suara | akhir=1.6 | none · musik hening |
| s17 | Terus dia batuk. Megang perutnya. Pagi itu juga, bayinya lahir. | ① [B] MEDIUM: Rena tersentak bangun dan menghirup napas, tangannya ke perut ② [@Pagi] WIDE: cahaya pagi memenuhi kamar, Bu Marni menggendong bayi yang dibedong | batuk=0.6 · akhir=0.8 | tangis bayi @lahir · musik normal |
| s18 | Sebulan kemudian, Bu Marni udah nggak pakai syal. Mbak Rena udah bisa ketawa. | ① [A] MEDIUM: siang yang tenang, Bu Marni tanpa syal menuang teh, bekas lukanya sudah pudar ② [@Rena] WIDE: Rena tertawa di kursi, rambutnya diikat, lehernya bersih | syal=0.4 · akhir=0.5 | none · musik normal |
| s19 | Aku yang mandiin bayinya. Kubuka bedongnya pelan-pelan. | ① [B] DARI ATAS: tangan Nadia membuka lipatan bedong bayi yang tidur di kasur | bayinya=0.3 · akhir=0.7 | none · musik normal |
| s20 | [NADIA] "Bu, kok di lehernya ada garis?" | ① [B] CLOSE-UP: Nadia berhenti dan berbicara pelan, matanya ke bayi, mulutnya mengikuti suara | akhir=1.4 | none · musik hening |
| s21 | Bu Marni nggak jawab. Dia cuma ngambil syalnya lagi. | ① [A] MEDIUM: Bu Marni di ambang pintu, senyumnya hilang ② [@cuma] CLOSE-UP: tangannya mengambil syal cokelat yang sudah dijahit dari gantungan | jawab=0.7 · akhir=0.9 | none · musik hening |
| s22 | [BU MARNI] "Mulai sekarang, ini jangan pernah dilepas." | ① [B] MEDIUM: Bu Marni berbicara ke Nadia dengan mata basah, mulutnya mengikuti suara ② [setelah kata terakhir, selama jeda akhir] DARI ATAS: bayi tidur tenang di kasur, syal cokelat terhampar longgar di atas dadanya, dan garis merah tipis melingkar di lehernya | sekarang=0.5 · akhir=3.4 | none · musik hening |

**Layar pilihan:** tidak ada.
**Kartu akhir:** "TAMAT", 3 detik

**Caption:** Kepala kakakku harus balik sebelum matahari terbit. Part terakhir Syal Ibu Mertua. (Cerita fiksi)
**Hashtag:** #ArsipGelap #ceritahoror #kuyang #animasi3d
