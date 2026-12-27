# Jangan Dihitung (Part 1)

- **Premis:** Tari jadi guru pengganti di sekolah satu kelas di pinggir hutan bambu. Penjaga sekolah melarang muridnya dihitung. Tari menghitung juga, dan malamnya ada yang ikut menghitung. Rahasia dan ending ada di `jangan-dihitung-peta-seri.md`; jangan dibocorkan di caption atau sampul.
- **Mood:** horor
- **Gaya suara:** narator wanita muda, Tari menceritakan pengalamannya sendiri ke teman; suara penuh, jelas, tidak berbisik, tempo sedang. Suara Google TTS: Achernar. Tanpa efek. `vo_style` sama dengan `ibu_pulang1`, umur diganti 24
- **Aturan rekaman:** seluruh narasi direkam SATU kali utuh (tanpa `vo_bagian`), nada sekitar 200 Hz (selisih paling jauh 5%), laju 2,2-2,5 kata per detik, 10 rekaman
- **Suara tokoh:**
  - TARI: suara narator yang sama (Achernar), hanya untuk kalimat berlabel
  - PAK KARSO: pria, 62 tahun, Jawa, suara berat, pelan, dan lelah. Suara Google TTS: Algenib. Tanpa efek
  - LALA: anak perempuan, 10 tahun, ceria, manis, dan sopan. Tetap ceria walaupun sedang menakutkan. Suara Google TTS: Zephyr, nada dinaikkan. Tanpa efek
  - GILANG: anak laki-laki, 8 tahun, polos dan manja. Suara Google TTS: Leda, nada dinaikkan. Tanpa efek
- **Tokoh** (sama persis di semua part; dibuat sekali di Part 1 lalu `tokoh.blend` yang sama dipakai terus):
  - Tari: wanita, 24 tahun, Jawa, badan sedang, wajah oval, rambut hitam sebahu diikat setengah, kemeja biru muda lengan panjang yang pas sampai pergelangan, rok panjang hitam, sepatu pantofel hitam
  - Pak Karso: pria, 62 tahun, badan kurus agak bungkuk, rambut putih pendek, kumis tipis, kemeja cokelat pudar, celana kain hitam, sandal
  - Gilang: anak laki-laki, 8 tahun, rambut cepak, seragam SD (kemeja putih, celana merah), sandal biru
  - Nia: anak perempuan, 8 tahun, rambut bob, seragam SD (kemeja putih, rok merah)
  - Wahyu: anak laki-laki, 9 tahun, badan gemuk, seragam SD
  - Putri: anak perempuan, 9 tahun, rambut dikuncir kuda, seragam SD
  - Danu: anak laki-laki, 10 tahun, badan kurus, rambut agak panjang menutupi dahi, seragam SD
  - Lala: anak perempuan, 10 tahun, rambut dikepang dua, seragam SD yang warnanya sedikit lebih kusam. **Lengan seragamnya kependekan, dan makin pendek di tiap part:** Part 1 di atas pergelangan, Part 2 setengah lengan bawah, Part 3 di siku, Part 5 di bahu
  - Ibu Gilang: wanita, 34 tahun, daster cokelat, rambut digelung. Tidak berbicara
  - **Wewe gombel (wujud asli, Part 4 s14 dan Part 5 s15):** sangat tinggi, tua, rambut putih panjang awut-awutan, kebaya dan kain lurik lusuh yang menutup seluruh badan, kulit pucat, dua lengan yang sangat panjang sampai menyentuh lantai, kuku panjang. Harus langsung dikenali
- **Tempat** (ambil dari aset, seed dan warnanya tetap sama di semua part):
  - A: kelas tunggal sekolah desa, dinding dua warna, papan tulis, meja guru, enam bangku murid, jendela kaca menghadap halaman, lampu neon
  - B: halaman sekolah, teras kelas, gerbang kecil, hutan bambu tinggi tepat di belakangnya
  - C: kamar Tari di samping sekolah, satu kasur, satu jendela bergorden menghadap halaman B
  - D: dalam hutan bambu, jalan setapak sempit
  - E: jemuran di samping rumah Gilang (sudut kecil, hanya Part 2)
  - F: rumah Pak Karso, satu ruangan berdinding papan, satu meja, satu lampu teplok, foto di dinding (hanya Part 4)
- **Yang baru di part ini:** Semua tempat dan tokoh dasar, bunyi "ketukan bambu", dan lengan panjang yang terjulur dari hutan.
- **Aturan cerita di gambar (paling penting, karena penonton pasti ikut menghitung):**
  - Jumlah anak yang terlihat harus benar di setiap shot kelas. Part 1: enam. Part 2: lima (tanpa Gilang). Part 3: lima, lalu setelah lampu menyala tanpa Nia. Part 5 s05, s19-s22: lima (tanpa Lala). Part 5 s12: enam
  - Shot yang memuat semua anak cukup yang tertulis. Shot lain dibingkai pada 1-3 orang supaya render ringan
  - Lengan seragam Lala yang kependekan harus terbaca di tiap part, tapi jangan disorot sebelum Part 3
  - Lengan panjang: satu lengan mulus tanpa sambungan atau siku tambahan yang aneh, kulit pucat, jari panjang. Tidak boleh menembus lantai, tikar, atau bangku
  - Anak-anak TIDAK terluka. Tanpa darah, tanpa luka, tanpa adegan menyakiti. Mereka hanya digandeng, hilang, lalu ditemukan utuh
  - Bunyi khas "ketukan bambu": kayu bambu kosong diketuk, satu ketukan tiap 0,5 detik kecuali naskah meminta lebih pelan. Dibuat sekali di Part 1 lalu berkasnya dipakai di semua part. Jumlah ketukan HARUS sama dengan angka di kolom Efek
- **Aturan gambar:**
  - Remang, agak pudar, bayangan biru kehijauan, lampu kuning kecil. Jangan memakai `"nada": "hangat"`. Wajah, tangan, dan hantunya tetap terbaca di HP
  - Narasi adalah suara di atas gambar. Mulut Tari DIAM saat narasi dan hanya bergerak di kalimat berlabel `[TARI]`. Pakai `"narator_tokoh": "TARI"`; `"mulut": true` hanya di shot yang ada dialognya
  - Tidak ada tokoh yang menatap kamera. Arah pandang ditulis di tiap shot
  - Satu shot paling lama 4 detik, dan selalu ada satu gerakan yang terlihat
  - Kaki, lutut, dan betis tidak boleh menembus perabot. Duduk di kursi memakai `duduk_tepi` atau `sikap(n, 'duduk', kursi=)`
  - Bergegas memakai `walk` yang dipercepat, bukan `run-stealth` atau `jog`
  - Aset: `orang.py` untuk tokoh, `tempat.py` (`kelas`, `halaman_sekolah`, `hutan(jenis='bambu')`), `ruang.py` (`kamar`), `perabot.py`, `properti.py`, `hantu.py` (wewe gombel). Tanpa aset bergaya kartun
  - Ukuran file akhir di bawah 100 MB
- **Judul sampul:** KENAPA MURIDNYA / NGGAK BOLEH / DIHITUNG?
- **Gambar sampul:** WIDE: halaman sekolah malam, Gilang berjalan ke hutan bambu, tangannya digandeng lengan pucat yang sangat panjang dari dalam gelap
- **Watermark:** "Jangan Dihitung", "Part 1", dan "Arsip Gelap" sepanjang video

| Adegan | Narasi | Yang terlihat | Jeda | Efek |
| :--- | :--- | :--- | :--- | :--- |
| s01 | Absen boleh. Tapi muridnya jangan pernah kamu hitung. | ① [A] CLOSE-UP: tangan tua Pak Karso menyerahkan buku absen ke tangan Tari ② [@muridnya] WIDE: kelas dari depan, enam anak duduk diam di bangku, semuanya memandang Tari | boleh=0.4 · akhir=0.7 | none · musik redup |
| s02 | Itu pesan Pak Karso, penjaga sekolah, di hari pertamaku ngajar. | ① [A] MEDIUM: Pak Karso berdiri di ambang pintu kelas membawa sapu, memandang Tari | akhir=0.3 | none · musik redup |
| s03 | Namaku Tari. Aku jadi guru pengganti di desa kecil, di pinggir hutan bambu. | ① [B] WIDE: sekolah kecil di tepi hutan bambu yang tinggi, Tari berjalan masuk halaman membawa tas ② [@desa] MEDIUM: Tari berhenti dan memandangi hutan bambu yang bergoyang di belakang sekolah | akhir=0.4 | none · musik normal |
| s04 | Sekolahnya cuma satu kelas. Guru yang lama pergi, nggak pernah pamit. | ① [A] DARI ATAS: ruang kelas, Tari meletakkan tasnya di meja guru ② [@Guru] CLOSE-UP: kacamata berdebu di laci meja guru, jari Tari menyentuhnya | kelas=0.3 · akhir=0.4 | none · musik normal |
| s05 | [TARI] "Kenapa nggak boleh dihitung, Pak?" [PAK KARSO] "Nanti ada yang ikut ngitung." | ① [A] MEDIUM: Tari bertanya ke Pak Karso sambil tersenyum bingung, mulutnya mengikuti suara ② [@ada] CLOSE-UP: Pak Karso menjawab pelan, matanya ke jendela yang menghadap hutan, mulutnya mengikuti suara | Pak=0.5 · akhir=0.8 | none · musik redup |
| s06 | Kukira dia bercanda. Aku mulai absen. Gilang, Nia, Wahyu, Putri, Danu, Lala. | ① [A] DARI BALIK BAHU: dari belakang Tari, buku absen terbuka di tangannya, anak-anak di depannya mengacungkan tangan satu per satu ② [@Wahyu] MEDIUM: Danu di bangku paling belakang mengangkat tangan pelan, Lala di bangku depan mengangkat tangan tinggi | bercanda=0.3 · akhir=0.4 | none · musik normal |
| s07 | Lala ketua kelasnya. Dia paling rajin. [LALA] "Aku bantuin bagi bukunya, Bu." | ① [A] WIDE: Lala berdiri dan menghampiri meja guru dengan riang ② [@bantuin] CLOSE-UP: Lala tersenyum memandang Tari, mulutnya mengikuti suara | rajin=0.3 · akhir=0.4 | none · musik normal |
| s08 | Lengan bajunya kependekan. Katanya, belum sempat beli baru. | ① [A] MEDIUM: Lala membagikan buku, lengan seragamnya berhenti jauh di atas pergelangan | akhir=0.4 | none · musik normal |
| s09 | Yang aneh itu Danu. Dia nggak pernah ngomong, cuma ngelihatin aku terus. | ① [A] CLOSE-UP: Danu memandangi Tari tanpa berkedip dari bangku belakang ② [@cuma] DARI BALIK BAHU: dari belakang Danu, Tari di depan kelas berhenti menulis dan balas memandang | Danu=0.4 · akhir=0.6 | none · musik redup |
| s10 | Di bawah daftar absen ada tulisan kecil. Jumlah murid, lima. | ① [A] DARI ATAS: jari Tari menyusuri daftar nama di buku absen ② [@tulisan] CLOSE-UP: tulisan tangan "Jumlah murid: 5" di bawah daftar | kecil=0.4 · akhir=0.7 | none · musik redup |
| s11 | Padahal namanya ada enam. Kupikir, paling salah tulis. | ① [A] MEDIUM: Tari mengernyit memandangi buku, lalu menoleh ke anak-anak | enam=0.5 · akhir=0.5 | none · musik redup |
| s12 | Jadi waktu mereka baris mau pulang, kuhitung satu-satu. | ① [B] WIDE: sore, enam anak berbaris menyamping di halaman, Tari berdiri di depan mereka | akhir=0.5 | none · musik redup |
| s13 | Satu. Dua. Tiga. Empat. Lima. Enam. | ① [B] MEDIUM: telunjuk Tari bergerak melewati Gilang, Nia, dan Wahyu ② [@Tiga] CLOSE-UP: telunjuknya melewati Putri dan Danu, lalu berhenti di Lala yang tersenyum | Lima=0.4 · akhir=1.0 | none · musik hening |
| s14 | Begitu kusebut enam, bambunya berhenti goyang. Anak-anak langsung nunduk semua. | ① [B] WIDE: hutan bambu di belakang sekolah mendadak diam ② [@Anak-anak] DARI BAWAH: anak-anak menunduk bersamaan, hanya Lala yang tetap memandang Tari | goyang=0.6 · akhir=0.9 | none · musik hening |
| s15 | [PAK KARSO] "Ibu ngitung mereka, ya? Nanti malam, jangan keluar." | ① [B] CLOSE-UP: Pak Karso berbicara dengan wajah pucat, mulutnya mengikuti suara | ya=0.6 · akhir=0.9 | none · musik hening |
| s16 | Malamnya, dari hutan bambu, ada yang ngetuk-ngetuk. Pelan, satu-satu, kayak lagi ngitung. | ① [C] DARI ATAS: Tari berbaring di kamar, matanya terbuka ② [@Pelan] MEDIUM: Tari duduk dan menoleh ke jendela | akhir=1.6 | ketukan bambu 5x @ngetuk-ngetuk · musik hening |
| s17 | Aku ikut ngitung. Ketukannya berhenti di angka lima. | ① [C] CLOSE-UP: jari Tari terbuka satu per satu di atas selimut, berhenti di jari kelima | ngitung=0.5 · akhir=0.9 | none · musik hening |
| s18 | Kubuka gorden sedikit. Gilang lagi jalan sendirian, ke arah hutan. | ① [C] MEDIUM: tangan Tari menyibak gorden, matanya melihat ke luar ② [@lagi] WIDE: [B] halaman gelap, Gilang berjalan pelan membelakangi sekolah, satu tangannya terangkat ke samping | sedikit=0.5 · akhir=0.8 | none · musik hening |
| s19 | Bukan sendirian. Ada tangan yang ngegandeng dia. Panjang banget. | ① [B] CLOSE-UP: tangan kecil Gilang digenggam jari pucat yang panjang ② [@ngegandeng] DARI ATAS: lengan pucat itu terjulur melintasi seluruh halaman | dia=0.7 · akhir=1.0 | hit @tangan · musik hening |
| s20 | Yang punya tangan itu masih berdiri di dalam hutan. | ① [B] WIDE: lengan itu lurus dari Gilang sampai ke sela bambu, di ujungnya siluet tinggi berambut panjang | akhir=1.2 | rumble @masih · musik hening |
| s21 | [GILANG] "Bu Guru, aku dijemput Ibu, ya." | ① [B] MEDIUM: Gilang menoleh ke jendela kamar Tari, tersenyum polos, mulutnya mengikuti suara, lengan panjang itu mulai menariknya pelan | akhir=2.2 | none · musik hening |

**Layar pilihan:** tidak ada. Pilihan A/B mulai di Part 2.

**Caption:** Absen boleh, tapi muridnya jangan pernah dihitung. Coba kalian hitung sendiri, muridnya ada berapa? (Cerita fiksi)
**Hashtag:** #ArsipGelap #ceritahoror #wewegombel #animasi3d
