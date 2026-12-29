# Syal Ibu Mertua (Part 1)

- **Premis:** Nadia menemani kakaknya, Rena, yang hamil besar di rumah mertuanya. Bu Marni, sang mertua, tidak pernah melepas syal dan mengunci kamar Rena tiap malam. Malamnya ada kepala terbang di atas rumah tetangga. Rahasia dan ending ada di `syal-ibu-mertua-peta-seri.md`; jangan dibocorkan di caption atau sampul.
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
- **Yang baru di part ini:** Semua tokoh dan tempat dasar, serta kuyang dari jauh.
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
- **Judul sampul:** KENAPA SYALNYA / NGGAK PERNAH / DILEPAS?
- **Gambar sampul:** WIDE: kepala berambut panjang terbang di atas atap rumah papan pada malam hari, di jendela bawahnya Nadia menengadah
- **Watermark:** "Syal Ibu Mertua", "Part 1", dan "Arsip Gelap" sepanjang video

| Adegan | Narasi | Yang terlihat | Jeda | Efek |
| :--- | :--- | :--- | :--- | :--- |
| s01 | Ibu mertua kakakku nggak pernah lepas syal. | ① [A] CLOSE-UP: jari keriput Bu Marni mengencangkan syal cokelat di lehernya | akhir=0.6 | none · musik redup |
| s02 | Masak dipakai, tidur juga dipakai. Katanya, lehernya gampang masuk angin. | ① [A] MEDIUM: Bu Marni mengaduk panci di dapur yang beruap, syalnya tetap melilit ② [@Katanya] CLOSE-UP: matanya melirik ke samping, curiga | akhir=0.5 | none · musik redup |
| s03 | Namaku Nadia. Aku nginep di sana, nemenin Mbak Rena yang lagi hamil besar. | ① [C] WIDE: sore, rumah papan sederhana di pinggir kebun, Nadia datang membawa tas ② [@nemenin] MEDIUM: Rena berdiri di pintu memegang perut besarnya, tersenyum ke Nadia | Nadia=0.4 · akhir=0.4 | none · musik normal |
| s04 | Suaminya kerja di kapal. Jadi dia cuma tinggal berdua sama mertuanya, Bu Marni. | ① [A] DARI BALIK BAHU: dari belakang Nadia, Rena dan Bu Marni duduk berjauhan di meja makan | kapal=0.4 · akhir=0.4 | none · musik normal |
| s05 | [RENA] "Untung kamu datang, Dek. Aku takut sendirian." | ① [B] MEDIUM: Rena menggenggam tangan Nadia di tepi kasur sambil berbicara, mulutnya mengikuti suara | Dek=0.4 · akhir=0.6 | none · musik normal |
| s06 | Mbak Rena lagi ngidam yang asem-asem. Cuka sebotol, sehari habis. | ① [A] CLOSE-UP: tangan Rena menuang cuka bening ke mangkuk ② [@Cuka] MEDIUM: Nadia tertawa kecil melihat tiga botol cuka kosong berjajar di meja | asem-asem=0.4 · akhir=0.5 | none · musik normal |
| s07 | Yang bikin nggak enak, Bu Marni ngelihatin dia terus. | ① [A] DARI BALIK BAHU: dari belakang Rena yang sedang makan, Bu Marni berdiri di ambang dapur memandanginya tanpa berkedip | enak=0.3 · akhir=0.7 | none · musik redup |
| s08 | Jam sembilan malam, dia ngunci kamar Mbak Rena. Dari luar. | ① [A] CLOSE-UP: kunci besar berputar di pintu kamar ② [@kamar] WIDE: Bu Marni memasukkan kunci itu ke saku, Nadia memandang dari ujung lorong | Rena=0.7 · akhir=0.8 | derit @ngunci · musik redup |
| s09 | [NADIA] "Kok dikunci, Bu?" [BU MARNI] "Biar nggak ada yang keluar." | ① [A] MEDIUM: Nadia bertanya dengan bingung, mulutnya mengikuti suara ② [@Biar] CLOSE-UP: Bu Marni menjawab tanpa menoleh, mulutnya mengikuti suara | Bu=0.5 · akhir=1.0 | none · musik hening |
| s10 | Terus di bawah jendela kamarnya, dia nabur garam sama pecahan kaca. | ① [C] DARI ATAS: tangan Bu Marni menabur garam kasar dan pecahan kaca di tanah ② [@nabur] WIDE: Bu Marni membungkuk di bawah jendela kamar Rena dengan lampu minyak | akhir=0.6 | none · musik redup |
| s11 | Tengah malam, aku kebangun. Bayi tetangga nangis, nggak berhenti-berhenti. | ① [B] DARI ATAS: Nadia berbaring di kasur, matanya terbuka | kebangun=0.4 · akhir=0.8 | bayi menangis jauh @nangis · musik hening |
| s12 | Terus ada yang lewat di atas atap. Pelan. Kayak kain basah diseret. | ① [B] CLOSE-UP: mata Nadia mengikuti bunyi di langit-langit ② [@Pelan] DARI BAWAH: langit-langit papan, debu halus jatuh mengikuti sesuatu yang bergerak | atap=0.6 · akhir=1.0 | seretan basah @Pelan · musik hening |
| s13 | Kuintip dari jendela. Ada yang terbang. | ① [B] MEDIUM: Nadia menyibak gorden sedikit, wajahnya disinari bulan | jendela=0.5 · akhir=0.8 | none · musik hening |
| s14 | Kukira burung. Tapi burung nggak punya rambut panjang. | ① [C] WIDE: siluet gelap melayang di atas kebun di depan bulan ② [@Tapi] CLOSE-UP: rambut panjang yang berkibar dari siluet itu | akhir=1.0 | none · musik hening |
| s15 | Itu kepala. Badannya nggak ada. Di bawahnya cuma menjuntai-juntai, panjang. | ① [C] MEDIUM: kepala perempuan melayang, wajahnya tertutup rambut ② [@Badannya] DARI BAWAH: untaian gelap menjuntai di bawah lehernya | kepala=0.7 · ada=0.5 · akhir=1.1 | hit @kepala · musik hening |
| s16 | Dia berhenti di atas rumah tetangga. Persis di atas kamar bayinya. | ① [C] WIDE: kepala itu melayang diam di atas atap rumah tetangga yang lampunya menyala | tetangga=0.4 · akhir=0.9 | rumble @Persis · musik hening |
| s17 | Aku lari ke kamar Bu Marni. Pintunya kebuka sedikit. | ① [A] MEDIUM: Nadia berjalan cepat menyusuri lorong gelap (`walk` dipercepat) ② [@Marni] CLOSE-UP: pintu kamar yang renggang, gelap di dalam | Marni=0.3 · akhir=0.6 | none · musik hening |
| s18 | Selimutnya gembung, kayak ada orang tidur. Tapi di bantalnya nggak ada kepala. | ① [B] WIDE: kasur Bu Marni dengan selimut yang menggembung ② [@Tapi] DARI ATAS: bantal yang kosong, hanya ada syal cokelat cadangan di atasnya | tidur=0.6 · akhir=1.2 | hit @bantalnya · musik hening |
| s19 | [BU MARNI] "Nyari saya, Nad? Malam-malam begini?" | ① [B] MEDIUM: wajah Nadia membeku, dan di belakang bahunya wajah Bu Marni muncul dari gelap dengan syal tetap melilit rapat, mulutnya mengikuti suara | Nad=0.5 · akhir=2.0 | none · musik hening |

**Layar pilihan:** tidak ada. Pilihan A/B mulai di Part 2.

**Caption:** Ibu mertua kakakku nggak pernah lepas syal, bahkan waktu tidur. Menurut kalian, dia nyembunyiin apa? (Cerita fiksi)
**Hashtag:** #ArsipGelap #ceritahoror #kuyang #animasi3d
