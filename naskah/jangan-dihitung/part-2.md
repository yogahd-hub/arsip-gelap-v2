# Jangan Dihitung (Part 2)

- **Premis:** Paginya tidak ada yang ingat Gilang, bahkan ibunya. Angka di daftar absen berubah jadi empat, padahal di kelas masih ada lima anak. Berarti satu di antaranya bukan anak. Rahasia dan ending ada di `jangan-dihitung-peta-seri.md`; jangan dibocorkan di caption atau sampul.
- **Mood:** horor
- **Gaya suara:** narator wanita muda, Tari menceritakan pengalamannya sendiri ke teman; suara penuh, jelas, tidak berbisik, tempo sedang. Suara Google TTS: Achernar. Tanpa efek. `vo_style` sama dengan `ibu_pulang1`, umur diganti 24
- **Aturan rekaman:** seluruh narasi direkam SATU kali utuh (tanpa `vo_bagian`), nada sekitar 200 Hz (selisih paling jauh 5%), laju 2,2-2,5 kata per detik, 10 rekaman
- **Suara tokoh:**
  - TARI: suara narator yang sama (Achernar), hanya untuk kalimat berlabel
  - PAK KARSO: pria, 62 tahun, Jawa, suara berat, pelan, dan lelah. Suara Google TTS: Algenib. Tanpa efek
  - LALA: anak perempuan, 10 tahun, ceria, manis, dan sopan. Tetap ceria walaupun sedang menakutkan. Suara Google TTS: Zephyr, nada dinaikkan. Tanpa efek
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
- **Yang baru di part ini:** Halaman rumah Gilang (hanya jemuran dan sudut tembok, memakai halaman sekolah yang disusun ulang).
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
- **Judul sampul:** YANG MANA / YANG BUKAN / ANAK?
- **Gambar sampul:** WIDE: lima anak SD duduk di kelas, semuanya menoleh ke arah Tari dengan wajah datar
- **Watermark:** "Jangan Dihitung", "Part 2", dan "Arsip Gelap" sepanjang video

| Adegan | Narasi | Yang terlihat | Jeda | Efek |
| :--- | :--- | :--- | :--- | :--- |
| s01 | Kukejar Gilang sampai ke pinggir hutan bambu. | ① [B] WIDE: Tari berjalan cepat melintasi halaman gelap membawa senter, terlihat dari depan (`walk` dipercepat) | akhir=0.6 | none · musik redup |
| s02 | Namaku Tari. Kemarin aku ngitung muridku, padahal sudah dilarang. | ① [D] CLOSE-UP: wajah Tari terengah diterangi senter, matanya mencari di antara bambu | akhir=0.4 | none · musik redup |
| s03 | Dia sudah nggak ada. Yang ketinggalan cuma sandalnya, sebelah kiri. | ① [D] MEDIUM: senter Tari menyapu batang-batang bambu yang kosong ② [@ketinggalan] DARI ATAS: satu sandal biru kecil di tanah, tangan Tari memungutnya | ada=0.5 · akhir=0.7 | none · musik hening |
| s04 | Paginya bangku Gilang kosong. Kutanya ke anak-anak, Gilang mana? | ① [A] WIDE: pagi, lima anak duduk di kelas, satu bangku kosong, Tari berdiri di depan ② [@Kutanya] MEDIUM: Tari memandang mereka satu per satu, tangannya menggenggam sandal biru | kosong=0.4 · akhir=0.5 | none · musik redup |
| s05 | [LALA] "Gilang siapa, Bu?" Nggak ada satu pun yang ketawa. | ① [A] CLOSE-UP: Lala memiringkan kepala memandang Tari, mulutnya mengikuti suara ② [@satu] DARI BALIK BAHU: dari belakang Tari, lima wajah anak memandanginya datar | Bu=0.6 · akhir=0.8 | none · musik hening |
| s06 | Kubuka daftar absen. Namanya hilang, kayak nggak pernah ditulis. | ① [A] DARI ATAS: buku absen terbuka, baris pertama kosong bersih ② [@kayak] CLOSE-UP: jempol Tari menggosok baris kosong itu | absen=0.4 · akhir=0.6 | none · musik redup |
| s07 | Angka di bawahnya juga berubah. Jumlah murid, empat. | ① [A] MEDIUM: Tari mendekatkan buku itu ke wajahnya, matanya melebar ② [@berubah] CLOSE-UP: tulisan tangan yang sama, "Jumlah murid: 4" | berubah=0.4 · akhir=0.8 | none · musik hening |
| s08 | Padahal di depanku masih ada lima anak. Dari kemarin memang selalu lebih satu. | ① [A] WIDE: lima anak di bangkunya, terlihat jelas satu per satu ② [@kemarin] MEDIUM: Tari menutup buku absen pelan-pelan, matanya tidak lepas dari mereka | anak=0.8 · akhir=1.0 | none · musik hening |
| s09 | Aku datangi rumah Gilang. Ibunya lagi jemur seragam kecil. | ① [E] WIDE: ibu Gilang menjemur seragam SD kecil di tali jemuran, Tari menghampiri dari samping ② [@lagi] CLOSE-UP: seragam kecil bergoyang di jemuran, tangan ibunya berhenti di jepitan | Gilang=0.3 · akhir=0.5 | none · musik normal |
| s10 | Kutanya, ini seragam siapa? Dia mikir lama. Katanya, nggak tahu. | ① [E] DARI BALIK BAHU: dari belakang Tari, ibu itu memandangi seragam dengan bingung ② [@mikir] CLOSE-UP: wajah ibu itu, matanya berkaca-kaca tanpa tahu kenapa | siapa=0.6 · lama=0.7 · akhir=0.9 | none · musik redup |
| s11 | [TARI] "Bapak ingat Gilang, kan?" Pak Karso langsung nutup pintu kelas. | ① [A] MEDIUM: Tari menunjukkan sandal biru ke Pak Karso, mulutnya mengikuti suara ② [@langsung] WIDE: Pak Karso menarik pintu kelas sampai tertutup, anak-anak masih di dalam | kan=0.5 · akhir=0.5 | none · musik redup |
| s12 | [PAK KARSO] "Yang masih ingat cuma yang pernah ngitung, Bu." | ① [B] CLOSE-UP: Pak Karso berbicara pelan di teras kelas, mulutnya mengikuti suara, matanya menghindari Tari | akhir=0.9 | none · musik hening |
| s13 | Berarti dia juga pernah ngitung, dan selama ini diam aja. | ① [B] MEDIUM: Tari memandangi Pak Karso yang menunduk meremas topinya | akhir=0.9 | none · musik hening |
| s14 | [PAK KARSO] "Malam, dia di hutan. Kalau siang, dia duduk di kelas Ibu." | ① [B] DARI BAWAH: Pak Karso menoleh ke jendela kelas, mulutnya mengikuti suara ② [@siang] CLOSE-UP: wajah Tari dari samping, perlahan menoleh ke jendela yang sama | hutan=0.6 · akhir=1.0 | rumble @duduk · musik hening |
| s15 | Aku nengok ke jendela. Lima-limanya lagi ngelihatin aku. | ① [B] WIDE: lima wajah anak berjajar di balik kaca jendela kelas, semuanya memandang Tari | jendela=0.6 · akhir=1.2 | hit @Lima-limanya · musik hening |
| s16 | Salah satu dari mereka bukan anak. | ① [B] CLOSE-UP: kamera bergeser pelan melewati wajah Nia, Wahyu, Putri, Danu, Lala di balik kaca | akhir=1.0 | none · musik hening |
| s17 | Sorenya, Danu berdiri sendirian di pinggir hutan. Dia dadah ke seseorang. | ① [B] WIDE: sore, Danu berdiri menghadap hutan bambu, satu tangannya melambai ② [@Dia] MEDIUM: Tari berhenti di teras, memandangi Danu | hutan=0.5 · akhir=0.7 | none · musik redup |
| s18 | Dari dalam hutan, ada tangan panjang yang dadah balik. | ① [D] CLOSE-UP: di sela bambu gelap, tangan pucat berjari panjang melambai pelan | akhir=1.3 | hit @tangan · musik hening |
| s19 | Matahari mulai turun. Sebentar lagi, dia pasti ngitung lagi. | ① [B] DARI BAWAH: langit jingga redup di atas pucuk bambu, Tari memandangi matahari turun | turun=0.4 · akhir=0.6 | none · musik redup |
| s20 | Kalian jadi aku, pilih mana? Kumpulin semua anak di kelas, atau cari Gilang ke hutan sekarang? | ① [A] MEDIUM: pintu kelas terbuka, lampunya menyala, Lala dan Putri berdiri di ambangnya, wajah mereka di tengah ② [@cari] WIDE: [D] jalan setapak masuk ke hutan bambu yang gelap, jalannya di tengah | mana=0.4 · akhir=0.6 | none · musik hening |

**Layar pilihan** (gambar freeze dengan efek detik)
- A: "KUMPULIN SEMUA / DI KELAS", menyala di kata "Kumpulin"
- B: "CARI GILANG / KE HUTAN", menyala di kata "cari"
- Kartu akhir: "TULIS A ATAU B DI KOMENTAR". Jangan menulis "suara terbanyak" atau "PILIHAN KALIAN"
- Lanjut: Part 3

**Caption:** Di daftar tertulis empat, di kelas ada lima. Menurut kalian yang mana? A kumpulin semua anak di kelas, atau B cari Gilang ke hutan? (Cerita fiksi)
**Hashtag:** #ArsipGelap #ceritahoror #wewegombel #animasi3d
