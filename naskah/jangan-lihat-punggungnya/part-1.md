# Jangan Lihat Punggungnya (Part 1)

- **Premis:** Nisa pindah ke kos putri yang murah. Sekar, penghuni yang paling ramah, tidak pernah membelakanginya. Malam ketiga, lewat cermin di lorong, Nisa melihat kenapa. Rahasia dan ending ada di `jangan-lihat-punggungnya-peta-seri.md`; jangan dibocorkan di caption atau sampul.
- **Mood:** horor
- **Gaya suara:** narator wanita muda, Nisa menceritakan pengalamannya sendiri ke teman; suara penuh, jelas, tidak berbisik, tempo sedang. Suara Google TTS: Achernar. Tanpa efek. `vo_style` sama dengan `ibu_pulang1`, umur diganti 22
- **Aturan rekaman:** seluruh narasi direkam SATU kali utuh (tanpa `vo_bagian`), nada sekitar 200 Hz (selisih paling jauh 5%), laju 2,2-2,5 kata per detik, 10 rekaman
- **Suara tokoh:**
  - NISA: suara narator yang sama (Achernar), hanya untuk kalimat berlabel
  - BU RATMI: wanita, 55 tahun, lembut, keibuan, bicaranya pelan dan tenang. Suara Google TTS: Gacrux. Tanpa efek
  - SEKAR: wanita, 23 tahun, ceria, ramah, hangat. Tetap ramah walaupun sedang menakutkan. Suara Google TTS: Aoede. Tanpa efek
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
- **Yang baru di part ini:** Tempat, tokoh, dan bunyi siulan dibuat di part ini dan dipakai ulang di semua part.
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
- **Judul sampul:** KENAPA DIA / NGGAK PERNAH / BALIK BADAN?
- **Gambar sampul:** WIDE: lorong kos, Sekar berdiri tersenyum menghadap Nisa, di belakangnya cermin besar tertutup kain yang mulai merosot
- **Watermark:** "Jangan Lihat Punggungnya", "Part 1", dan "Arsip Gelap" sepanjang video

| Adegan | Narasi | Yang terlihat | Jeda | Efek |
| :--- | :--- | :--- | :--- | :--- |
| s01 | Teman kosku nggak pernah ngebelakangin aku. Kukira dia sopan. | ① [A] WIDE: lorong, Sekar berjalan mundur menjauh (`walk-backwards`), wajahnya tetap tersenyum ke arah Nisa ② [@ngebelakangin] CLOSE-UP: wajah Nisa dari samping, membalas senyum dengan ragu | akhir=0.8 | none · musik redup |
| s02 | Namaku Nisa. Aku baru dapat kerja, jadi pindah ke kos putri yang murah ini. | ① [C] MEDIUM: Nisa berdiri di depan gerbang membawa koper, matanya ke rumah kos ② [@pindah] WIDE: rumah kos tua dari halaman, Nisa berjalan masuk (`walk-female`) | akhir=0.3 | none · musik normal |
| s03 | Murahnya kebangetan. Kamarnya luas, ada kipas, dan cuma tiga ratus ribu sebulan. | ① [B] DARI ATAS: kamar kosong dengan kasur dan kipas yang berputar, Nisa meletakkan koper ② [@kipas] MEDIUM: Nisa duduk di tepi kasur, memandangi kamarnya dengan senang | kebangetan=0.3 · akhir=0.4 | none · musik normal |
| s04 | Bu Ratmi, ibu kosnya, cuma punya satu aturan. [BU RATMI] "Di lorong, jangan pernah jalan di belakang orang." | ① [A] WIDE: Bu Ratmi berjalan di samping Nisa di lorong, membawa gantungan kunci ② [@lorong] CLOSE-UP: Bu Ratmi berhenti dan menoleh ke Nisa, mulutnya mengikuti suara | aturan=0.4 · akhir=0.6 | none · musik redup |
| s05 | [NISA] "Kenapa, Bu?" Katanya, nggak sopan. Terus dia ngasih aku kunci kamar lima. | ① [A] MEDIUM: Nisa bertanya ke Bu Ratmi, mulutnya mengikuti suara ② [@Terus] CLOSE-UP: tangan Bu Ratmi menaruh kunci di telapak tangan Nisa | Bu=0.3 · akhir=0.4 | none · musik normal |
| s06 | Penghuninya ada tiga. Yang pertama nyapa aku Sekar, dari kamar dua. | ① [A] WIDE: lorong, tiga pintu terbuka sedikit, tiga perempuan melongok ke arah Nisa ② [@pertama] MEDIUM: Sekar bersandar di kusen kamar dua, melambaikan tangan ke Nisa | akhir=0.3 | none · musik normal |
| s07 | [SEKAR] "Kamar lima, ya? Akhirnya keisi juga." Dia ramah banget, suka ketawa. | ① [A] DARI BALIK BAHU: dari belakang Nisa, Sekar berbicara, mulutnya mengikuti suara ② [@ramah] MEDIUM: Sekar tertawa memandang Nisa, punggungnya tetap menempel di kusen | juga=0.4 · akhir=0.4 | none · musik normal |
| s08 | Cuma, ada yang aneh. Habis ngobrol, dia pergi sambil jalan mundur. | ① [A] CLOSE-UP: kaki Sekar melangkah mundur di lantai tegel ② [@pergi] WIDE: Sekar mundur sampai masuk ke kamarnya, matanya tidak lepas dari Nisa | aneh=0.4 · akhir=0.6 | none · musik redup |
| s09 | Pas makan bareng, dia selalu duduk nempel ke tembok. | ① [A] MEDIUM: meja makan di ruang tengah, Sekar duduk di kursi yang menempel tembok, Nisa duduk di depannya (`duduk_tepi`) | akhir=0.4 | none · musik normal |
| s10 | Kalau ke dapur, dia nyuruh aku jalan duluan. | ① [A] DARI BALIK BAHU: Nisa berjalan di depan, Sekar mengikuti beberapa langkah di belakangnya, memandangi punggung Nisa | akhir=0.6 | none · musik redup |
| s11 | Di lorong ada cermin besar, tapi ditutup kain. Kata Bu Ratmi, kacanya retak. | ① [A] WIDE: cermin setinggi orang di ujung lorong, tertutup kain cokelat, Nisa lewat di depannya ② [@Kata] CLOSE-UP: jari Nisa menyentuh tepi kain, lalu ditarik lagi | kain=0.4 · akhir=0.5 | none · musik redup |
| s12 | Malam ketiga, aku kebangun. Ada suara siulan pelan, kayak angin lewat botol kosong. | ① [B] DARI ATAS: Nisa berbaring, matanya terbuka, kipas berputar di atasnya ② [@siulan] MEDIUM: Nisa bangkit duduk (`laytoidle`), menoleh ke pintu | kebangun=0.4 · akhir=1.0 | siulan @siulan · musik hening |
| s13 | Suaranya dari lorong. Aku buka pintu sedikit, terus ngintip. | ① [B] DARI BALIK BAHU: Nisa mendekati pintu, punggungnya masih utuh dan terlihat jelas ② [@buka] CLOSE-UP: mata Nisa di celah pintu, memandang ke lorong | akhir=0.6 | siulan @lorong · musik hening |
| s14 | Sekar berdiri di depan cermin, ngadep ke arahku. Kayaknya dia lagi nungguin sesuatu. | ① [A] WIDE: lorong remang, Sekar berdiri diam membelakangi cermin yang tertutup kain, wajahnya ke arah pintu Nisa ② [@Kayaknya] MEDIUM: Sekar menunduk, rambutnya bergoyang pelan tertiup angin | akhir=0.7 | none · musik hening |
| s15 | Dia nggak lihat aku. Terus kain penutup cerminnya merosot, jatuh ke lantai. | ① [A] CLOSE-UP: sudut kain terlepas dari cermin ② [@merosot] WIDE: kain jatuh di belakang Sekar, cerminnya terbuka penuh | aku=0.3 · akhir=0.8 | kain jatuh @jatuh · musik hening |
| s16 | Di cermin itu, buat pertama kalinya, aku lihat punggung Sekar. | ① [A] MEDIUM: bahu Sekar dari depan, di cermin di belakangnya mulai terlihat pantulan rambut dan bajunya | akhir=1.0 | none · musik hening |
| s17 | Punggungnya bolong. Kosong, sampai tembus ke depan. | ① [A] CLOSE-UP: pantulan punggung Sekar di cermin, lubang gelap besar di tengah punggungnya, bercak darah kering di sekeliling tepinya ② [@Kosong] DARI BAWAH: wajah Nisa di celah pintu, tangannya menutup mulut | bolong=0.9 · akhir=1.0 | hit @bolong · musik hening |
| s18 | Siulan itu angin. Angin yang lewat di lubang punggungnya. | ① [A] CLOSE-UP: ujung rambut dan kain baju Sekar tertarik angin ke arah lubang itu | akhir=0.9 | siulan @angin · musik hening |
| s19 | Aku mundur pelan-pelan. Lantainya bunyi. [SEKAR] "Nisa? Kamu lihat apa di belakangku?" | ① [B] DARI ATAS: tumit Nisa menginjak lantai kayu yang berderit ② [@Kamu] MEDIUM: [A] kepala Sekar terangkat ke arah pintu, tersenyum, mulutnya mengikuti suara | bunyi=0.8 · akhir=2.2 | derit @bunyi · musik hening |

**Layar pilihan:** tidak ada. Pilihan A/B mulai di Part 2.

**Caption:** Teman kosku nggak pernah ngebelakangin aku. Kukira dia sopan. Kalau kalian jadi Nisa, kalian bakal ngintip nggak? (Cerita fiksi)
**Hashtag:** #ArsipGelap #ceritahoror #sundelbolong #animasi3d
