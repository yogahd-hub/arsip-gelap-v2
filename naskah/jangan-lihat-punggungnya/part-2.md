# Jangan Lihat Punggungnya (Part 2)

- **Premis:** Nisa pura-pura tidak tahu. Dewi, penghuni kamar tiga, memperingatkan bahwa yang pernah melihat punggung Sekar jadi giliran berikutnya. Malamnya Sekar berdiri membelakangi pintu Nisa. Rahasia dan ending ada di `jangan-lihat-punggungnya-peta-seri.md`; jangan dibocorkan di caption atau sampul.
- **Mood:** horor
- **Gaya suara:** narator wanita muda, Nisa menceritakan pengalamannya sendiri ke teman; suara penuh, jelas, tidak berbisik, tempo sedang. Suara Google TTS: Achernar. Tanpa efek. `vo_style` sama dengan `ibu_pulang1`, umur diganti 22
- **Aturan rekaman:** seluruh narasi direkam SATU kali utuh (tanpa `vo_bagian`), nada sekitar 200 Hz (selisih paling jauh 5%), laju 2,2-2,5 kata per detik, 10 rekaman
- **Suara tokoh:**
  - SEKAR: wanita, 23 tahun, ceria, ramah, hangat. Tetap ramah walaupun sedang menakutkan. Suara Google TTS: Aoede. Tanpa efek
  - SEKAR BISIK: suara Sekar yang sama, berbisik pelan dan manis
  - DEWI: wanita, 26 tahun, suaranya lelah dan pelan. Suara Google TTS: Kore. Tanpa efek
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
- **Yang baru di part ini:** Gagang pintu yang bergerak sendiri, dan kaki Sekar di celah bawah pintu.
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
- **Judul sampul:** KAKI SIAPA / DI DEPAN / PINTUKU?
- **Gambar sampul:** CLOSE-UP: celah bawah pintu, sepasang tumit kaki pucat menghadap ke dalam kamar, wajah Nisa di lantai memandanginya
- **Watermark:** "Jangan Lihat Punggungnya", "Part 2", dan "Arsip Gelap" sepanjang video

| Adegan | Narasi | Yang terlihat | Jeda | Efek |
| :--- | :--- | :--- | :--- | :--- |
| s01 | Aku pura-pura ngigau, terus nutup pintu. | ① [B] MEDIUM: Nisa mendorong pintu sampai tertutup dengan mata setengah terpejam, lalu matanya terbuka lebar | akhir=0.8 | none · musik hening |
| s02 | Namaku Nisa. Barusan aku lihat punggung teman kosku di cermin, dan punggungnya bolong. | ① [B] CLOSE-UP: tangan Nisa gemetar di gagang pintu ② [@cermin] WIDE: [A] kilas balik, Sekar berdiri di depan cermin, pantulan lubang gelap di punggungnya | akhir=0.5 | none · musik redup |
| s03 | Paginya Sekar sudah duduk di ruang tengah. Dia senyum, kayak nggak ada apa-apa. | ① [A] MEDIUM: pagi, Sekar duduk menempel tembok di meja makan, Nisa berhenti di ambang ruang tengah ② [@senyum] CLOSE-UP: senyum Sekar, matanya mengikuti Nisa | akhir=0.5 | none · musik redup |
| s04 | [SEKAR] "Semalam kamu kebangun, ya, Nis?" Aku bilang nggak, tidurku pulas. | ① [A] DARI BALIK BAHU: dari belakang Nisa, Sekar bertanya, mulutnya mengikuti suara ② [@bilang] MEDIUM: Nisa menggeleng, tangannya meremas gelas di meja | Nis=0.6 · akhir=0.6 | none · musik redup |
| s05 | Cermin di lorong sudah ditutup lagi. Kali ini kainnya dipaku. | ① [A] WIDE: Nisa berdiri memandangi cermin yang tertutup kain ② [@Kali] CLOSE-UP: deretan kepala paku baru di tepi kain | lagi=0.4 · akhir=0.6 | none · musik redup |
| s06 | Aku harus cerita ke orang. Jadi kutunggu Dewi, penghuni kamar tiga, pulang kerja. | ① [A] MEDIUM: Nisa duduk di ruang tengah memandangi pintu depan (`sitting-idle`) ② [@Dewi] WIDE: Dewi masuk memakai jaket tebal, lalu langsung bersandar di tembok | akhir=0.4 | none · musik normal |
| s07 | Belum sempat aku ngomong, dia narik aku ke dapur. [DEWI] "Kamu udah lihat, kan?" | ① [A] CLOSE-UP: tangan Dewi menggenggam pergelangan Nisa ② [@Kamu] MEDIUM: Dewi bersandar di tembok dapur, berbicara ke Nisa, mulutnya mengikuti suara | dapur=0.4 · akhir=0.7 | none · musik redup |
| s08 | [DEWI] "Jangan sampai dia tahu. Yang lihat punggungnya, jadi giliran berikutnya." | ① [A] CLOSE-UP: Dewi berbicara pelan, matanya melirik ke lorong, mulutnya mengikuti suara ② [@lihat] DARI BALIK BAHU: dari belakang Dewi yang bersandar, wajah Nisa menegang | tahu=0.5 · akhir=0.8 | none · musik hening |
| s09 | Kutanya, giliran apa. Dewi nggak jawab, cuma ngerapetin jaketnya. | ① [A] MEDIUM: Nisa mendekat ke Dewi, menunggu jawaban ② [@jawab] CLOSE-UP: tangan Dewi menarik jaketnya rapat-rapat | apa=0.4 · akhir=0.6 | none · musik redup |
| s10 | Malamnya pintu kukunci dua kali. Kursi juga kuganjalin di bawah gagangnya. | ① [B] DARI ATAS: tangan Nisa memutar kunci dan mencabutnya ② [@Kursi] MEDIUM: Nisa menyelipkan sandaran kursi di bawah gagang pintu | akhir=0.5 | none · musik redup |
| s11 | Jam dua belas, siulan itu kedengeran lagi. Pelan, dari ujung lorong. | ① [B] CLOSE-UP: Nisa duduk di kasur memeluk lutut, matanya ke pintu ② [@Pelan] WIDE: [A] lorong gelap, lampu di ujungnya redup, belum ada siapa-siapa | belas=0.4 · akhir=0.9 | siulan @siulan · musik hening |
| s12 | Makin lama makin kenceng. Berarti dia makin dekat ke kamarku. | ① [A] DARI BAWAH: bayangan panjang rambut terurai merayap di tembok lorong ② [@Berarti] MEDIUM: [B] Nisa turun dari kasur, memandangi celah bawah pintu | kenceng=0.6 · akhir=0.8 | siulan keras @kenceng · musik hening |
| s13 | Terus berhenti. Di celah bawah pintu, ada sepasang kaki. | ① [B] DARI ATAS: Nisa merendahkan kepala ke lantai ② [@celah] CLOSE-UP: celah bawah pintu, sepasang kaki pucat tanpa alas | berhenti=1.0 · akhir=0.9 | none · musik hening |
| s14 | Tumitnya yang ngadep ke aku. Dia berdiri ngebelakangin pintuku. | ① [B] MEDIUM: dari lantai kamar, tumit kaki itu menghadap ke dalam ② [@Dia] WIDE: [A] dari lorong, Sekar berdiri diam menempelkan punggungnya ke pintu kamar Nisa, wajahnya ke lorong | aku=0.8 · akhir=1.0 | rumble @Tumitnya · musik hening |
| s15 | Gagangnya gerak sendiri. Aku lari, kutahan pintunya pakai punggung. | ① [B] CLOSE-UP: gagang pintu turun pelan, kursinya bergeser ② [@lari] MEDIUM: Nisa menempelkan punggungnya ke pintu, kakinya menahan lantai | sendiri=0.5 · akhir=0.6 | derit @gerak · musik hening |
| s16 | Dari lubang kunci, ada angin masuk. Dinginnya tepat kena punggungku. | ① [B] DARI BAWAH: wajah Nisa dari depan, matanya melebar, rambutnya bergerak tertiup angin dari belakang ② [@Dinginnya] CLOSE-UP: lubang kunci di samping pinggang Nisa, ujung bajunya berkibar | masuk=0.5 · akhir=0.9 | siulan @angin · musik hening |
| s17 | Suaranya nempel di balik pintu. [SEKAR BISIK] "Nis, punggungmu anget, ya." | ① [B] MEDIUM: Nisa memejamkan mata, tetap menahan pintu ② [@Nis] WIDE: [A] di sisi luar, Sekar bersandar di pintu yang sama, tersenyum, berbisik mengikuti suara | pintu=0.5 · akhir=1.4 | none · musik hening |
| s18 | Siulannya menjauh. HP-ku nyala, dari Dewi. Isinya, sini ke kamarku, cepat. | ① [B] DARI ATAS: layar HP menyala di lantai kamar ② [@Dewi] CLOSE-UP: tangan Nisa menggenggam HP, cahaya layar di wajahnya dari samping | menjauh=0.8 · akhir=0.6 | siulan jauh @menjauh · musik redup |
| s19 | Kalian jadi aku, pilih mana? Pindah ke kamar Dewi, atau kabur lewat gerbang depan? | ① [A] MEDIUM: pintu kamar tiga terbuka sedikit, Dewi berdiri di celahnya melambai memanggil, wajahnya di tengah ② [@kabur] WIDE: [C] gerbang besi di ujung halaman gelap, gerbangnya di tengah | mana=0.4 · akhir=0.6 | none · musik hening |

**Layar pilihan** (gambar freeze dengan efek detik)
- A: "KE KAMAR / DEWI", menyala di kata "Pindah"
- B: "KABUR LEWAT / GERBANG", menyala di kata "kabur"
- Kartu akhir: "TULIS A ATAU B DI KOMENTAR". Jangan menulis "suara terbanyak" atau "PILIHAN KALIAN"
- Lanjut: Part 3

**Caption:** Tumitnya yang ngadep ke aku. Dia berdiri ngebelakangin pintuku. Kalian pilih A pindah ke kamar Dewi, atau B kabur lewat gerbang? (Cerita fiksi)
**Hashtag:** #ArsipGelap #ceritahoror #sundelbolong #animasi3d
