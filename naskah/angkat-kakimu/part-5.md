# Angkat Kakimu (Part 5, tamat)

- **Premis:** Vina menyusuri lorong gelap dengan kursi roda supaya kakinya tidak menyentuh lantai. Tuas gensetnya terlalu tinggi, jadi ia harus berdiri. Lampu menyala dan semua orang bisa jalan lagi, kecuali Vina. Rahasia dan ending ada di `angkat-kakimu-peta-seri.md`; jangan dibocorkan di caption atau sampul.
- **Mood:** horor
- **Gaya suara:** narator wanita muda, Vina menceritakan pengalamannya sendiri ke teman; suara penuh, jelas, tidak berbisik, tempo sedang. Suara Google TTS: Achernar. Tanpa efek. `vo_style` sama dengan `ibu_pulang1`, umur diganti 22 dan ditambah "bersuara cerah dan agak tinggi" (tanpa itu rekaman Jangan Berhenti Nari Part 3 terlalu rendah 17 kali)
- **Aturan rekaman:** seluruh narasi direkam SATU kali utuh (tanpa `vo_bagian`), nada sekitar 200 Hz (selisih paling jauh 5%), laju 2,2-2,5 kata per detik, 10 rekaman
- **Suara tokoh:**
  - VINA: suara narator yang sama (Achernar), hanya untuk kalimat berlabel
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
- **Yang baru di part ini:** Ruang genset, Nenek yang berjalan, dan sepasang sandal kuning yang keluar gerbang.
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
- **Judul sampul:** SANDAL / KUNINGNYA / KE MANA?
- **Gambar sampul:** WIDE: lorong gelap, Vina di kursi roda memutar rodanya dengan tangan, di belakangnya suster pucat berjalan miring mengejar
- **Watermark:** "Angkat Kakimu", "Part 5", dan "Arsip Gelap" sepanjang video

| Adegan | Narasi | Yang terlihat | Jeda | Efek |
| :--- | :--- | :--- | :--- | :--- |
| s01 | Lantainya nggak boleh kusentuh. Jadi kupakai kursi roda. | ① [B] WIDE: Vina duduk bersila di kursi roda, memutar rodanya dengan tangan di lorong gelap | kusentuh=0.4 · akhir=0.5 | roda meluncur @kursi · musik hening |
| s02 | Namaku Vina. Gensetnya di ujung lorong, dan di belakangku, dia lagi belajar jalan. | ① [B] CLOSE-UP: wajah Vina tegang, keringat di dahinya, HP menyala di pangkuannya | Vina=0.4 · akhir=0.5 | none · musik hening |
| s03 | Langkahnya nggak rata. Satu nyeret, satu napak. Makin lama makin lancar. | ① [B] DARI BAWAH: sepasang kaki pucat melangkah timpang di lantai ② [@Satu] MEDIUM: siluet tinggi berseragam putih berjalan miring di lorong | rata=0.4 · akhir=0.7 | langkah timpang @Satu · musik hening |
| s04 | Tanganku udah perih. Rodanya kuputar terus, nggak berani nengok. | ① [B] CLOSE-UP: telapak tangan Vina mendorong roda berulang-ulang | perih=0.3 · akhir=0.4 | none · musik hening |
| s05 | Terus langkahnya jadi cepat. Dia udah bisa lari. | ① [B] WIDE: Vina di depan dengan kursi roda, sosok putih itu berlari di belakangnya | cepat=0.6 · akhir=0.7 | langkah cepat @cepat · musik hening |
| s06 | Aku masuk ruang genset. Pintunya kubanting, kuganjal pakai kursi roda. | ① [C] MEDIUM: kursi roda menerobos pintu, Vina menariknya sampai tertutup ② [@kubanting] CLOSE-UP: punggung kursi roda menempel menahan pintu besi | genset=0.3 · akhir=0.5 | pintu besi @kubanting · musik hening |
| s07 | Tuasnya ada. Di tembok, tinggi. Dari kursi, tanganku nggak nyampe. | ① [C] DARI BAWAH: tuas besi merah di dinding, jauh di atas kepala Vina ② [@Dari] MEDIUM: tangan Vina terulur, kurang sejengkal dari tuas | ada=0.3 · tinggi=0.5 · akhir=0.8 | none · musik hening |
| s08 | Kurang sejengkal aja. Aku harus berdiri. | ① [C] CLOSE-UP: mata Vina turun dari tuas ke lantai yang gelap | aja=0.7 · akhir=1.2 | none · musik hening |
| s09 | Di luar nggak ada suara apa-apa. Kukira dia udah pergi. | ① [C] WIDE: ruang genset yang gelap, Vina di tengah, celah bawah pintunya kosong | apa-apa=0.5 · akhir=1.2 | none · musik hening |
| s10 | Kupikir, cuma sedetik. Kutaruh kakiku di lantai. | ① [C] DARI BAWAH: kedua kaki Vina bersandal kuning turun pelan, lalu menapak | sedetik=0.6 · akhir=0.8 | none · musik hening |
| s11 | Tuasnya kena. Dan di pergelangan kakiku, ada yang dingin. | ① [C] MEDIUM: jari Vina menggenggam tuas ② [@pergelangan] DARI BAWAH: dari kolong mesin genset, dua tangan pucat melingkari pergelangan kakinya | kena=0.5 · akhir=1.0 | hit @dingin · musik hening |
| s12 | [SUSTER NGESOT BISIK] "Pas. Ini yang pas." | ① [C] CLOSE-UP: wajah pucatnya di dekat lantai tersenyum memandang kaki Vina, mulutnya mengikuti suara | akhir=1.3 | none · musik hening |
| s13 | Tuasnya langsung kutarik. Semua lampu nyala. | ① [C] DARI ATAS: Vina menarik tuas ke bawah dengan seluruh berat badannya ② [@kutarik] WIDE: [B] lampu lorong menyala beruntun sampai ke ujung | kutarik=0.4 · akhir=1.0 | genset nyala @nyala · musik hening |
| s14 | Dia hilang. Di lantai cuma ada seragamnya, kosong. | ① [C] CLOSE-UP: seragam perawat putih kusam tergeletak kempis di lantai | hilang=0.6 · akhir=0.9 | none · musik redup |
| s15 | Terus dari bangsal, aku dengar orang teriak. Teriak seneng. | ① [C] MEDIUM: Vina duduk bersandar di lantai dekat mesin, menoleh ke pintu, mulai tersenyum | bangsal=0.3 · akhir=0.6 | none · musik redup |
| s16 | Pak Tono udah bisa berdiri. Deni juga. Suster Ratna lari nyariin aku. | ① [A] WIDE: bangsal terang, Pak Tono berdiri memeluk Deni ② [@Deni] MEDIUM: [B] Suster Ratna berlari di lorong dengan wajah lega | berdiri=0.3 · akhir=0.5 | none · musik normal |
| s17 | Terus di belakangnya, ada yang jalan pelan-pelan, sambil megang tembok. Nenek. | ① [B] DARI BAWAH: kaki tua tanpa alas melangkah hati-hati di lantai lorong ② [@sambil] WIDE: Nenek berjalan sendiri sambil menangis dan tertawa | tembok=0.6 · akhir=1.0 | none · musik normal |
| s18 | [NENEK] "Vin, lihat! Nenek bisa jalan, Vin!" | ① [C] CLOSE-UP: Nenek di ambang pintu berbicara ke Vina dengan bahagia, mulutnya mengikuti suara | lihat=0.3 · akhir=0.7 | none · musik normal |
| s19 | Aku ketawa, aku nangis. Aku mau berdiri, mau meluk dia. | ① [C] MEDIUM: Vina tertawa sambil menangis, kedua tangannya menekan lantai untuk bangun | nangis=0.3 · akhir=0.8 | none · musik normal |
| s20 | Kakiku nggak mau. | ① [C] CLOSE-UP: kedua kaki Vina tergeletak diam di lantai, tanpa sandal | akhir=1.6 | none · musik hening |
| s21 | [NENEK] "Vin, sandal kamu ke mana?" | ① [C] MEDIUM: senyum Nenek memudar, ia memandang kaki Vina dan bertanya, mulutnya mengikuti suara ② [setelah kata terakhir, selama jeda akhir] DARI BAWAH: [D] pagi di gerbang rumah sakit, sepasang kaki pucat bersandal kuning berjalan keluar dengan langkah ringan | akhir=3.4 | langkah sandal @mana · musik hening |

**Layar pilihan:** tidak ada.
**Kartu akhir:** "TAMAT", 3 detik

**Caption:** Akhirnya lampunya nyala, dan semua orang bisa jalan lagi. Part terakhir Angkat Kakimu. (Cerita fiksi)
**Hashtag:** #ArsipGelap #ceritahoror #susterngesot #animasi3d
