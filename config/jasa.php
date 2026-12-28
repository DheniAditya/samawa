<?php

// Jasa website di shafwah.id: /website-sekolah dan /website-perusahaan.
// Harga, daftar desain, dan daftar halaman diatur di sini. Setelah mengubahnya di hosting: php artisan config:clear
//
// desain     : 'Judul Desain' => 'kata kunci pencarian'. Gambarnya di public/jasa/{sekolah|perusahaan}/desain/,
//              nama file mengikuti judul: judul-desain.webp (1200x1500) dan judul-desain-kecil.webp (560x700).
// paket      : harga pesanan via website dibaca dari sini. halaman = jumlah halaman yang bisa dipilih (null = semua), revisi = kuota revisi.
// tahunan    : biaya domain + hosting per tahun. terpisah = true: ditagih sejak tahun pertama, di luar harga paket (masuk Biaya tambahan, dibayar saat pelunasan).
//              Tanpa terpisah: tahun pertama sudah termasuk harga paket.
// khusus     : halaman yang hanya tersedia di paket tertentu.
// tercentang : jumlah halaman pertama yang langsung tercentang di "Susun halaman website Anda".

return [

    'sekolah' => [
        'nama' => 'Shafwah Website Sekolah',
        'sebutan' => 'sekolah',
        'instagram' => 'buatwebsekolah', // kosongkan ('') untuk menyembunyikan
        'paket' => [
            'Bronze' => ['harga' => 'Rp750.000', 'tahunan' => 'Rp300.000', 'halaman' => 5, 'revisi' => 3],
            'Gold' => ['harga' => 'Rp1.500.000', 'tahunan' => 'Rp500.000', 'halaman' => null, 'revisi' => 6],
            'Platinum' => ['harga' => 'Rp2.500.000', 'tahunan' => 'Rp750.000', 'halaman' => null, 'revisi' => 10],
        ],
        'custom' => 'Rp750.000',
        'desain' => [
            'Fresh Teal and Yellow' => 'biru toska kuning foto kampus',
            'Playful Teal and Orange' => 'toska oranye pendaftaran siswa baru psb',
            'Bold Navy and Gold' => 'biru kuning tegas',
            'Cheerful Blue and Orange' => 'biru oranye ceria',
            'Classic Navy and Amber' => 'biru kuning berita pengumuman',
            'Formal Blue and Yellow' => 'biru kuning sambutan agenda',
            'Soft Blue and Lemon' => 'biru kuning lengkung multi kampus',
            'Modern Purple and Blue' => 'ungu biru modern',
            'Casual Gold and Teal' => 'hijau emas pesantren boarding islami',
            'Industrial Black and Orange' => 'hitam oranye teknik mesin',
            'Sunny Yellow and Black' => 'kuning hitam berani aktif berita',
            'Warm Ochre and Maroon' => 'kuning merah marun guru jadwal harian',
            'Royal Blue and Ice' => 'biru putih program belajar',
            'Retro Cream and Maroon' => 'krem merah marun klasik gedung berita',
            'Happy Aqua and Apricot' => 'toska oranye ceria anak kegiatan',
            'Playful Cobalt and Yellow' => 'biru kuning klub ekstrakurikuler kreatif',
            'Dreamy Mint and Coral' => 'hijau muda koral awan ramah anak tk paud',
            'Organic Cream and Olive' => 'krem hijau sekolah alam kebun daun',
            'Artsy Ink and Crimson' => 'hitam merah seni lukis bakat',
            'Radiant Dusk and Navy' => 'jingga biru tua asrama tahfiz islami pesantren',
        ],
        'halaman' => ['Beranda', 'Profil', 'Guru', 'Berita', 'Galeri', 'Kontak', 'PSB', 'Agenda', 'Prestasi', 'Ekstrakurikuler', 'Fasilitas', 'Unduhan'],
        'khusus' => ['PSB' => ['Platinum']],
        'tercentang' => 6,
    ],

    'perusahaan' => [
        'nama' => 'Shafwah Website Perusahaan',
        'sebutan' => 'perusahaan',
        'instagram' => '',
        'terpisah' => true,
        'paket' => [
            'Bronze' => ['harga' => 'Rp500.000', 'tahunan' => 'Rp400.000', 'halaman' => 5, 'revisi' => 3],
            'Gold' => ['harga' => 'Rp1.000.000', 'tahunan' => 'Rp650.000', 'halaman' => null, 'revisi' => 6],
            'Platinum' => ['harga' => 'Rp1.750.000', 'tahunan' => 'Rp1.000.000', 'halaman' => null, 'revisi' => 10],
        ],
        'custom' => 'Rp750.000',
        'desain' => [
            'Bold Red and Charcoal' => 'merah abu konstruksi kontraktor bangunan',
            'Clean Blue and White' => 'biru putih logistik ekspedisi kargo',
            'Elegant Green and Brass' => 'hijau emas properti arsitek interior',
            'Fresh Leaf and Lime' => 'hijau daun agribisnis pertanian perkebunan',
            'Formal Navy and Silver' => 'biru tua perak hukum konsultan keuangan',
            'Warm Chili and Butter' => 'merah kuning kuliner katering restoran',
            'Modern Violet and Mint' => 'ungu hijau teknologi software aplikasi',
            'Calm Aqua and Coral' => 'toska koral klinik kesehatan',
            'Industrial Steel and Yellow' => 'abu kuning pabrik manufaktur mesin',
            'Sunny Sky and Orange' => 'biru oranye travel wisata tour',
            'Vivid Sunset and Cobalt' => 'oranye biru kargo logistik pengiriman kapal',
            'Bold Mustard and Rust' => 'kuning merah bata konsultan bisnis',
            'Deep Blue and White' => 'biru putih aplikasi software teknologi',
            'Vintage Cream and Red' => 'krem merah apartemen properti retro',
            'Zesty Teal and Peach' => 'hijau toska persik kuliner roti makanan',
            'Lively Indigo and Lemon' => 'ungu kuning jasa cat rumah renovasi',
            'Gentle Mint and Berry' => 'hijau muda merah muda penerbit buku percetakan',
            'Fresh Ivory and Sage' => 'putih hijau teh kebun minuman herbal',
            'Creative Ink and Scarlet' => 'hitam merah biru kuning arsitek desain rumah',
            'Cheerful Yellow and Walnut' => 'kuning cokelat mebel furniture kayu jati',
        ],
        'halaman' => ['Beranda', 'Profil', 'Layanan', 'Portofolio', 'Berita', 'Kontak', 'Katalog Produk', 'Tim', 'Klien', 'Rekrutmen', 'Sertifikat', 'Unduhan'],
        'khusus' => ['Rekrutmen' => ['Platinum']],
        'tercentang' => 6,
    ],
];
