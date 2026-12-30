"""Desain yang latar halaman utamanya video. Video diputar langsung dari Pexels; gambar pembukanya di public/jasa/foto/video-*.webp.

berkas: dicoba berurutan oleh peramban. tutup: lapisan warna di atas video susunan laptop,
untuk desain yang foto lamanya sudah memuat lapisan warna sendiri. posisi, posisi_hp: bagian video yang dipertahankan saat terpotong.
"""
_P='https://videos.pexels.com/video-files/'
def _v(id,berkas,ket,tutup='',posisi='',posisi_hp=''): return dict(posisi=posisi,posisi_hp=posisi_hp,id=id,berkas=[_P+f'{id}/{b}.mp4' for b in berkas.split()],ket=ket,tutup=tutup)
VIDEO={
 'fresh-teal-and-yellow':_v(30284506,'12981740_1920_1080_30fps','Kampus dari udara di antara pepohonan','linear-gradient(90deg,rgba(6,84,108,.92) 0,rgba(8,104,122,.78) 42%,rgba(9,100,108,.56) 78%,rgba(9,100,108,.48))'),
 'classic-navy-and-amber':_v(8500476,'8500476-hd_1920_1080_30fps','Siswa berdiri di depan pintu sekolah'),
 'casual-gold-and-teal':_v(34275277,'14521123_1920_1080_30fps','Masjid berkubah banyak dari udara','linear-gradient(180deg,rgba(9,38,43,.72) 0,rgba(9,38,43,.66) 60%,rgba(9,38,43,.86))'),
 'elegant-emerald-and-gold':_v(7490419,'7490419-hd_1920_1080_25fps 7490419-uhd_2560_1440_25fps','Kampus beratap merah di kaki bukit'),
 'bold-navy-and-gold':_v(7683332,'7683332-hd_1920_1080_30fps','Tiga siswa berjalan bersama di halaman kampus','linear-gradient(180deg,rgba(16,29,84,.5) 0,rgba(16,29,84,.62))','100% 50%'),
 'cheerful-blue-and-orange':_v(8499700,'8499700-hd_1920_1080_30fps','Siswa berlari menuju tangga sekolah'),
 'clean-blue-and-white':_v(4292301,'4292301-hd_1920_1080_25fps 4292301-uhd_2560_1440_25fps','Pekerja gudang menarik palet barang'),
 'elegant-green-and-brass':_v(40808151,'17436667_1920_1080_30fps','Rumah modern dengan taman tropis'),
 'fresh-leaf-and-lime':_v(4137372,'4137372-hd_1920_1080_25fps','Petani memanen di kebun'),
 'formal-navy-and-silver':_v(4687098,'4687098-hd_1920_1080_24fps 4687098-uhd_2560_1440_24fps','Gedung kantor kaca dari udara'),
 'sunny-sky-and-orange':_v(33339624,'14196145_1920_1080_30fps 14196145_2560_1440_30fps','Resor di tepi pantai dari udara','linear-gradient(180deg,rgba(214,238,252,.6) 0,rgba(214,238,252,.55) 30%,rgba(214,238,252,0) 52%)'),
 'solid-onyx-and-crimson':_v(5434223,'5434223-hd_1920_1080_24fps','Dua pekerja berjalan di proyek bangunan',posisi_hp='12% 50%'),
}
