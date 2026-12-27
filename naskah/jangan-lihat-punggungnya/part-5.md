# Jangan Lihat Punggungnya (Part 5, tamat)

- **Premis:** Nisa mengambil HP, tapi pesannya belum terkirim. Ia membuka cermin di lorong supaya Sekar melihat punggungnya sendiri. Sekar dan Bu Ratmi hilang. Paginya Rara datang, dan Rara yang menyadari kebiasaan baru kakaknya. Rahasia dan ending ada di `jangan-lihat-punggungnya-peta-seri.md`; jangan dibocorkan di caption atau sampul.
- **Mood:** horor
- **Gaya suara:** narator wanita muda, Nisa menceritakan pengalamannya sendiri ke teman; suara penuh, jelas, tidak berbisik, tempo sedang. Suara Google TTS: Achernar. Tanpa efek. `vo_style` sama dengan `ibu_pulang1`, umur diganti 22
- **Aturan rekaman:** seluruh narasi direkam SATU kali utuh (tanpa `vo_bagian`), nada sekitar 200 Hz (selisih paling jauh 5%), laju 2,2-2,5 kata per detik, 10 rekaman
- **Suara tokoh:**
  - NISA: suara narator yang sama (Achernar), hanya untuk kalimat berlabel
  - SEKAR: wanita, 23 tahun, ceria, ramah, hangat. Tetap ramah walaupun sedang menakutkan. Suara Google TTS: Aoede. Tanpa efek
  - BU RATMI: wanita, 55 tahun, lembut, keibuan, bicaranya pelan dan tenang. Suara Google TTS: Gacrux. Tanpa efek
  - RARA: gadis, 17 tahun, ceria, manja ke kakaknya. Suara Google TTS: Leda. Tanpa efek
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
- **Yang baru di part ini:** Rara, angin yang menarik semua kain di lorong, cermin pecah, dan punggung Nisa di shot terakhir.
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
- **Judul sampul:** KENAPA / CERMINNYA / HARUS DITUTUP?
- **Gambar sampul:** WIDE: Nisa menarik kain dari cermin di lorong, sundel bolong bergaun putih berdiri beberapa langkah di depannya
- **Watermark:** "Jangan Lihat Punggungnya", "Part 5", dan "Arsip Gelap" sepanjang video

| Adegan | Narasi | Yang terlihat | Jeda | Efek |
| :--- | :--- | :--- | :--- | :--- |
| s01 | HP-nya kuambil. Layarnya retak, tapi masih nyala. | ① [B] CLOSE-UP: tangan Nisa menyambar HP dari meja, layarnya retak | akhir=0.6 | none · musik hening |
| s02 | Namaku Nisa. Adikku dalam perjalanan ke kos yang isinya orang-orang berpunggung bolong. | ① [B] MEDIUM: Nisa menempel ke tembok memegang HP, sundel bolong berdiri beberapa langkah di depannya ② [@isinya] WIDE: [A] Dewi dan Yuli berdiri di lorong menghadap ke kamar | akhir=0.5 | none · musik hening |
| s03 | Kuketik, jangan ke sini, Ra. Belum kekirim, tanganku dipegang Sekar. | ① [B] DARI ATAS: ibu jari Nisa mengetik di layar (`ketik_hp`) ② [@Belum] CLOSE-UP: tangan pucat menutup pergelangan Nisa, HP-nya jatuh | Ra=0.4 · akhir=0.7 | hit @dipegang · musik hening |
| s04 | [SEKAR] "Kok buru-buru? Kita kan belum sempat ngobrol." | ① [B] DARI BALIK BAHU: dari belakang bahu Nisa, wajah Sekar di balik rambutnya berbicara ke Nisa, mulutnya mengikuti suara | buru-buru=0.4 · akhir=0.8 | none · musik hening |
| s05 | Suaranya masih Sekar yang ramah itu. Mukanya yang bukan. | ① [B] CLOSE-UP: wajah Sekar pucat, matanya hitam, bibirnya tersenyum ramah ke Nisa | itu=0.5 · akhir=0.8 | none · musik hening |
| s06 | Terus aku ingat kata Bu Ratmi. Dia nggak tahu kalau dia sudah meninggal. | ① [B] MEDIUM: mata Nisa beralih dari Sekar ke pintu yang terbuka ② [@tahu] WIDE: [A] cermin tertutup kain di ujung lorong, terlihat lewat pintu | Ratmi=0.4 · akhir=0.8 | none · musik hening |
| s07 | Kutarik tanganku, aku lari ke lorong. Ke cermin yang kainnya dipaku. | ① [B] CLOSE-UP: pergelangan Nisa terlepas dari genggaman ② [@lari] WIDE: [A] Nisa berjalan cepat ke arah cermin, terlihat dari depan (`walk` dipercepat) | lorong=0.3 · akhir=0.5 | none · musik redup |
| s08 | Dewi sama Yuli ada di situ. Anehnya, mereka minggir. Ngasih aku jalan. | ① [A] MEDIUM: Dewi dan Yuli berdiri menghalangi lorong, memandang Nisa ② [@mereka] DARI ATAS: keduanya bergeser ke tembok kiri dan kanan | situ=0.4 · akhir=0.7 | none · musik hening |
| s09 | Kutarik kainnya sekuat tenaga. Pakunya lepas satu-satu. | ① [A] CLOSE-UP: paku terlepas dari bingkai, kainnya robek di sudut | akhir=0.5 | paku lepas @lepas · musik redup |
| s10 | Siulannya kenceng banget di belakangku. [BU RATMI] "Jangan, Nis! Jangan sampai dia lihat!" | ① [A] DARI BAWAH: sundel bolong berjalan di lorong mendekati Nisa, rambutnya berkibar ② [@Nis] MEDIUM: Bu Ratmi berteriak dari pintu kamarnya, mulutnya mengikuti suara | belakangku=0.4 · akhir=0.6 | siulan keras @Siulannya · musik hening |
| s11 | Kainnya jatuh. [NISA] "Sekar, coba kamu balik badan." | ① [A] WIDE: kain jatuh, cermin besar terbuka, Nisa berdiri di sampingnya, pantulannya hanya dari depan ② [@Sekar] CLOSE-UP: Nisa berbicara ke Sekar, mulutnya mengikuti suara | jatuh=0.6 · akhir=1.1 | kain jatuh @jatuh · musik hening |
| s12 | Buat pertama kalinya, Sekar ngebelakangin aku. Dia nengok ke cermin lewat bahunya. | ① [A] MEDIUM: Sekar berputar pelan sampai punggungnya menghadap Nisa dan cermin ② [@nengok] CLOSE-UP: Sekar menoleh lewat bahunya, matanya mencari ke cermin | aku=0.7 · akhir=0.9 | none · musik hening |
| s13 | Dia diam lama banget. Terus tangannya pelan-pelan ngeraba punggungnya sendiri. | ① [A] WIDE: Sekar berdiri di depan cermin, lubang gelap di punggungnya terlihat di pantulan, bercak darah kering melebar di gaun putihnya ② [@tangannya] DARI ATAS: jari pucat Sekar meraba tepi lubang itu | banget=0.9 · akhir=1.0 | none · musik hening |
| s14 | [SEKAR] "Bu... ini kenapa?" Itu pertama kalinya suaranya kedengeran takut. | ① [A] CLOSE-UP: wajah Sekar kembali seperti gadis biasa, menangis, memandang ibunya, mulutnya mengikuti suara ② [@pertama] MEDIUM: Bu Ratmi terpaku, tangannya menutup mulut | kenapa=0.9 · akhir=1.0 | none · musik redup |
| s15 | Siulannya berubah jadi angin kenceng. Semua kain di lorong ketarik ke punggungnya. | ① [A] WIDE: gorden, taplak, dan kain cermin terbang ke arah Sekar ② [@Semua] CLOSE-UP: ujung kain tersedot ke lubang gelap | kenceng=0.4 · akhir=0.6 | angin kencang @angin · musik hening |
| s16 | Bu Ratmi lari, meluk anaknya dari belakang. Terus dua-duanya hilang gitu aja. | ① [A] MEDIUM: Bu Ratmi memeluk Sekar dari belakang, menutupi lubang itu dengan badannya ② [@Terus] WIDE: lampu padam sekejap lalu menyala, lorong kosong, hanya kain-kain jatuh ke lantai | belakang=0.7 · akhir=1.2 | hit @hilang · musik hening |
| s17 | Cerminnya pecah. Anginnya berhenti. Dewi sama Yuli masih berdiri di lorong, senyum ke aku. | ① [A] CLOSE-UP: retakan menjalar di cermin lalu pecahannya jatuh ② [@Dewi] MEDIUM: Dewi dan Yuli berdiri menempel tembok, tersenyum ramah ke Nisa | pecah=0.5 · berhenti=0.7 · akhir=0.9 | kaca pecah @pecah · musik hening |
| s18 | Paginya, gerbangnya kebuka. Rara sudah nunggu di depan, bawa koper. | ① [C] WIDE: pagi mendung, gerbang terbuka, Rara berdiri membawa koper dan melambai ke Nisa ② [@Rara] MEDIUM: wajah Rara yang ceria memandang kakaknya | akhir=0.4 | none · musik normal |
| s19 | Kupeluk dia lama banget. Kubilang, kita cari kos lain aja. | ① [C] CLOSE-UP: wajah Nisa di bahu Rara dari depan, matanya basah, tangan Rara tidak terlihat | banget=0.5 · akhir=0.6 | none · musik normal |
| s20 | [RARA] "Kakak jalan duluan, aku di belakang." Aku nggak mau. Kusuruh dia duluan. | ① [C] MEDIUM: Rara berbicara sambil mengangkat koper, mulutnya mengikuti suara ② [@mau] WIDE: Rara berjalan ke teras lebih dulu, Nisa mengikuti di belakangnya, terlihat dari depan | belakang=0.4 · akhir=0.8 | none · musik redup |
| s21 | Sambil nunggu ojek, aku duduk nempel ke tembok. | ① [C] DARI BALIK BAHU: dari samping Rara, Nisa duduk di bangku teras dengan punggung rapat ke tembok (`duduk_tepi`) | akhir=0.9 | none · musik hening |
| s22 | Punggungku masih dingin. Terus ada siulan pelan, kayak angin lewat botol kosong. | ① [C] CLOSE-UP: wajah Nisa dari samping, senyumnya hilang pelan-pelan ② [@siulan] MEDIUM: ujung rambut dan baju Nisa bergerak ke belakang, padahal daun di halaman diam | dingin=0.5 · akhir=1.2 | siulan @siulan · musik hening |
| s23 | [RARA] "Kak, kok dari tadi Kakak nggak pernah ngebelakangin aku?" | ① [C] CLOSE-UP: Rara memiringkan kepala memandang Nisa, mulutnya mengikuti suara ② [@nggak] MEDIUM: Nisa berdiri dan tersenyum ke Rara, persis seperti senyum Sekar di Part 1 ③ [setelah kata terakhir, selama jeda akhir] DARI BALIK BAHU: dari belakang Nisa, lubang gelap di punggungnya dengan bercak darah kering tipis di sweternya, dan di depannya Rara masih menunggu jawaban | akhir=3.2 | siulan @aku · musik hening |

**Layar pilihan:** tidak ada.
**Kartu akhir:** "TAMAT", 3 detik

**Caption:** Semua cermin di kos ini ditutup, dan malam ini aku buka satu. Part terakhir Jangan Lihat Punggungnya. (Cerita fiksi)
**Hashtag:** #ArsipGelap #ceritahoror #sundelbolong #animasi3d
