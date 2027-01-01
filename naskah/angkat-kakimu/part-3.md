# Angkat Kakimu (Part 3)

- **Premis:** Vina membawa Nenek keluar dengan kursi roda dibantu Deni, anak Pak Tono. Lampu lorong padam satu per satu dari belakang. Tiap mengambil kaki orang, suster itu jadi makin tinggi. Rahasia dan ending ada di `angkat-kakimu-peta-seri.md`; jangan dibocorkan di caption atau sampul.
- **Mood:** horor
- **Gaya suara:** narator wanita muda, Vina menceritakan pengalamannya sendiri ke teman; suara penuh, jelas, tidak berbisik, tempo sedang. Suara Google TTS: Achernar. Tanpa efek. `vo_style` sama dengan `ibu_pulang1`, umur diganti 22 dan ditambah "bersuara cerah dan agak tinggi" (tanpa itu rekaman Jangan Berhenti Nari Part 3 terlalu rendah 17 kali)
- **Aturan rekaman:** seluruh narasi direkam SATU kali utuh (tanpa `vo_bagian`), nada sekitar 200 Hz (selisih paling jauh 5%), laju 2,2-2,5 kata per detik, 10 rekaman
- **Suara tokoh:**
  - VINA: suara narator yang sama (Achernar), hanya untuk kalimat berlabel
  - DENI: pria, 26 tahun, percaya diri, lalu ketakutan. Suara Google TTS: Puck. Tanpa efek
  - NENEK: wanita, 72 tahun, tua, hangat, sedikit serak, tegas waktu genting. Suara Google TTS: Gacrux, nada diturunkan sedikit. Tanpa efek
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
- **Yang baru di part ini:** Deni, kursi roda yang meluncur di lorong, dan suster ngesot yang mulai berlutut.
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
- **Judul sampul:** KENAPA DIA / MAKIN LAMA / MAKIN TINGGI?
- **Gambar sampul:** WIDE: lorong rumah sakit gelap, Vina berdiri di pijakan belakang kursi roda Nenek, di belakang mereka suster pucat merayap mendekat
- **Watermark:** "Angkat Kakimu", "Part 3", dan "Arsip Gelap" sepanjang video

| Adegan | Narasi | Yang terlihat | Jeda | Efek |
| :--- | :--- | :--- | :--- | :--- |
| s01 | Malam itu juga, Nenek kubawa pakai kursi roda. | ① [A] WIDE: Vina mendorong kursi roda Nenek keluar dari bangsal, terlihat dari depan | akhir=0.5 | none · musik redup |
| s02 | Namaku Vina. Ada yang bilang kakiku pas, dan aku nggak mau nunggu dia balik. | ① [B] CLOSE-UP: kaki Vina bersandal kuning melangkah cepat di lantai lorong | Vina=0.4 · akhir=0.5 | none · musik redup |
| s03 | Yang bantuin aku Deni, anaknya Pak Tono. Badannya gede, orangnya nekat. | ① [B] MEDIUM: Deni berjalan di samping kursi roda membawa tas dan senter | Tono=0.3 · akhir=0.4 | none · musik normal |
| s04 | [DENI] "Lorongnya cuma lima puluh meter, Mbak. Lari bentar juga sampai." | ① [B] DARI BALIK BAHU: dari belakang Vina, Deni menunjuk pintu keluar yang jauh, mulutnya mengikuti suara | Mbak=0.3 · akhir=0.5 | none · musik redup |
| s05 | Baru setengah jalan, lampu paling belakang mati. | ① [B] WIDE: lorong di belakang mereka, lampu paling ujung padam ② [@lampu] CLOSE-UP: Vina menoleh ke belakang | akhir=0.9 | lampu padam @mati · musik hening |
| s06 | Terus yang di depannya. Terus yang di depannya lagi. | ① [B] DARI BAWAH: lampu langit-langit padam satu per satu, gelapnya merayap mendekat | akhir=0.8 | lampu padam @lagi · musik hening |
| s07 | Gelapnya ngejar kami. Di dalam gelap itu, ada yang nyeret, cepat. | ① [B] MEDIUM: tangan Vina mencengkeram pegangan kursi roda, ia mempercepat langkah ② [@itu] WIDE: bayangan rendah meluncur di lantai di tepi gelap | kami=0.5 · akhir=0.7 | seretan cepat @nyeret · musik hening |
| s08 | [NENEK] "Vin, naik! Kakimu naikin ke kursi Nenek!" | ① [B] CLOSE-UP: Nenek menoleh dan berteriak ke Vina, mulutnya mengikuti suara | naik=0.3 · akhir=0.4 | none · musik hening |
| s09 | Aku lompat ke besi di belakang kursinya. Kursinya jalan sendiri, meluncur. | ① [B] DARI BAWAH: kedua kaki Vina naik ke pijakan besi, rodanya berputar cepat ② [@Kursinya] WIDE: kursi roda meluncur di lorong membawa mereka berdua | akhir=0.5 | roda meluncur @meluncur · musik hening |
| s10 | Lampu di atas kami mati. Dia lewat di bawah rodanya. | ① [B] DARI ATAS: gelap menutup, rambut panjang dan seragam putih meluncur melewati roda | mati=0.6 · akhir=1.0 | seretan cepat @Dia · musik hening |
| s11 | Aku aman. Nenek aman. Tapi Deni masih lari di belakang. | ① [B] MEDIUM: Vina menoleh ke belakang sambil berpegangan, matanya melebar | akhir=0.5 | none · musik hening |
| s12 | [DENI] "Mbak! Ada yang megang kaki saya!" | ① [B] CLOSE-UP: wajah Deni ketakutan, berbicara ke arah Vina, mulutnya mengikuti suara ② [@Ada] DARI BAWAH: dua tangan pucat melingkari pergelangan kakinya | Mbak=0.4 · akhir=0.9 | hit @megang · musik hening |
| s13 | Dia langsung jatuh, kayak talinya diputus. | ① [B] WIDE: Deni ambruk ke lantai, senternya menggelinding dan menyorot dinding | akhir=1.0 | benda jatuh @jatuh · musik hening |
| s14 | Senternya nyorot tembok. Ada bayangan di situ. Bayangannya naik. | ① [B] CLOSE-UP: senter tergeletak di lantai, sinarnya ke tembok ② [@bayangan] MEDIUM: bayangan seorang perempuan di tembok memanjang ke atas | tembok=0.5 · situ=0.5 · akhir=1.0 | none · musik hening |
| s15 | Tadi dia cuma bisa ngesot. Sekarang dia udah berlutut. | ① [B] DARI BALIK BAHU: dari belakang Vina, suster itu berlutut tegak di tengah lorong, rambutnya menutupi wajah | ngesot=0.7 · akhir=1.2 | rumble @berlutut · musik hening |
| s16 | Tiap ngambil kaki orang, dia makin kuat. Makin tinggi. | ① [B] CLOSE-UP: lutut pucatnya menapak di lantai, lalu bergeser maju | kuat=0.5 · akhir=0.7 | none · musik hening |
| s17 | Berarti satu orang lagi, dia bisa berdiri. | ① [B] MEDIUM: wajah Vina, napasnya tersengal, matanya tidak lepas dari sosok itu | akhir=1.2 | none · musik hening |
| s18 | Lampunya nyala lagi. Deni udah pingsan. Pintu keluar tinggal dua puluh meter. | ① [B] WIDE: lampu menyala, Deni terbaring di lantai, pintu keluar terlihat di ujung ② [@Pintu] CLOSE-UP: lampu di atas pintu keluar berkedip-kedip | lagi=0.4 · pingsan=0.3 · akhir=0.5 | lampu nyala @nyala · musik hening |
| s19 | Kalian jadi aku, pilih mana? Balik ke bangsal bawa Deni, atau terus lari ke pintu keluar? | ① [B] MEDIUM: Deni terbaring di lantai, pintu bangsal yang terang di belakangnya tepat di tengah ② [@terus] WIDE: pintu keluar di ujung lorong yang lampunya berkedip, tepat di tengah | mana=0.4 · akhir=0.6 | none · musik hening |

**Layar pilihan** (gambar freeze dengan efek detik)
- A: "BALIK / KE BANGSAL", menyala di kata "Balik"
- B: "TERUS KE / PINTU KELUAR", menyala di kata "terus"
- Kartu akhir: "TULIS A ATAU B DI KOMENTAR". Jangan menulis "suara terbanyak" atau "PILIHAN KALIAN"
- Lanjut: Part 4

**Caption:** Tiap ngambil kaki orang, dia makin tinggi. A balik ke bangsal, atau B terus ke pintu keluar? (Cerita fiksi)
**Hashtag:** #ArsipGelap #ceritahoror #susterngesot #animasi3d
