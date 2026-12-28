@extends('layouts.site')

@section('title', 'Cara Order · '.config('shafwah.brand'))
@section('description', 'Cara order undangan digital, website sekolah, dan website perusahaan di shafwah.id dalam 5 langkah.')
@section('merek', config('shafwah.brand'))
@section('gambar_bagikan', 'img/brand/og-portal.png')
@section('wa_teks', 'Halo admin Shafwah, saya ingin konsultasi.')
@section('nav_kelas', 'nav-tetap')
@section('nav')
@include('partials.nav-portal')
@endsection

@push('head')
<link rel="stylesheet" href="{{ asset('css/portal.css') }}?v=3">
@endpush

@section('content')
<section class="kepala-info kepala-order">
    <div class="container">
        <p class="kepala-label">Cara Order</p>
        <h1>5 langkah dari pilih desain sampai tayang</h1>
        <p class="lead">Bisa dikerjakan dari HP atau laptop.</p>
    </div>
</section>
<main class="container info">
    <ol class="info-langkah">
        <li><span class="no" aria-hidden="true">1</span><div>
            <h2>Pilih layanan dan desain</h2>
            <p>Buka layanan yang dibutuhkan, pilih desain di katalog, lalu tentukan paketnya.</p>
            <p class="pintasan">
                <a href="{{ route('undangan') }}#katalog">Undangan digital</a>
                <a href="{{ route('jasa.sekolah') }}#katalog">Website sekolah</a>
                <a href="{{ route('jasa.perusahaan') }}#katalog">Website perusahaan</a>
            </p>
        </div></li>
        <li><span class="no" aria-hidden="true">2</span><div>
            <h2>Order</h2>
            <p>Undangan bisa dipesan via website atau WhatsApp. Website sekolah dan perusahaan dipesan via WhatsApp. Konsultasi gratis.</p>
            <p class="pintasan"><a href="{{ $wa }}" target="_blank" rel="noopener">Chat admin</a></p>
        </div></li>
        <li><span class="no" aria-hidden="true">3</span><div>
            <h2>Bayar DP minimal {{ $dp }}%</h2>
            <p>Kirim bukti pembayaran ke admin. Untuk undangan yang dipesan via website, unggah buktinya di halaman pesanan.</p>
        </div></li>
        <li><span class="no" aria-hidden="true">4</span><div>
            <h2>Kirim data lalu review</h2>
            <p>Undangan: nama mempelai, tanggal, lokasi, foto, dan lagu. Website: logo, profil, dan foto. Lihat hasilnya, revisi jika perlu.</p>
        </div></li>
        <li><span class="no" aria-hidden="true">5</span><div>
            <h2>Pelunasan dan tayang</h2>
            <p>Setelah lunas, undangan atau website online dan tautannya siap dibagikan.</p>
        </div></li>
    </ol>
    <aside class="info-samping">
        <div class="info-kartu">
            <h2>Punya konsep sendiri?</h2>
            <p>Pilih Full Custom. Kirim contoh desain, sketsa, atau poster yang disukai, lalu kami wujudkan.</p>
            <p>Full Custom untuk <a href="{{ route('undangan') }}#full-custom">undangan</a>, <a href="{{ route('jasa.sekolah') }}#full-custom">website sekolah</a>, atau <a href="{{ route('jasa.perusahaan') }}#full-custom">website perusahaan</a>.</p>
        </div>
        <div class="info-kartu gelap">
            <h2>Siap mulai?</h2>
            <p>Pilih layanan dan lihat semua desainnya.</p>
            <div class="info-tombol">
                <a class="btn btn-light" href="{{ route('home') }}#layanan">Pilih layanan</a>
                <a class="btn btn-primary" href="{{ route('bantuan') }}">Bantuan</a>
            </div>
        </div>
    </aside>
</main>
@endsection
