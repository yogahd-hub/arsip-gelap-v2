# Angkat Kakimu (Part 2)

- **Premis:** Tidak ada dokter yang bisa menjelaskan kaki Pak Tono. Malam berikutnya kaki Vina terjulur sedikit dari kursi waktu ia ketiduran, dan jari dingin mengukur telapaknya. Rahasia dan ending ada di `angkat-kakimu-peta-seri.md`; jangan dibocorkan di caption atau sampul.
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
- **Yang baru di part ini:** Jari yang mengukur telapak kaki Vina, dan wajah suster ngesot dari dekat.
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
- **Judul sampul:** DIA LAGI / NYARI UKURAN / SIAPA?
- **Gambar sampul:** CLOSE-UP: jari pucat yang panjang menjengkal telapak kaki Vina yang terjulur dari kursi di dalam gelap
- **Watermark:** "Angkat Kakimu", "Part 2", dan "Arsip Gelap" sepanjang video

| Adegan | Narasi | Yang terlihat | Jeda | Efek |
| :--- | :--- | :--- | :--- | :--- |
| s01 | Kaki Pak Tono utuh, tapi nggak bisa berdiri. | ① [A] MEDIUM: dua perawat mengangkat Pak Tono ke ranjang, kakinya terkulai | utuh=0.4 · akhir=0.5 | none · musik redup |
| s02 | Namaku Vina. Di bangsal ini, tiap lampu mati, ada yang ngambil kaki orang. | ① [A] CLOSE-UP: Vina duduk memeluk lutut di kursi, matanya ke kolong ranjang | Vina=0.4 · akhir=0.5 | none · musik redup |
| s03 | Dokternya bingung. Katanya, sarafnya bagus, tulangnya juga bagus. | ① [A] WIDE: dokter memeriksa lutut Pak Tono dan menggeleng | bingung=0.4 · akhir=0.4 | none · musik normal |
| s04 | Persis kayak omongan dokter soal Nenek, tiga tahun lalu. | ① [A] DARI BALIK BAHU: dari belakang Vina, Nenek tidur di ranjangnya, kakinya diam di bawah selimut | Nenek=0.4 · akhir=0.8 | rumble @Nenek · musik redup |
| s05 | [VINA] "Nek, dulu waktu dirawat di sini, lampunya pernah mati?" | ① [A] MEDIUM: Vina membungkuk dan bertanya ke Nenek, mulutnya mengikuti suara | Nek=0.3 · akhir=0.6 | none · musik redup |
| s06 | [NENEK] "Pernah. Kaki Nenek waktu itu lagi di bawah." | ① [A] CLOSE-UP: Nenek menjawab sambil memandang langit-langit, mulutnya mengikuti suara | Pernah=0.6 · akhir=1.0 | none · musik hening |
| s07 | Kudatangi Suster Ratna. Kutanya, itu siapa yang di bawah? | ① [A] WIDE: Vina berdiri di depan meja jaga, Suster Ratna tetap duduk bersila | Ratna=0.3 · akhir=0.5 | none · musik redup |
| s08 | [SUSTER RATNA] "Dulu perawat sini. Ketinggalan waktu bangsal lama ditutup, padahal dia nggak bisa jalan." | ① [A] MEDIUM: Suster Ratna berbicara pelan ke Vina, mulutnya mengikuti suara ② [@bangsal] CLOSE-UP: [B] pintu besi bangsal lama yang dirantai di ujung lorong | sini=0.5 · akhir=0.8 | none · musik redup |
| s09 | Makanya dia nyari kaki. Sepasang aja. Tapi sampai sekarang belum ada yang pas. | ① [B] DARI BAWAH: lorong kosong, di lantainya ada bekas seretan panjang yang mengilap | aja=0.5 · akhir=0.8 | none · musik hening |
| s10 | Malam itu aku nggak mau tidur. Kakiku kulipat, kuikat pakai selimut. | ① [A] MEDIUM: Vina melilitkan selimut ke kakinya yang terlipat di kursi | tidur=0.3 · akhir=0.5 | none · musik redup |
| s11 | Tapi jam tiga, aku ketiduran juga. Selimutnya lepas. | ① [A] WIDE: Vina tertidur di kursi, selimutnya merosot ② [@aku] CLOSE-UP: satu kakinya terjulur pelan melewati tepi kursi | juga=0.4 · akhir=0.8 | none · musik hening |
| s12 | Aku kebangun gara-gara dingin. Lampunya udah mati. | ① [A] MEDIUM: mata Vina terbuka di dalam gelap, ia tidak bergerak | dingin=0.5 · akhir=1.0 | none · musik hening |
| s13 | Ada jari dingin di telapak kakiku. | ① [A] CLOSE-UP: ujung jari pucat menempel di tumit Vina | akhir=1.4 | none · musik hening |
| s14 | Jarinya jalan. Dari tumit, pelan-pelan, sampai ke jempol. | ① [A] DARI BAWAH: jari itu merayap di sepanjang telapak kaki Vina ② [@pelan-pelan] MEDIUM: wajah Vina membeku, air matanya turun | jalan=0.5 · tumit=0.3 · akhir=1.0 | none · musik hening |
| s15 | Dia lagi ngukur. Satu jengkal, persis dari ujung ke ujung. | ① [A] CLOSE-UP: tangan pucat terbentang sejengkal, pas menutup telapak kaki Vina | ngukur=0.6 · akhir=1.0 | none · musik hening |
| s16 | Terus dia ngangkat muka. Buat pertama kalinya, dia ngelihat aku. | ① [A] DARI ATAS: wajah pucat suster ngesot mendongak dari lantai, rambutnya tersibak, memandang Vina | muka=0.7 · akhir=1.0 | hit @ngangkat · musik hening |
| s17 | [SUSTER NGESOT BISIK] "Pas. Ini yang pas." | ① [A] CLOSE-UP: bibir pucatnya bergerak sambil tersenyum ke Vina, mulutnya mengikuti suara | akhir=1.6 | none · musik hening |
| s18 | Kutarik kakiku sekuat tenaga. Lampunya nyala. Dia udah nggak ada. | ① [A] MEDIUM: Vina menarik kakinya ke dada, lampu neon menyala | tenaga=0.5 · nyala=0.4 · akhir=0.6 | lampu nyala @nyala · musik hening |
| s19 | Tapi di telapakku ada bekasnya. Lima jari, biru. | ① [A] CLOSE-UP: telapak kaki Vina dengan lima bekas jari kebiruan | bekasnya=0.5 · akhir=1.0 | none · musik hening |
| s20 | Kalian jadi aku, pilih mana? Bawa Nenek keluar malam ini, atau bertahan di kursi sampai pagi? | ① [B] WIDE: lorong panjang menuju pintu keluar, lampunya berkedip, pintunya tepat di tengah ② [@bertahan] MEDIUM: [A] kursi Vina di samping ranjang Nenek, kursinya di tengah | mana=0.4 · akhir=0.6 | none · musik hening |

**Layar pilihan** (gambar freeze dengan efek detik)
- A: "BAWA NENEK / KELUAR", menyala di kata "Bawa"
- B: "BERTAHAN / SAMPAI PAGI", menyala di kata "bertahan"
- Kartu akhir: "TULIS A ATAU B DI KOMENTAR". Jangan menulis "suara terbanyak" atau "PILIHAN KALIAN"
- Lanjut: Part 3

**Caption:** Satu jengkal, terus dia bilang pas. A bawa Nenek keluar malam ini, atau B bertahan sampai pagi? (Cerita fiksi)
**Hashtag:** #ArsipGelap #ceritahoror #susterngesot #animasi3d
