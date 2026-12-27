# Jangan Lihat Punggungnya (Part 4)

- **Premis:** Nisa lari ke Bu Ratmi, satu-satunya yang punggungnya normal. Bu Ratmi mengaku Sekar itu anaknya, dan kos murah ini dibuka untuk mencarikan Sekar teman. Adik Nisa, Rara, sedang dalam perjalanan ke sini. Rahasia dan ending ada di `jangan-lihat-punggungnya-peta-seri.md`; jangan dibocorkan di caption atau sampul.
- **Mood:** horor
- **Gaya suara:** narator wanita muda, Nisa menceritakan pengalamannya sendiri ke teman; suara penuh, jelas, tidak berbisik, tempo sedang. Suara Google TTS: Achernar. Tanpa efek. `vo_style` sama dengan `ibu_pulang1`, umur diganti 22
- **Aturan rekaman:** seluruh narasi direkam SATU kali utuh (tanpa `vo_bagian`), nada sekitar 200 Hz (selisih paling jauh 5%), laju 2,2-2,5 kata per detik, 10 rekaman
- **Suara tokoh:**
  - NISA: suara narator yang sama (Achernar), hanya untuk kalimat berlabel
  - BU RATMI: wanita, 55 tahun, lembut, keibuan, bicaranya pelan dan tenang. Suara Google TTS: Gacrux. Tanpa efek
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
- **Yang baru di part ini:** Kamar Bu Ratmi (kamar yang sama, perabot dan warnanya diubah), foto Bu Ratmi dan Sekar, serta wujud asli Sekar: sundel bolong.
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
- **Judul sampul:** KENAPA KOS / INI MURAH / BANGET?
- **Gambar sampul:** MEDIUM: Bu Ratmi tersenyum memegang secangkir teh, di belakangnya pintu terbuka dan sundel bolong bergaun putih berdiri di lorong
- **Watermark:** "Jangan Lihat Punggungnya", "Part 4", dan "Arsip Gelap" sepanjang video

| Adegan | Narasi | Yang terlihat | Jeda | Efek |
| :--- | :--- | :--- | :--- | :--- |
| s01 | Aku milih Bu Ratmi. Itu kesalahan terbesarku. | ① [A] WIDE: Nisa berjalan cepat menyusuri lorong ke arah cahaya kuning, terlihat dari depan (`walk` dipercepat) | Ratmi=0.4 · akhir=0.8 | none · musik hening |
| s02 | Namaku Nisa. Semua penghuni kos ini punggungnya bolong. Tinggal aku sama Bu Ratmi yang belum. | ① [A] MEDIUM: Sekar, Dewi, dan Yuli berdiri berjajar di lorong, tersenyum ke arah Nisa ② [@Tinggal] CLOSE-UP: wajah Nisa dari samping, menoleh ke pintu kamar Bu Ratmi | bolong=0.4 · akhir=0.5 | none · musik redup |
| s03 | Punggung Bu Ratmi normal. Aku sampai ngecek dua kali. | ① [B] MEDIUM: Bu Ratmi membelakangi Nisa sambil menutup pintu, punggungnya utuh dan jelas ② [@sampai] CLOSE-UP: mata Nisa turun naik memandangi punggung itu | normal=0.4 · akhir=0.5 | none · musik redup |
| s04 | Dia ngunci pintunya, terus ngasih aku teh panas. Tangannya tenang banget. | ① [B] DARI ATAS: tangan Bu Ratmi memutar kunci lalu memasukkannya ke saku ② [@ngasih] MEDIUM: Bu Ratmi mengulurkan cangkir ke Nisa yang duduk di kursi (`duduk_tepi`) | akhir=0.5 | none · musik redup |
| s05 | [BU RATMI] "Udah ketemu semua teman-temannya Sekar, ya?" | ① [B] CLOSE-UP: Bu Ratmi berbicara dengan ramah ke Nisa, mulutnya mengikuti suara | akhir=1.0 | none · musik hening |
| s06 | Di dindingnya ada foto. Bu Ratmi, sama perempuan yang mirip banget sama Sekar. | ① [B] MEDIUM: Nisa menoleh ke dinding, cangkirnya berhenti di udara ② [@perempuan] CLOSE-UP: foto berbingkai, Bu Ratmi yang lebih muda merangkul Sekar | foto=0.4 · akhir=0.7 | none · musik hening |
| s07 | [BU RATMI] "Itu anak saya. Dia nggak tahu kalau dia sudah meninggal." | ① [B] DARI BALIK BAHU: dari belakang bahu Nisa, Bu Ratmi memandangi foto sambil berbicara, mulutnya mengikuti suara ② [@tahu] MEDIUM: Bu Ratmi mengusap bingkai foto dengan ibu jari | saya=0.6 · akhir=1.0 | none · musik hening |
| s08 | Makanya semua cermin ditutup. Biar Sekar nggak pernah lihat punggungnya sendiri. | ① [A] WIDE: cermin di lorong dengan kain yang dipaku ② [@Sekar] MEDIUM: Sekar lewat di depan cermin itu tanpa menoleh | ditutup=0.4 · akhir=0.6 | none · musik redup |
| s09 | [BU RATMI] "Dia cuma takut kesepian. Jadi saya cariin teman." | ① [B] CLOSE-UP: Bu Ratmi menoleh ke Nisa, tersenyum sayang, mulutnya mengikuti suara | kesepian=0.5 · akhir=1.0 | rumble @cariin · musik hening |
| s10 | Sekarang aku paham kenapa kos ini murah banget. | ① [B] DARI BAWAH: Nisa meletakkan cangkir pelan-pelan di meja, matanya tidak lepas dari Bu Ratmi | akhir=0.8 | none · musik hening |
| s11 | Tehnya nggak kuminum. Kubilang, adikku besok mau datang, dia pasti nyariin aku. | ① [B] CLOSE-UP: teh yang masih penuh dan mengepul di meja ② [@adikku] WIDE: Nisa bergeser ke tepi kursi, matanya melirik pintu | akhir=0.5 | none · musik redup |
| s12 | Bu Ratmi malah senyum. [BU RATMI] "Rara, kan? Tadi sudah Ibu balas chat-nya." | ① [B] MEDIUM: Bu Ratmi tersenyum dan menunjuk ke meja ② [@Tadi] CLOSE-UP: Bu Ratmi berbicara, mulutnya mengikuti suara | kan=0.4 · akhir=0.7 | none · musik hening |
| s13 | HP-ku ada di mejanya. Di layarnya, Rara nulis, siap, besok pagi aku sampai. | ① [B] DARI ATAS: HP Nisa menyala di meja Bu Ratmi, di sebelah gunting dan benang ② [@Rara] CLOSE-UP: layar HP dengan satu gelembung pesan pendek | mejanya=0.4 · akhir=0.7 | ting @layarnya · musik hening |
| s14 | [NISA] "Rara jangan dibawa-bawa, Bu." Dia nggak dengerin. Dia ngelihatin punggungku. | ① [B] MEDIUM: Nisa berdiri menghadap Bu Ratmi, mulutnya mengikuti suara, punggungnya ke arah tembok ② [@dengerin] CLOSE-UP: mata Bu Ratmi bergeser ke belakang bahu Nisa | Bu=0.5 · akhir=0.9 | none · musik hening |
| s15 | [BU RATMI] "Kamu nggak usah takut lagi, Nis. Sebentar lagi juga kebiasa." | ① [B] DARI BAWAH: Bu Ratmi mengelus pipi Nisa sambil berbicara, mulutnya mengikuti suara | Nis=0.5 · akhir=1.1 | none · musik hening |
| s16 | Dari luar, siulannya datang. Bukan satu. Banyak. | ① [B] WIDE: Nisa dan Bu Ratmi sama-sama menoleh ke pintu ② [@siulannya] CLOSE-UP: celah bawah pintu, tiga pasang kaki berdiri di luar | datang=0.5 · satu=0.5 · akhir=0.9 | siulan keras @siulannya · musik hening |
| s17 | Pintunya dibuka Bu Ratmi sendiri. Sekar berdiri di situ, kali ini bukan bentuk yang kukenal. | ① [B] MEDIUM: Bu Ratmi memutar kunci dan membuka pintu lebar-lebar ② [@berdiri] DARI BAWAH: siluet perempuan tinggi bergaun putih di ambang pintu, lampu lorong berkedip di belakangnya | sendiri=0.5 · akhir=1.0 | derit @dibuka · hit @berdiri · musik hening |
| s18 | Gaunnya putih panjang. Rambutnya nutupin muka. Dia jalan masuk, pelan, sambil bersenandung. | ① [B] CLOSE-UP: rambut hitam panjang menutupi wajah pucat, satu mata terlihat di sela rambut ② [@jalan] WIDE: sundel bolong melangkah masuk, ujung gaunnya menyapu lantai, Nisa mundur ke tembok | muka=0.4 · akhir=1.1 | siulan @masuk · musik hening |
| s19 | Di meja ada HP-ku. Di dinding ada kunci gerbang. Aku cuma sempat ambil satu. | ① [B] DARI ATAS: HP yang masih menyala di meja ② [@dinding] CLOSE-UP: kunci gerbang besar tergantung di paku dinding | HP-ku=0.3 · gerbang=0.3 · akhir=0.5 | none · musik hening |
| s20 | Kalian jadi aku, pilih mana? Ambil HP buat ngabarin Rara, atau kunci gerbang buat kabur sendiri? | ① [B] MEDIUM: tangan kanan Nisa terulur ke HP di meja, HP-nya di tengah ② [@kunci] CLOSE-UP: tangan kiri Nisa terulur ke kunci gerbang di dinding, kuncinya di tengah | mana=0.4 · akhir=0.6 | none · musik hening |

**Layar pilihan** (gambar freeze dengan efek detik)
- A: "AMBIL HP / KABARIN RARA", menyala di kata "Ambil"
- B: "AMBIL KUNCI / GERBANG", menyala di kata "kunci"
- Kartu akhir: "TULIS A ATAU B DI KOMENTAR". Jangan menulis "suara terbanyak" atau "PILIHAN KALIAN"
- Lanjut: Part 5 (tamat)

**Caption:** Sekarang aku paham kenapa kos ini murah banget. Kalian pilih A ambil HP buat ngabarin Rara, atau B ambil kunci gerbang? (Cerita fiksi)
**Hashtag:** #ArsipGelap #ceritahoror #sundelbolong #animasi3d
