# Jangan Lihat Punggungnya (Part 3)

- **Premis:** Nisa pindah ke kamar Dewi dan mengira sudah aman. Punggungnya terus dingin. Tengah malam siulan itu terdengar dari sebelahnya sendiri, dan semua penghuni keluar dari kamar. Rahasia dan ending ada di `jangan-lihat-punggungnya-peta-seri.md`; jangan dibocorkan di caption atau sampul.
- **Mood:** horor
- **Gaya suara:** narator wanita muda, Nisa menceritakan pengalamannya sendiri ke teman; suara penuh, jelas, tidak berbisik, tempo sedang. Suara Google TTS: Achernar. Tanpa efek. `vo_style` sama dengan `ibu_pulang1`, umur diganti 22
- **Aturan rekaman:** seluruh narasi direkam SATU kali utuh (tanpa `vo_bagian`), nada sekitar 200 Hz (selisih paling jauh 5%), laju 2,2-2,5 kata per detik, 10 rekaman
- **Suara tokoh:**
  - NISA: suara narator yang sama (Achernar), hanya untuk kalimat berlabel
  - DEWI: wanita, 26 tahun, suaranya lelah dan pelan. Suara Google TTS: Kore. Tanpa efek
  - DEWI BISIK: suara Dewi yang sama, berbisik sedih
- **Tokoh** (sama di semua part):
  - Nisa: wanita, 22 tahun, Jawa, badan sedang, wajah bulat, rambut hitam sebahu, sweter kuning mustard, celana kain abu-abu tua. Di dalam kos tanpa alas kaki
  - Sekar: wanita, 23 tahun, Jawa, badan langsing, rambut hitam panjang sampai pinggang yang digerai ke punggung, daster batik merah tua. **Wujud asli (mulai Part 4 s17): SUNDEL BOLONG yang langsung dikenali.** Gaun putih panjang kusam sampai lantai, rambut hitam panjang menutupi wajah, kulit pucat, lubang besar di punggung
  - Dewi: wanita, 26 tahun, badan sedang, rambut hitam diikat, jaket abu-abu tebal yang tidak pernah dilepas, celana hitam
  - Yuli: wanita, 24 tahun, badan kecil, rambut hitam pendek, kaus putih gading, rok panjang cokelat. Tidak berbicara
  - Bu Ratmi: wanita, 55 tahun, badan agak gemuk, rambut beruban disanggul, kebaya cokelat, kain batik
  - Rara (hanya Part 5): gadis, 17 tahun, mirip Nisa, rambut dikuncir, jaket merah muda, celana panjang jins, sepatu putih
- **Tempat** (sama di semua part, tidak ada tempat lain):
  - A: lorong kos tua 2x9 meter, lantai tegel bermotif, dinding hijau pudar dengan panel kayu di bawah, lima pintu kayu bernomor, cermin setinggi orang di ujung lorong tertutup kain cokelat, satu bohlam kuning; lorong menyambung ke ruang tengah kecil dengan meja makan, tiga kursi kayu, dan sudut dapur
  - B: kamar kos 3x3 meter, kasur di dipan rendah, lemari kecil, kursi kayu, kipas langit-langit, satu pintu, satu jendela bergorden. Kamar Dewi dan kamar Bu Ratmi memakai ruangan yang sama dengan perabot dan warna yang ditukar
  - C: halaman depan kos, gerbang besi, teras kecil dengan bangku menempel ke tembok
- **Yang baru di part ini:** Kamar Dewi (kamar Nisa yang diubah perabot dan warnanya), selimut, dan koyo.
- **Aturan cerita di gambar (penting):**
  - Lubang punggung: rongga oval gelap dan kosong, tepinya tidak rata. Di sekeliling tepi dan kain bajunya ada BERCAK DARAH KERING: merah tua kecokelatan hampir hitam, kusam, meresap ke kain, bentuknya tidak beraturan. Jangan merah terang, mengilap, atau kental seperti saus. Darahnya tidak menetes atau mengalir. TANPA daging, tulang, atau organ
  - Banyaknya bercak: Sekar jelas (di daster merah tua dibuat lebih gelap dari kainnya; di gaun putih sundel bolong paling terlihat, melebar dari tepi lubang ke bawah), Dewi tipis di tepi robekan jaket, Nisa tipis dan hanya di shot terakhir Part 5. Bercak tidak boleh terlihat dari depan sebelum lubangnya dibuka naskah
  - Punggung Sekar, Dewi, dan Yuli tidak boleh terlihat di gambar sebelum naskah membukanya. Mereka selalu menghadap Nisa, bersandar ke tembok, atau berjalan mundur
  - Punggung Nisa terlihat utuh satu kali di Part 1 s13. **Mulai Part 2 s16, punggung Nisa tidak boleh terlihat sama sekali** sampai shot terakhir Part 5. Bidikan DARI BALIK BAHU Nisa hanya memuat kepala dan bahunya
  - Bunyi khas "siulan": angin lewat mulut botol, nada rendah dan pelan. Dibuat sekali di Part 1, lalu berkas yang sama dipakai di semua part. Makin dekat, makin keras
- **Aturan gambar:**
  - Remang, agak pudar, bayangan biru kehijauan, lampu kuning kecil. Jangan memakai `"nada": "hangat"`. Wajah, tangan, dan hantunya tetap terbaca di HP
  - Narasi adalah suara di atas gambar. Mulut Nisa DIAM saat narasi dan hanya bergerak di kalimat berlabel `[NISA]`. Pakai `"narator_tokoh": "NISA"`; `"mulut": true` hanya di shot yang ada dialognya
  - Tidak ada tokoh yang menatap kamera. Arah pandang ditulis di tiap shot
  - Satu shot paling lama 4 detik, dan selalu ada satu gerakan yang terlihat
  - Kaki, lutut, dan betis tidak boleh menembus perabot. Duduk di kursi memakai `duduk_tepi`
  - Bergegas memakai `walk` yang dipercepat, bukan `run-stealth` atau `jog`
  - Tangan memakai `tangan.py`, badan memakai `pose.py`. Perabot dari episode lama, tanpa aset bergaya kartun
  - Ukuran file akhir di bawah 100 MB
- **Judul sampul:** SIAPA LAGI / YANG PUNGGUNGNYA / BOLONG?
- **Gambar sampul:** DARI ATAS: Nisa dan Dewi berbaring berhadapan di satu kasur, tangan Nisa memegang selimut di balik punggung Dewi, wajah Nisa ketakutan
- **Watermark:** "Jangan Lihat Punggungnya", "Part 3", dan "Arsip Gelap" sepanjang video

| Adegan | Narasi | Yang terlihat | Jeda | Efek |
| :--- | :--- | :--- | :--- | :--- |
| s01 | Kamar Dewi cuma dua pintu dari kamarku. | ① [A] WIDE: lorong gelap, pintu kamar Nisa terbuka sedikit, pintu kamar tiga terlihat di ujung | akhir=0.7 | none · musik hening |
| s02 | Namaku Nisa. Penghuni kos ini ada yang punggungnya bolong, dan aku sudah terlanjur lihat. | ① [A] CLOSE-UP: wajah Nisa dari samping melongok ke lorong ② [@punggungnya] MEDIUM: kilas balik pantulan punggung Sekar di cermin | akhir=0.5 | none · musik redup |
| s03 | Aku lari di lorong tanpa alas kaki. Siulannya kedengeran dari arah dapur. | ① [A] DARI BAWAH: kaki Nisa yang telanjang melangkah cepat di lantai tegel (`walk` dipercepat) ② [@Siulannya] WIDE: Nisa menoleh ke dapur yang gelap sambil terus berjalan, terlihat dari depan | akhir=0.5 | siulan jauh @Siulannya · musik hening |
| s04 | Dewi narik aku masuk, terus ngunci pintunya. [DEWI] "Kamu dingin banget, Nis." | ① [B] MEDIUM: Dewi menarik tangan Nisa ke dalam kamar ② [@Kamu] CLOSE-UP: Dewi memegang tangan Nisa sambil berbicara, mulutnya mengikuti suara | pintunya=0.4 · akhir=0.5 | none · musik redup |
| s05 | Memang dari tadi punggungku dingin. Kukira masuk angin. | ① [B] MEDIUM: Nisa duduk di tepi kasur menghadap kamera agak menyerong, memeluk badannya sendiri, matanya ke lantai | akhir=0.6 | none · musik normal |
| s06 | Dewi nempelin koyo di punggungku. Baru sebentar, koyonya jatuh. Nggak mau nempel. | ① [B] CLOSE-UP: tangan Dewi membuka bungkus koyo ② [@Baru] DARI ATAS: koyo tergeletak di lantai di belakang kaki Nisa | punggungku=0.3 · akhir=0.6 | none · musik normal |
| s07 | [DEWI] "Sekar itu udah meninggal. Sepuluh tahun lalu, di rumah ini." | ① [B] MEDIUM: Dewi duduk bersandar di tembok, berbicara ke Nisa, mulutnya mengikuti suara ② [@Sepuluh] CLOSE-UP: wajah Nisa dari samping, menelan ludah | meninggal=0.6 · akhir=0.8 | none · musik hening |
| s08 | [NISA] "Terus kenapa kamu nggak pindah?" Dewi diam. Katanya, nggak bisa. | ① [B] DARI BALIK BAHU: dari belakang bahu Dewi yang bersandar, Nisa bertanya, mulutnya mengikuti suara ② [@diam] MEDIUM: Dewi menunduk, menarik ujung lengan jaketnya | diam=0.7 · akhir=0.7 | none · musik redup |
| s09 | Kami tidur sekasur. Dewi ngadep ke aku, jaketnya nggak dilepas. | ① [B] DARI ATAS: keduanya berbaring miring berhadapan di kasur ② [@Dewi] CLOSE-UP: kerah jaket Dewi masih terkancing sampai leher | akhir=0.6 | none · musik redup |
| s10 | Jam dua, siulan itu kedengeran lagi. Kali ini dekat banget. | ① [B] MEDIUM: Nisa membuka mata, Dewi terpejam di depannya | lagi=0.5 · akhir=0.8 | siulan @siulan · musik hening |
| s11 | Aku lihat ke pintu. Kosong. Kulihat ke jendela. Kosong juga. | ① [B] WIDE: pintu kamar tertutup rapat, tidak ada siapa-siapa ② [@Kulihat] CLOSE-UP: bola mata Nisa bergeser dari pintu ke jendela | pintu=0.4 · jendela=0.4 · akhir=0.8 | none · musik hening |
| s12 | Suaranya dari dalam kamar. Dari sebelahku. | ① [B] DARI BAWAH: Nisa berbaring kaku, matanya pelan-pelan kembali ke Dewi | kamar=0.7 · akhir=1.1 | siulan keras @dalam · musik hening |
| s13 | Dewi masih merem. Kutarik selimut, mau nutupin punggungnya. | ① [B] CLOSE-UP: wajah Dewi terpejam, rambutnya tertarik pelan ke belakang ② [@selimut] MEDIUM: tangan Nisa membawa selimut melewati bahu Dewi | merem=0.3 · akhir=0.6 | none · musik hening |
| s14 | Tanganku masuk. Nggak ada punggung di situ. | ① [B] DARI ATAS: jaket Dewi cekung ke dalam, tangan Nisa bersama selimutnya terbenam sampai pergelangan | masuk=1.0 · akhir=1.2 | hit @masuk · musik hening |
| s15 | Matanya kebuka. [DEWI BISIK] "Aku juga dulu cuma ngintip, Nis." | ① [B] CLOSE-UP: mata Dewi terbuka memandang Nisa ② [@Aku] MEDIUM: Dewi berbisik dengan wajah sedih, mulutnya mengikuti suara, Nisa menarik tangannya | kebuka=0.7 · akhir=1.0 | none · musik hening |
| s16 | Aku lompat, lari ke kamar empat. Kugedor pintunya Yuli, kenceng banget. | ① [B] WIDE: Nisa turun dari kasur dan membuka pintu, terlihat dari depan ② [@Kugedor] CLOSE-UP: [A] kepalan Nisa memukul pintu bernomor empat | empat=0.3 · akhir=0.6 | gedoran @Kugedor · musik hening |
| s17 | Pintunya kebuka. Yuli berdiri di situ, senyum. Punggungnya nempel ke tembok. | ① [A] MEDIUM: Yuli berdiri di balik pintu, tersenyum memandang Nisa ② [@Punggungnya] WIDE: di dalam kamarnya, Yuli bergeser menyusuri tembok tanpa melepaskan punggungnya | senyum=0.5 · akhir=0.9 | derit @kebuka · musik hening |
| s18 | Pintu-pintu lain ikut kebuka. Sekar. Dewi. Yuli. Semuanya keluar, berdiri ngadep ke aku. | ① [A] DARI ATAS: lorong, tiga perempuan keluar satu per satu dari kamarnya ② [@Semuanya] WIDE: ketiganya berdiri berjajar menghadap Nisa, tersenyum, rambut mereka bergerak tertiup angin yang sama | Sekar=0.4 · Dewi=0.4 · Yuli=0.4 · akhir=1.2 | siulan keras @Semuanya · musik hening |
| s19 | Di ujung lorong, lampu kamar Bu Ratmi nyala. Gerbang depan juga kelihatan kebuka sedikit. | ① [A] MEDIUM: cahaya kuning keluar dari celah pintu kamar Bu Ratmi ② [@Gerbang] WIDE: [C] lewat pintu depan, gerbang besi terbuka sedikit di halaman gelap | nyala=0.4 · akhir=0.5 | none · musik redup |
| s20 | Kalian jadi aku, pilih mana? Lari ke Bu Ratmi, atau ke gerbang yang kebuka itu? | ① [A] MEDIUM: Bu Ratmi berdiri di pintu kamarnya, memanggil dengan tangan, wajahnya di tengah ② [@gerbang] DARI BAWAH: [C] gerbang besi yang terbuka sedikit, celahnya di tengah | mana=0.4 · akhir=0.6 | none · musik hening |

**Layar pilihan** (gambar freeze dengan efek detik)
- A: "LARI KE / BU RATMI", menyala di kata "Lari"
- B: "LARI KE / GERBANG", menyala di kata "gerbang"
- Kartu akhir: "TULIS A ATAU B DI KOMENTAR". Jangan menulis "suara terbanyak" atau "PILIHAN KALIAN"
- Lanjut: Part 4

**Caption:** Siulannya bukan dari lorong. Dari sebelahku. Kalian pilih A lari ke Bu Ratmi, atau B lari ke gerbang? (Cerita fiksi)
**Hashtag:** #ArsipGelap #ceritahoror #sundelbolong #animasi3d
