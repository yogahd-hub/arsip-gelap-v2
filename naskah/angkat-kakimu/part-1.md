# Angkat Kakimu (Part 1)

- **Premis:** Vina menjaga neneknya yang lumpuh di bangsal rumah sakit tua. Perawat malam memberi satu aturan: kalau lampu mati, kaki harus naik. Seorang penunggu pasien tidak menurut. Rahasia dan ending ada di `angkat-kakimu-peta-seri.md`; jangan dibocorkan di caption atau sampul.
- **Mood:** horor
- **Gaya suara:** narator wanita muda, Vina menceritakan pengalamannya sendiri ke teman; suara penuh, jelas, tidak berbisik, tempo sedang. Suara Google TTS: Achernar. Tanpa efek. `vo_style` sama dengan `ibu_pulang1`, umur diganti 22 dan ditambah "bersuara cerah dan agak tinggi" (tanpa itu rekaman Jangan Berhenti Nari Part 3 terlalu rendah 17 kali)
- **Aturan rekaman:** seluruh narasi direkam SATU kali utuh (tanpa `vo_bagian`), nada sekitar 200 Hz (selisih paling jauh 5%), laju 2,2-2,5 kata per detik, 10 rekaman
- **Suara tokoh:**
  - VINA: suara narator yang sama (Achernar), hanya untuk kalimat berlabel
  - SUSTER RATNA: wanita, 45 tahun, tenang dan lelah, bicara pendek. Suara Google TTS: Aoede. Tanpa efek
  - NENEK: wanita, 72 tahun, tua, hangat, sedikit serak, tegas waktu genting. Suara Google TTS: Gacrux, nada diturunkan sedikit. Tanpa efek
  - PAK TONO: pria, 55 tahun, santai, agak ngantuk. Suara Google TTS: Algenib. Tanpa efek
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
- **Yang baru di part ini:** Semua tokoh dan tempat dasar, bunyi seretan, dan suster ngesot yang baru terlihat sebagian.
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
- **Judul sampul:** KENAPA KAKINYA / HARUS NAIK?
- **Gambar sampul:** DARI BAWAH: kolong ranjang rumah sakit yang gelap, tangan pucat terulur ke arah sepasang kaki yang menapak di lantai
- **Watermark:** "Angkat Kakimu", "Part 1", dan "Arsip Gelap" sepanjang video

| Adegan | Narasi | Yang terlihat | Jeda | Efek |
| :--- | :--- | :--- | :--- | :--- |
| s01 | Di rumah sakit ini, kalau lampunya mati, angkat kakimu. | ① [A] WIDE: bangsal tua berderet ranjang besi, lampu neon berkedip ② [@kalau] CLOSE-UP: sepasang kaki bersandal kuning terangkat dari lantai | akhir=0.6 | none · musik redup |
| s02 | Jangan nanya kenapa. Itu kata Suster Ratna, perawat jaga malamnya. | ① [A] MEDIUM: Suster Ratna duduk bersila di kursi jaganya, memandang Vina dengan serius | kenapa=0.4 · akhir=0.4 | none · musik redup |
| s03 | Namaku Vina. Aku lagi nungguin Nenek, yang udah tiga tahun nggak bisa jalan. | ① [A] WIDE: Vina duduk di kursi di samping ranjang Nenek, menyuapinya ② [@Nenek] CLOSE-UP: kaki Nenek yang diam di bawah selimut | Vina=0.4 · akhir=0.4 | none · musik normal |
| s04 | Lumpuhnya aneh. Dokter bilang kakinya sehat, nggak ada yang rusak. | ① [A] DARI BALIK BAHU: dari belakang Vina, tangannya memijat kaki Nenek pelan-pelan | aneh=0.4 · akhir=0.5 | none · musik normal |
| s05 | [NENEK] "Nenek nggak suka di sini, Vin. Dulu juga dirawat di sini." | ① [A] MEDIUM: Nenek memegang tangan Vina dan berbicara pelan, mulutnya mengikuti suara | Vin=0.4 · akhir=0.5 | none · musik redup |
| s06 | Terus kuperhatiin satu hal. Semua orang di bangsal ini duduknya sama. | ① [A] DARI ATAS: para penunggu pasien duduk di kursi masing-masing ② [@orang] WIDE: semua kaki mereka terlipat di atas kursi, tidak ada yang menapak | hal=0.3 · akhir=0.5 | none · musik redup |
| s07 | Kakinya di atas kursi semua. Nggak ada satu pun yang nyentuh lantai. | ① [A] DARI BAWAH: lantai tegel kosong di sepanjang bangsal, sandal-sandal berjajar tanpa pemilik | semua=0.4 · akhir=0.6 | none · musik redup |
| s08 | Kecuali Pak Tono. Dia baru datang sore itu, nungguin istrinya. | ① [A] MEDIUM: Pak Tono duduk santai di kursi seberang, kedua kakinya selonjor di lantai | Tono=0.4 · akhir=0.4 | none · musik normal |
| s09 | [SUSTER RATNA] "Kakinya dinaikin, Pak." [PAK TONO] "Ah, biarin, Sus. Pegel." | ① [A] DARI BALIK BAHU: dari belakang Pak Tono, Suster Ratna berbicara kepadanya, mulutnya mengikuti suara ② [@Ah] MEDIUM: Pak Tono menjawab sambil mengibaskan tangan, mulutnya mengikuti suara | Pak=0.4 · akhir=0.5 | none · musik redup |
| s10 | Jam satu malam, lampunya mati. Semua kaki langsung naik. | ① [A] WIDE: lampu neon padam satu per satu, tinggal cahaya biru dari jendela ② [@Semua] CLOSE-UP: Vina menarik kedua kakinya ke atas kursi, sandal kuningnya tertinggal di lantai | mati=0.7 · akhir=0.9 | lampu padam @mati · musik hening |
| s11 | Terus dari ujung bangsal, ada yang nyeret. Pelan. Berhenti. Nyeret lagi. | ① [A] MEDIUM: mata Vina mencari ke ujung bangsal yang gelap ② [@Pelan] DARI ATAS: lantai bangsal, bayangan rendah bergerak di antara ranjang | nyeret=0.6 · Berhenti=0.6 · akhir=1.0 | seretan @nyeret · musik hening |
| s12 | Ada tangan megang kaki ranjang. Terus badannya ikut, nempel di lantai. | ① [A] CLOSE-UP: jari pucat menggenggam kaki ranjang besi ② [@badannya] DARI BAWAH: seragam perawat putih kusam terseret masuk ke kolong ranjang | ranjang=0.6 · akhir=1.0 | seretan @Terus · musik hening |
| s13 | Dia lewat persis di bawah kursiku. | ① [A] DARI ATAS: rambut hitam panjang dan punggung berseragam putih meluncur pelan di bawah kursi Vina | akhir=1.2 | none · musik hening |
| s14 | Sandalku disentuh. Dibalik. Terus ditaruh lagi, rapi banget. | ① [A] CLOSE-UP: jari pucat membalik sandal kuning, lalu menatanya berdampingan | disentuh=0.5 · Dibalik=0.5 · akhir=0.9 | none · musik hening |
| s15 | Kayak orang yang lagi nyari ukuran. | ① [A] MEDIUM: Vina menutup mulut dengan kedua tangan, matanya ke bawah | akhir=1.0 | none · musik hening |
| s16 | Terus dia belok. Ke kursi Pak Tono. Kaki Pak Tono masih di lantai. | ① [A] WIDE: bayangan rendah merayap ke arah kursi seberang ② [@Ke] DARI BAWAH: kaki Pak Tono bersandal jepit, tangan pucat mendekatinya dari gelap | belok=0.5 · akhir=1.2 | hit @Ke · musik hening |
| s17 | Aku mau teriak. Tapi lampunya keburu nyala. | ① [A] MEDIUM: Vina membuka mulut, lampu neon menyala tiba-tiba di wajahnya | teriak=0.4 · akhir=0.9 | lampu nyala @nyala · musik hening |
| s18 | Nggak ada siapa-siapa. Pak Tono baru bangun, terus mau berdiri. | ① [A] WIDE: bangsal terang dan kosong, Pak Tono menguap di kursinya | siapa-siapa=0.5 · akhir=0.6 | none · musik hening |
| s19 | [PAK TONO] "Mbak, kok kaki saya nggak kerasa, ya?" | ① [A] CLOSE-UP: Pak Tono menepuk pahanya dengan bingung, berbicara ke Vina, mulutnya mengikuti suara ② [setelah kata terakhir, selama jeda akhir] DARI BAWAH: di kolong ranjang di belakangnya, wajah pucat suster itu tersenyum di dalam gelap | akhir=2.2 | hit @ya · musik hening |

**Layar pilihan:** tidak ada. Pilihan A/B mulai di Part 2.

**Caption:** Di rumah sakit ini, kalau lampunya mati, kakimu harus naik. Kaki kalian sekarang di mana? (Cerita fiksi)
**Hashtag:** #ArsipGelap #ceritahoror #susterngesot #animasi3d
