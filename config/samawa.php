<?php

return [

    'brand' => env('SAMAWA_BRAND', 'samawa.com'),

    // Nomor WhatsApp admin (format internasional tanpa +), dipakai untuk tombol konsultasi.
    'admin_wa' => env('SAMAWA_ADMIN_WA', '6285198215605'),

    // Lagu contoh (YouTube) khusus demo/pratinjau katalog. Undangan klien hanya memakai lagu yang diisi klien.
    'default_music' => env('SAMAWA_DEFAULT_MUSIC', 'https://youtu.be/C_xWWQd2zbY'),

    // Rekening tujuan pembayaran DP & pelunasan.
    'bank_accounts' => [
        ['bank' => env('SAMAWA_BANK_1', 'BSI'), 'number' => env('SAMAWA_BANK_1_NO', '0000000000'), 'name' => env('SAMAWA_BANK_1_NAME', 'Nama Pemilik')],
    ],

    // DP minimal dalam persen dari harga (klien boleh membayar lebih; admin mencatat nominal yang diterima saat verifikasi).
    'dp_percent' => (int) env('SAMAWA_DP_PERCENT', 25),

    // Diskon (persen).
    'discount_review' => 5,
    'discount_asset' => 25,

    // Ganti kalimat/copywriting/ayat tidak memotong kuota revisi, tapi dibatasi.
    'copywriting_limit' => 2,

    // Minimal kalimat untuk ulasan yang mendapat diskon.
    'review_min_sentences' => 4,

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
