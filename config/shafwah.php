<?php

// Nama merek berganti: samawa.id -> shafwah.id (22 Des 2026). Variabel lama SAMAWA_* di .env tetap dibaca.
$env = fn (string $key, $default = null) => env('SHAFWAH_'.$key, env('SAMAWA_'.$key, $default));

return [

<<<<<<< Updated upstream:config/samawa.php
    // Nama merek yang tampil di situs. Nama lama di .env (samawa… / sakinah…) diabaikan.
    'brand' => (($b = trim((string) env('SAMAWA_BRAND', ''))) !== '' && ! preg_match('/^(samawa|sakinah)/i', $b)) ? $b : 'shafwah.id',
=======
    // Nama merek yang tampil di situs. Nama lama di .env (samawa…, sakinah…) diabaikan.
    'brand' => (($b = trim((string) $env('BRAND', ''))) !== '' && ! preg_match('/^(samawa|sakinah)/i', $b)) ? $b : 'shafwah.id',
>>>>>>> Stashed changes:config/shafwah.php

    // Nomor WhatsApp admin (format internasional tanpa +), dipakai untuk tombol konsultasi.
    'admin_wa' => $env('ADMIN_WA', '6285198215605'),

    // Akun Instagram shafwah (URL lengkap), tampil di footer situs. Kosongkan di .env untuk menyembunyikan.
    'instagram' => $env('INSTAGRAM', 'https://www.instagram.com/samawa_invitation/'),

    // Lagu contoh (YouTube) khusus demo/pratinjau katalog. Undangan klien hanya memakai lagu yang diisi klien.
    'default_music' => $env('DEFAULT_MUSIC', 'https://youtu.be/C_xWWQd2zbY'),

    // Rekening tujuan pembayaran DP & pelunasan.
    // Nilai placeholder lama di .env (0000000000 / "Nama Pemilik…") diabaikan agar rekening asli tetap tampil.
    // Nomor 7202954884 (sempat dipakai 22 Des 2026) juga diabaikan.
    'bank_accounts' => [
        [
            'bank' => $env('BANK_1') ?: 'BSI',
            'number' => (($n = (string) $env('BANK_1_NO', '')) !== '' && trim($n, '0') !== '' && trim($n) !== '7202954884') ? $n : '7254527372',
            'name' => (($nm = (string) $env('BANK_1_NAME', '')) !== '' && ! str_starts_with($nm, 'Nama Pemilik')) ? $nm : 'Deni Aditya Warman',
        ],
    ],

    // DP minimal dalam persen dari harga (klien boleh membayar lebih; admin mencatat nominal yang diterima saat verifikasi).
    'dp_percent' => (int) $env('DP_PERCENT', 25),

    // Potongan (persen) bila desain Full Custom boleh dijadikan aset katalog (ditawarkan saat pelunasan).
    'discount_asset' => 25,

    // Daftar section undangan. "required" = selalu tampil.
    'sections' => [
        'cover' => ['label' => 'Cover', 'required' => true],
        'ayat' => ['label' => 'Ayat', 'required' => false],
        'mempelai' => ['label' => 'Nama Mempelai', 'required' => false],
        'acara' => ['label' => 'Rangkaian Acara', 'required' => false],
        'lokasi' => ['label' => 'Lokasi & Maps', 'required' => false],
        'story' => ['label' => 'Story', 'required' => false],
        'galeri' => ['label' => 'Galeri', 'required' => false],
        'gift' => ['label' => 'Gift / Amplop Digital', 'required' => false],
        'ucapan' => ['label' => 'Ucapan & Doa', 'required' => false],
        'rsvp' => ['label' => 'RSVP', 'required' => false, 'feature' => 'rsvp'],
        'terimakasih' => ['label' => 'Terima Kasih', 'required' => true],
    ],

    'categories' => ['Floral', 'Elegan', 'Minimalis', 'Ceria'],

    // Status order dan labelnya.
    'statuses' => [
        'konsultasi' => 'Konsultasi (Full Custom)',
        'menunggu_dp' => 'Menunggu DP',
        'pengisian_data' => 'Pengisian Data',
        'pengerjaan' => 'Sedang Dikerjakan',
        'preview' => 'Preview',
        'revisi' => 'Revisi',
        'menunggu_pelunasan' => 'Menunggu Pelunasan',
        'aktif' => 'Tayang',
        'selesai' => 'Selesai',
        'batal' => 'Dibatalkan',
    ],

    // Font Google pengganti untuk font desain yang bukan Google Fonts.
    'font_substitutes' => [
        'Pagella' => 'Gelasio',
        'TeX Gyre Pagella' => 'Gelasio',
        'Chorus' => 'Sacramento',
    ],
];
