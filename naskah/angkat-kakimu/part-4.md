# Angkat Kakimu (Part 4)

- **Premis:** Vina kembali ke bangsal membawa Deni. Listrik padam total. Suster Ratna jadi korban ketiga, dan sekarang suster ngesot bisa berdiri, jadi kaki di atas kasur tidak aman lagi. Rahasia dan ending ada di `angkat-kakimu-peta-seri.md`; jangan dibocorkan di caption atau sampul.
- **Mood:** horor
- **Gaya suara:** narator wanita muda, Vina menceritakan pengalamannya sendiri ke teman; suara penuh, jelas, tidak berbisik, tempo sedang. Suara Google TTS: Achernar. Tanpa efek. `vo_style` sama dengan `ibu_pulang1`, umur diganti 22 dan ditambah "bersuara cerah dan agak tinggi" (tanpa itu rekaman Jangan Berhenti Nari Part 3 terlalu rendah 17 kali)
- **Aturan rekaman:** seluruh narasi direkam SATU kali utuh (tanpa `vo_bagian`), nada sekitar 200 Hz (selisih paling jauh 5%), laju 2,2-2,5 kata per detik, 10 rekaman
- **Suara tokoh:**
  - VINA: suara narator yang sama (Achernar), hanya untuk kalimat berlabel
  - SUSTER RATNA: wanita, 45 tahun, tenang dan lelah, bicara pendek. Suara Google TTS: Aoede. Tanpa efek
  - NENEK: wanita, 72 tahun, tua, hangat, sedikit serak, tegas waktu genting. Suara Google TTS: Gacrux, nada diturunkan sedikit. Tanpa efek
  - SUSTER NGESOT BISIK: wanita, berbisik pelan, lembut, dan sopan seperti perawat, tetap jelas. Suara Google TTS: Kore. Tanpa efek
- **Tokoh** (sama persis di semua part; dibuat sekali di Part 1 lalu `tokoh.blend` yang sama dipakai terus):
  - Vina: wanita, 22 tahun, Jawa, badan sedang, wajah bulat, rambut hitam dikuncir rendah, jaket hijau lumut, celana kain hitam, SANDAL KUNING terang. Sandal ini benda terpenting di seri ini: harus langsung dikenali
  - Nenek: wanita, 72 tahun. Harus jelas terlihat TUA: kerutan dalam di dahi, mata, dan pipi, rambut abu-abu tipis disanggul kecil (bukan seperti topi putih), daster rumah sakit biru pucat, selimut di kaki
  - Suster Ratna: wanita, 45 tahun, badan agak gemuk, rambut hitam disanggul, seragam perawat hijau muda modern, sepatu putih
  - Pak Tono: pria, 55 tahun, perut buncit, rambut tipis, kumis, kemeja kotak-kotak, sarung, sandal jepit
  - Deni: pria, 26 tahun, badan besar, rambut cepak, kaus merah tua, celana jins
  - **Suster ngesot:** wanita muda, seragam perawat PUTIH model lama yang kusam dengan topi perawat kecil, rambut hitam panjang tergerai menutupi wajah, kulit pucat kebiruan. Harus langsung dikenali. **Tingginya berubah:** Part 1-2 merayap dengan perut di lantai, kakinya terseret lemas; Part 3 s15 berlutut; Part 4 s13 berdiri miring dan gemetar; Part 5 berjalan lalu berlari. Tanpa darah dan tanpa luka di kaki
  - Dokter dan dua perawat: hanya latar di Part 2, tidak berbicara
- **Tempat** (dibuat sekali, sama di semua part):
  - A: bangsal rumah sakit tua, enam ranjang besi putih berderet dua sisi, lantai tegel krem, dinding dua warna yang pudar, lampu neon panjang, kursi kayu di samping tiap ranjang, meja jaga perawat di dekat pintu, jendela tinggi yang sebagian ditutup triplek
  - B: lorong rumah sakit yang panjang dan lurus, lampu neon berderet di langit-langit, pintu bangsal di satu ujung, pintu keluar di ujung lain, pintu ruang genset di sisi kanan dekat pintu keluar, pintu besi bangsal lama yang dirantai
  - C: ruang genset kecil, mesin genset besar dengan kolong, pintu besi, tuas merah tinggi di dinding (hanya Part 5)
  - D: gerbang depan rumah sakit, pagi hari, hanya satu shot di Part 5
- **Yang baru di part ini:** Suster ngesot yang berdiri, dan bangsal yang gelap total dengan cahaya HP.
- **Aturan cerita di gambar (paling penting, karena penonton pasti memperhatikan kaki):**
  - Posisi kaki setiap orang harus benar di setiap shot. Waktu gelap, kaki yang menapak hanya yang tertulis di naskah
  - Suster ngesot hanya ada di tempat gelap. Begitu lampu menyala, ia sudah tidak terlihat. Satu-satunya pengecualian: kolong ranjang yang tetap gelap di shot terakhir Part 1
  - Waktu gelap, tetap ada cahaya biru dari jendela atau layar HP supaya wajah, tangan, dan lantai terbaca
  - Sandal kuning: dipakai Vina di Part 1-5, ditata rapi oleh suster ngesot di Part 1 s14, hilang dari kakinya di Part 5 s20, dipakai sepasang kaki pucat di shot terakhir. Di shot terakhir cukup terlihat dari lutut ke bawah
  - Petunjuk yang harus kelihatan tapi tidak disorot: kaki Nenek yang diam, bekas seretan mengilap di lantai lorong
  - Orang yang kakinya diambil tidak terluka dan tidak kesakitan, kakinya hanya lemas. Tanpa darah. Jangan menggambarkan orang lumpuh sebagai sesuatu yang menakutkan atau lucu
- **Bunyi khas** (dibuat sekali di Part 1, dipakai di semua part, selalu lebih pelan dari narasi): "seretan" = kain dan telapak tangan terseret di tegel, pola seret-berhenti-seret. Berubah mengikuti tingginya: seretan, ketukan lutut, langkah timpang, lalu langkah biasa
- **Aturan gambar:**
  - Remang, agak pudar, bayangan biru kehijauan, lampu neon redup. Jangan memakai `"nada": "hangat"`. Wajah, tangan, dan hantunya tetap terbaca di HP
  - Narasi adalah suara di atas gambar. Mulut Vina DIAM saat narasi dan hanya bergerak di kalimat berlabel `[VINA]`. Pakai `"narator_tokoh": "VINA"`; `"mulut": true` hanya di shot yang ada dialognya
  - Tidak ada tokoh yang menatap kamera. Arah pandang ditulis di tiap shot
  - Satu shot paling lama 4 detik, dan selalu ada satu gerakan yang terlihat
  - Kaki, lutut, dan betis tidak boleh menembus kursi, ranjang, atau kursi roda. Duduk memakai `duduk_tepi` atau `sikap(n, 'duduk', kursi=)`
  - Bergegas memakai `walk` yang dipercepat, bukan `run-stealth` atau `jog`. Air mata tipis dan bening
  - Aset: `orang.py` untuk tokoh, `hantu.py` (suster ngesot), `tempat.py` (bangsal dan lorong rumah sakit), `properti.py` (kursi_roda, infus), `perabot.py`, `ruang.py`. Tanpa aset bergaya kartun
  - Ukuran file akhir di bawah 100 MB
- **Judul sampul:** SEKARANG DIA / BISA BERDIRI
- **Gambar sampul:** WIDE: bangsal gelap, suster pucat berdiri miring setinggi ranjang, Vina meringkuk di atas kasur memeluk Nenek
- **Watermark:** "Angkat Kakimu", "Part 4", dan "Arsip Gelap" sepanjang video

| Adegan | Narasi | Yang terlihat | Jeda | Efek |
| :--- | :--- | :--- | :--- | :--- |
| s01 | Deni kami seret ke bangsal. Terus listriknya mati. | ① [A] WIDE: Vina dan Suster Ratna menarik Deni masuk lewat pintu bangsal ② [@bangsal] DARI BAWAH: semua lampu neon padam bersamaan | bangsal=0.3 · akhir=0.7 | lampu padam @mati · musik hening |
| s02 | Namaku Vina. Udah dua orang yang kakinya diambil. Dia butuh satu lagi. | ① [A] CLOSE-UP: wajah Vina diterangi layar HP | Vina=0.4 · diambil=0.3 · akhir=0.5 | none · musik hening |
| s03 | Semuanya naik ke kasur. Aku meluk Nenek, kaki kami di atas. | ① [A] MEDIUM: Vina meringkuk di kasur di samping Nenek, selimut menutupi kaki mereka | kasur=0.4 · akhir=0.5 | none · musik hening |
| s04 | Suster Ratna nggak kebagian kasur. Dia naik ke mejanya. | ① [A] WIDE: Suster Ratna duduk memeluk lutut di atas meja jaga | kasur=0.3 · akhir=0.5 | none · musik hening |
| s05 | Terus bunyinya datang. Bukan nyeret lagi. Lutut, ngetuk lantai, gantian. | ① [A] CLOSE-UP: mata Vina bergerak mengikuti bunyi ② [@Lutut] DARI BAWAH: dua lutut pucat melangkah bergantian di lantai tegel | datang=0.5 · lagi=0.4 · akhir=1.0 | ketukan lutut @Lutut · musik hening |
| s06 | Dia ngecek kasur satu-satu. Selimutnya diangkat, kakinya diraba. | ① [A] MEDIUM: tangan pucat mengangkat ujung selimut pasien di ranjang lain | satu-satu=0.4 · akhir=0.9 | none · musik hening |
| s07 | Makin dekat ke kasurku. Tiga kasur lagi. Dua. Satu. | ① [A] DARI BALIK BAHU: dari belakang Vina, siluet berlutut bergeser dari ranjang ke ranjang | kasurku=0.4 · lagi=0.5 · Dua=0.6 · akhir=1.1 | none · musik hening |
| s08 | [SUSTER RATNA] "Hei! Sini! Kamu nyari kaki, kan?" | ① [A] MEDIUM: Suster Ratna berseru dari atas meja ke arah gelap, mulutnya mengikuti suara | Hei=0.3 · Sini=0.3 · akhir=0.7 | none · musik hening |
| s09 | Suster Ratna turun dari meja. Dua kakinya sengaja dia taruh di lantai. | ① [A] DARI BAWAH: sepatu putih Suster Ratna menapak di lantai tegel ② [@kakinya] CLOSE-UP: wajahnya memandang Vina, tersenyum gemetar | meja=0.5 · akhir=0.9 | hit @lantai · musik hening |
| s10 | [VINA] "Suster Ratna, jangan! Naik lagi sekarang!" | ① [A] MEDIUM: Vina berteriak dari kasur sambil mengulurkan tangan, mulutnya mengikuti suara | jangan=0.3 · akhir=0.5 | none · musik hening |
| s11 | Dua puluh tahun dia jaga malam di sini. Nggak pernah sekali pun kakinya turun. | ① [A] WIDE: Suster Ratna berdiri sendirian di tengah bangsal, bayangan rendah meluncur ke arahnya | sini=0.3 · akhir=0.6 | none · musik hening |
| s12 | Terus dia jatuh. Dan yang satunya, naik. | ① [A] DARI BAWAH: Suster Ratna ambruk ke lantai ② [@Dan] MEDIUM: di belakangnya, sosok berseragam putih terangkat pelan dari lantai | jatuh=0.7 · akhir=1.0 | benda jatuh @jatuh · musik hening |
| s13 | Dia berdiri. Miring, goyang, kayak anak baru belajar jalan. | ① [A] WIDE: suster pucat itu berdiri miring di tengah bangsal, rambutnya menutupi wajah, kakinya gemetar | berdiri=0.8 · akhir=1.3 | rumble @Dia · musik hening |
| s14 | Aturannya udah nggak guna. Kakiku di atas kasur, tapi mukanya sekarang setinggi kasurku. | ① [A] CLOSE-UP: wajah pucat itu muncul pelan dari balik tepi kasur | guna=0.6 · akhir=1.2 | hit @mukanya · musik hening |
| s15 | [SUSTER NGESOT BISIK] "Yang ini kebesaran. Yang itu kekecilan." | ① [A] MEDIUM: wajahnya miring memandang selimut di kaki Vina, berbisik, mulutnya mengikuti suara | kebesaran=0.6 · akhir=1.0 | none · musik hening |
| s16 | Nenek ngelempar gelasnya ke jendela. Kacanya pecah, lampu jalan masuk. | ① [A] DARI BALIK BAHU: dari belakang Nenek, gelas melayang ke jendela yang tertutup triplek ② [@Kacanya] WIDE: cahaya jalan menerobos masuk membentuk garis di lantai | jendela=0.3 · akhir=0.5 | kaca pecah @pecah · musik hening |
| s17 | Kena cahaya, dia mundur. Dia cuma bisa di tempat gelap. | ① [A] CLOSE-UP: kaki pucat yang gemetar melangkah mundur menjauhi garis cahaya | mundur=0.5 · akhir=0.8 | none · musik hening |
| s18 | [NENEK] "Gensetnya di ujung lorong, Vin. Nyalain lampunya." | ① [A] MEDIUM: Nenek menggenggam tangan Vina dan berbicara tegas, mulutnya mengikuti suara | Vin=0.5 · akhir=0.7 | none · musik redup |
| s19 | Kalian jadi aku, pilih mana? Nyalain genset di ujung lorong, atau sembunyi di sini sampai pagi? | ① [B] WIDE: lorong gelap total, pintu ruang genset di ujungnya tepat di tengah ② [@sembunyi] MEDIUM: [A] kasur Nenek dengan garis cahaya jalan di sampingnya, kasurnya di tengah | mana=0.4 · akhir=0.6 | none · musik hening |

**Layar pilihan** (gambar freeze dengan efek detik)
- A: "NYALAIN / GENSET", menyala di kata "Nyalain"
- B: "SEMBUNYI / SAMPAI PAGI", menyala di kata "sembunyi"
- Kartu akhir: "TULIS A ATAU B DI KOMENTAR". Jangan menulis "suara terbanyak" atau "PILIHAN KALIAN"
- Lanjut: Part 5 (tamat)

**Caption:** Kakiku udah di atas kasur, tapi sekarang dia bisa berdiri. A nyalain genset, atau B sembunyi sampai pagi? (Cerita fiksi)
**Hashtag:** #ArsipGelap #ceritahoror #susterngesot #animasi3d
