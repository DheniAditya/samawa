def L(s): return [tuple(x.strip() for x in b.split('|')) for b in s.strip().split('\n')]
KABAR={
'smp':L('''12 Januari 2027|Tim sains membawa pulang medali dari lomba tingkat kota|Tiga siswa kelas VIII meneliti cara menyaring air hujan dengan bahan dari dapur.
8 Januari 2027|Pekan literasi dibuka dengan tukar buku antarkelas|Setiap siswa membawa satu buku dan pulang dengan buku yang berbeda.
4 Januari 2027|Hari pertama semester genap dimulai dari halaman sekolah|Wali kelas menyambut siswa dan membagikan jadwal baru.
18 Desember 2026|Rapor semester ganjil dibagikan bersama orang tua|Orang tua bertemu wali kelas satu per satu sesuai jadwal.
11 Desember 2026|Klub robotik memamerkan karya di aula|Pengunjung boleh mencoba sendiri robot pemindah barang buatan siswa.
2 Desember 2026|Siswa kelas VII belajar membaca peta di alam terbuka|Kegiatan sehari penuh ini didampingi guru geografi dan pembina pramuka.'''),
'sd':L('''12 Januari 2027|Kelas empat menanam sayur di halaman belakang|Hasil panennya nanti dimasak bersama di kelas.
8 Januari 2027|Hari mendongeng bersama orang tua|Ayah dan ibu bergantian membacakan cerita di perpustakaan.
4 Januari 2027|Selamat datang kembali, semester genap dimulai|Guru menyambut siswa di gerbang dengan permainan pagi.
18 Desember 2026|Pentas akhir semester penuh tepuk tangan|Setiap kelas menampilkan satu lagu atau drama pendek.
11 Desember 2026|Kelas dua belajar menimbang di pasar mini|Siswa bergantian menjadi penjual dan pembeli.
2 Desember 2026|Lomba sepeda hias meriahkan hari anak|Semua bahan hiasan memakai barang bekas dari rumah.'''),
'smk':L('''12 Januari 2027|Siswa kelas XII mulai praktik kerja di pabrik mitra|Program berjalan tiga bulan dengan pembimbing dari sekolah dan pabrik.
8 Januari 2027|Mesin baru tiba di bengkel, guru berlatih lebih dulu|Siswa mulai memakainya pada pekan ketiga Januari.
4 Januari 2027|Jadwal uji kompetensi semester genap|Cek jadwal per jurusan dan dokumen yang perlu dibawa.
18 Desember 2026|Pameran karya siswa dikunjungi calon mitra industri|Alat pengering sepatu buatan kelas XI paling banyak ditanya.
11 Desember 2026|Alumni berbagi cerita tentang bulan pertama bekerja|Sesi tanya jawab berlangsung sampai sore.
2 Desember 2026|Kelas wirausaha membuka toko di halaman sekolah|Pembukuan dan pelayanan dikerjakan penuh oleh siswa.'''),
'asrama':L('''12 Januari 2027|Ujian terbuka hafalan disaksikan orang tua|Santri menyetorkan hafalan di hadapan penguji dan keluarga.
8 Januari 2027|Kelas bahasa Arab mementaskan drama pendek|Naskah ditulis sendiri oleh santri kelas VIII.
4 Januari 2027|Santri kembali ke asrama, semester genap dimulai|Panduan barang bawaan sudah dikirim ke wali santri.
18 Desember 2026|Jadwal penjemputan libur semester|Orang tua dapat memilih jam penjemputan agar tidak antre.
11 Desember 2026|Kerja bakti menata kebun asrama|Setiap kamar merawat satu petak tanaman.
2 Desember 2026|Klub sains santri lolos ke babak provinsi|Mereka membuat alat pengukur kelembapan tanah.'''),
'alam':L('''12 Januari 2027|Panen padi pertama dari sawah kelas lima|Beras hasil panen dibawa pulang oleh setiap keluarga.
8 Januari 2027|Menghitung burung di tepi sungai|Catatan siswa menjadi bahan pelajaran matematika pekan ini.
4 Januari 2027|Semester genap dibuka dengan jalan pagi|Rutenya melewati kebun, sawah, dan mata air.
18 Desember 2026|Pasar kecil di bawah pohon|Siswa menjual sayur dan kue buatan sendiri.
11 Desember 2026|Belajar membuat pupuk dari sisa dapur|Setiap kelas mengelola satu wadah kompos.
2 Desember 2026|Berkemah semalam di halaman sekolah|Kelas enam memasak makan malam bersama.'''),
'seni':L('''12 Januari 2027|Pameran akhir semester dibuka untuk umum|Lebih dari separuh karya dibuat di luar jam pelajaran.
8 Januari 2027|Kelas sketsa menggambar di stasiun kota|Siswa belajar menangkap gerak orang dalam hitungan menit.
4 Januari 2027|Jadwal studio semester genap|Studio kini buka sampai pukul empat sore.
18 Desember 2026|Mural baru di dinding perpustakaan|Rancangannya dipilih lewat pemungutan suara siswa.
11 Desember 2026|Belajar mencampur warna dari bahan alami|Kunyit, daun jati, dan arang menjadi cat.
2 Desember 2026|Pentas musik kecil di jam istirahat|Setiap Rabu panggung terbuka untuk siapa saja.''')}
PROG={
'smp':('Belajar sesuai minat',L('''flask|Kelas Sains|Praktikum setiap pekan dan bimbingan lomba bagi yang berminat.
book|Kelas Bahasa|Inggris aktif, Arab, dan latihan pidato di depan teman.
gear|Robotik|Merakit dan menulis program sederhana dari kelas VII.
heart|Pembinaan karakter|Wali kelas mendampingi kebiasaan baik setiap hari.
cup|Olahraga|Futsal, bulu tangkis, dan basket dengan jadwal latihan tetap.
art|Seni dan media|Menggambar, musik, dan membuat video pendek.''')),
'sd':('Kegiatan yang mereka tunggu',L('''book|Membaca pagi|Lima belas menit membaca buku pilihan sendiri sebelum pelajaran.
flask|Percobaan sains|Mencampur, menimbang, dan mencatat apa yang terjadi.
art|Kelas seni|Melukis, membentuk tanah liat, dan bernyanyi bersama.
leaf|Kebun kecil|Setiap kelas merawat satu petak tanaman.
users|Main bersama|Permainan kelompok untuk belajar berbagi dan menunggu giliran.
heart|Mengaji dan adab|Pembiasaan doa, salam, dan merapikan barang sendiri.''')),
'smk':('Jurusan yang bisa Anda pilih',L('''gear|Teknik Mekatronika|Merakit dan merawat mesin yang digerakkan listrik dan komputer.
tool|Teknik Mesin|Mengoperasikan mesin bubut, las, dan CNC dengan aman.
bolt|Teknik Listrik|Memasang instalasi rumah dan panel kendali.
doc|Bisnis Digital|Mengelola toko daring, foto produk, dan pembukuan.
truck|Teknik Otomotif|Servis motor dan mobil di bengkel sekolah.
art|Desain Grafis|Membuat kemasan, poster, dan video promosi.''')),
'asrama':('Program unggulan',L('''book|Tahfiz|Target hafalan pribadi dengan setoran pagi dan petang.
chat|Bahasa Arab dan Inggris|Dipakai bergantian dalam percakapan sehari-hari di asrama.
flask|Sains|Praktikum dan bimbingan olimpiade untuk yang berminat.
heart|Adab dan kemandirian|Pengasuh mendampingi kebiasaan harian santri.
cup|Olahraga|Panahan, futsal, dan bela diri pada sore hari.
home|Kehidupan asrama|Kamar kecil dengan satu pengasuh yang mengenal tiap santri.''')),
'alam':('Belajar di luar ruang',L('''leaf|Kelas kebun|Menanam, merawat, dan memanen makanan sendiri.
pin|Jelajah pekanan|Setiap Kamis berjalan ke sawah, sungai, atau hutan kecil.
book|Baca di bawah pohon|Perpustakaan keliling yang pindah tempat tiap pekan.
art|Kerajinan tangan|Menganyam, mengukir, dan mewarnai kain dengan daun.
flask|Catatan alam|Mengamati cuaca, serangga, dan tanaman lalu menuliskannya.
users|Permainan tradisional|Egrang, bakiak, dan lompat tali saat istirahat.''')),
'seni':('Pilihan kelas',L('''art|Lukis|Cat air, akrilik, dan minyak dari dasar.
doc|Sketsa|Menggambar cepat orang, benda, dan ruang.
star|Musik|Gitar, piano, dan paduan suara kelompok kecil.
users|Teater|Olah suara, gerak, dan naskah pendek.
box|Keramik|Membentuk dan membakar tanah liat sendiri.
search|Fotografi|Belajar cahaya dan bercerita lewat gambar.'''))}
TENT={
'smp':[('Kelas kecil, guru yang mengenal tiap siswa',['Kami membatasi jumlah siswa per kelas supaya setiap anak punya kesempatan bertanya dan dijawab.','Pelajaran berjalan pagi sampai siang. Sore hari diisi klub sesuai minat siswa.']),
('Sekolah yang dekat dengan orang tua',['Perkembangan belajar dikabarkan setiap bulan, bukan hanya saat pembagian rapor.','Orang tua dapat bertemu wali kelas dengan membuat janji lewat WhatsApp.']),
('Tempat mencoba, salah, lalu mencoba lagi',['Siswa mengerjakan proyek nyata setiap semester dan menjelaskan hasilnya di depan orang tua.','Guru menilai proses belajar, bukan hanya hasil akhirnya.']),
('Disiplin yang ramah dan jelas',['Aturan sekolah dibuat bersama dan ditulis dengan bahasa yang mudah dipahami siswa.','Kakak kelas ikut mendampingi adik kelas sejak pekan pertama.'])],
'sd':[('Hari sekolah yang membuat anak ingin kembali',['Pagi dimulai dengan salam dan permainan singkat, lalu pelajaran dengan banyak bergerak.','Setiap kelas didampingi dua guru, sehingga anak yang butuh waktu lebih tetap terbantu.']),
('Belajar lewat bermain dan bertanya',['Anak belajar membaca, berhitung, dan bekerja sama lewat kegiatan yang mereka kerjakan sendiri.','Kemajuan kecil dicatat dan dibagikan ke orang tua setiap akhir pekan.']),
('Aman, hangat, dan dekat rumah',['Gerbang dijaga, penjemput dicatat, dan guru piket menemani sampai semua anak dijemput.','Kantin menyediakan makan siang rumahan dengan menu yang diumumkan tiap pekan.'])],
'smk':[('Belajar dengan alat yang dipakai di tempat kerja',['Bengkel kami buka sepanjang jam sekolah, dan setiap siswa punya jadwal memegang mesin sendiri.','Guru mengajar bersama praktisi, sehingga kebiasaan kerja ikut dipelajari sejak kelas X.']),
('Dari bengkel sekolah ke tempat kerja',['Siswa menjalani praktik kerja di kelas XII dengan pembimbing dari sekolah dan tempat praktik.','Yang ingin kuliah mendapat bimbingan ujian masuk sejak semester lima.'])],
'asrama':[('Pesantren dan sekolah dalam satu lingkungan',['Pagi hari santri mengikuti pelajaran sekolah, sore dan malam diisi hafalan, bahasa, dan kegiatan asrama.','Setiap kamar memiliki pengasuh yang tinggal bersama santri dan memberi kabar rutin ke orang tua.']),
('Ilmu, adab, dan kebiasaan baik',['Hari dimulai sebelum subuh dan ditutup dengan muhasabah singkat bersama pengasuh.','Orang tua dapat berkunjung setiap akhir pekan pertama dan menelepon sesuai jadwal.'])],
'alam':[('halaman kami lebih luas daripada kelas kami',['anak belajar sambil berjalan, menanam, dan mengamati. buku tetap dibaca, sering kali di bawah pohon.','jumlah siswa kami jaga tetap kecil agar guru bisa mengikuti rasa ingin tahu setiap anak.'])],
'seni':[('Studio yang buka setiap hari',['Siswa datang ke studio sebelum, saat, dan sesudah pelajaran untuk mengerjakan karyanya.','Pelajaran umum tetap berjalan penuh, dengan jadwal yang memberi ruang untuk berlatih seni.'])]}
NILAI=L('''heart|Jujur|Berani mengakui kesalahan dan memperbaikinya.
users|Peduli|Membantu teman tanpa menunggu diminta.
star|Tekun|Menyelesaikan apa yang sudah dimulai.
shield|Tanggung jawab|Menjaga amanah, barang, dan waktu.''')
MISI=L('''Kelas yang aktif|Siswa bertanya, mencoba, dan menjelaskan dengan bahasanya sendiri.
Guru yang terus belajar|Guru berlatih bersama setiap pekan dan saling mengunjungi kelas.
Kebiasaan baik|Ibadah, kebersihan, dan sopan santun dilatih setiap hari.
Orang tua sebagai mitra|Kabar perkembangan siswa dikirim rutin dan dibicarakan bersama.''')
GURU={'umum':L('''Bu Ratna Wulandari|Kepala sekolah
Pak Hendra Saputra|Matematika
Bu Laila Nurhasanah|Bahasa Indonesia
Pak Yusuf Maulana|IPA
Bu Dewi Anggraini|Bahasa Inggris
Pak Arif Budiman|Olahraga
Bu Sinta Maharani|Seni budaya
Pak Fajar Ramadhan|Informatika'''),
'sd':L('''Bu Ratna Wulandari|Kepala sekolah
Bu Mira Lestari|Wali kelas 1
Bu Hana Safitri|Wali kelas 2
Pak Yusuf Maulana|Wali kelas 3
Bu Dewi Anggraini|Wali kelas 4
Pak Arif Budiman|Wali kelas 5
Bu Sinta Maharani|Wali kelas 6
Pak Fajar Ramadhan|Olahraga'''),
'smk':L('''Pak Hendra Saputra|Kepala sekolah
Pak Bagus Wicaksono|Teknik Mekatronika
Bu Laila Nurhasanah|Bisnis Digital
Pak Yusuf Maulana|Teknik Mesin
Bu Dewi Anggraini|Bahasa Inggris
Pak Arif Budiman|Teknik Listrik
Bu Sinta Maharani|Desain Grafis
Pak Fajar Ramadhan|Hubungan industri'''),
'asrama':L('''Ustaz Hasan Basri|Pimpinan sekolah
Ustazah Laila Nurhasanah|Pembina tahfiz putri
Ustaz Yusuf Maulana|Pembina tahfiz putra
Ustaz Fajar Ramadhan|Bahasa Arab
Ustazah Dewi Anggraini|Bahasa Inggris
Pak Arif Budiman|IPA
Bu Sinta Maharani|Matematika
Ustaz Bagus Wicaksono|Kepala asrama'''),
'seni':L('''Bu Ratna Wulandari|Kepala sekolah
Pak Bagus Wicaksono|Lukis
Bu Laila Nurhasanah|Sketsa
Pak Yusuf Maulana|Musik
Bu Dewi Anggraini|Teater
Pak Arif Budiman|Fotografi
Bu Sinta Maharani|Keramik
Pak Fajar Ramadhan|Sejarah seni''')}
AGENDA=L('''18 Jan|Pertemuan orang tua|Aula sekolah, pukul 09.00
26 Jan|Hari terbuka|Tur kelas dan tanya jawab dengan guru
9 Feb|Tes masuk gelombang I|Bawa kartu peserta dan alat tulis
20 Feb|Pameran karya siswa|Terbuka untuk umum sampai sore''')
FAQ=L('''Kapan pendaftaran siswa baru dibuka?|Gelombang pertama dibuka Januari dan gelombang kedua April. Jadwal lengkap ada di halaman Berita.
Apakah orang tua boleh melihat sekolah dulu?|Boleh. Hubungi kami untuk memilih hari kunjungan, lalu guru akan menemani Anda berkeliling.
Apakah ada keringanan biaya?|Ada, untuk siswa berprestasi dan keluarga yang membutuhkan. Tanyakan syaratnya ke panitia PSB.
Bagaimana cara mendapat kabar dari sekolah?|Pengumuman umum tampil di website, sedangkan kabar kelas dikirim wali kelas lewat WhatsApp.''')
PSB=L('''Isi formulir|Lewat website atau datang ke sekolah.
Ikut seleksi|Tes singkat dan wawancara dengan orang tua.
Lihat pengumuman|Hasil dikirim ke nomor WhatsApp Anda.
Daftar ulang|Lengkapi berkas dan pilih seragam.''')
SAMBUT=('Selamat datang di sekolah kami',['Terima kasih sudah berkunjung. Website ini kami siapkan supaya Anda dapat mengenal guru, kegiatan, dan suasana belajar di sekolah.','Jika ada yang belum terjawab, silakan datang atau kirim pesan. Kami senang mengobrol dengan calon orang tua siswa.'])
