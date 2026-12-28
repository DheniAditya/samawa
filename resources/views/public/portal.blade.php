@extends('layouts.site')
@use('App\Support\Fmt')

@section('title', config('shafwah.brand').' · Undangan Digital dan Jasa Website')
@section('description', 'Undangan pernikahan digital, website sekolah, dan website perusahaan. Pilih desain siap pakai atau pesan Full Custom, terima beres.')
@section('merek', config('shafwah.brand'))
@section('gambar_bagikan', 'img/brand/og-portal.png')
@section('wa_teks', 'Halo admin Shafwah, saya ingin konsultasi.')

@section('nav')
<a href="{{ route('undangan') }}">Invitation</a>
<a href="{{ route('jasa.sekolah') }}">Website Sekolah</a>
<a href="{{ route('jasa.perusahaan') }}">Website Perusahaan</a>
@endsection

@push('head')
@if($contoh)
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{{ collect($contoh->theme['fonts'] ?? [])->values()->unique()->map(fn ($f) => 'family='.str_replace(' ', '+', $f).':ital@0;1')->implode('&') }}&display=swap">
@endif
<link rel="stylesheet" href="{{ asset('css/portal.css') }}?v=1">
<script>
// Tautan lama shafwah.id/#katalog dan sejenisnya diteruskan ke halaman undangan.
if (/^#(katalog|cara-pesan|paket|full-custom)$/.test(location.hash)) location.replace('/invitation' + location.hash);
</script>
@endpush

@section('content')
<section class="portal">
    <div class="container">
        <h1>Undangan dan Website Terima Beres</h1>
        <p class="lead">Pilih layanan yang dibutuhkan. Semuanya punya desain siap pakai dan bisa Full Custom.</p>
        <div class="layanan">
            <a class="kartu-layanan" href="{{ route('undangan') }}">
                <span class="gambar g-undangan" aria-hidden="true">
                    @if($contoh)<span class="phone">@include('partials.tthumb', ['t' => $contoh, 'live' => true])</span>@endif
                </span>
                <span class="isi">
                    <span class="nama">{{ config('shafwah.invitation') }}</span>
                    <span class="ket">Undangan pernikahan online lengkap dengan RSVP, galeri, dan lokasi acara.</span>
                    @if($hargaUndangan)<span class="harga">Mulai {{ $hargaUndangan }}</span>@endif
                    <span class="lihat">Lihat undangan <i aria-hidden="true">→</i></span>
                </span>
            </a>
            <a class="kartu-layanan" href="{{ route('jasa.sekolah') }}">
                <span class="gambar g-sekolah" aria-hidden="true"><img src="{{ asset('jasa/sekolah/desain/casual-gold-and-teal-kecil.webp') }}" width="560" height="700" alt=""></span>
                <span class="isi">
                    <span class="nama">{{ $sekolah['nama'] }}</span>
                    <span class="ket">Profil, berita, galeri, dan penerimaan siswa baru dalam satu website.</span>
                    <span class="harga">Mulai {{ $sekolah['paket']['Bronze']['harga'] }}</span>
                    <span class="lihat">Lihat website sekolah <i aria-hidden="true">→</i></span>
                </span>
            </a>
            <a class="kartu-layanan" href="{{ route('jasa.perusahaan') }}">
                <span class="gambar g-perusahaan" aria-hidden="true"><img src="{{ asset('jasa/perusahaan/desain/formal-navy-and-silver-kecil.webp') }}" width="560" height="700" alt=""></span>
                <span class="isi">
                    <span class="nama">{{ $perusahaan['nama'] }}</span>
                    <span class="ket">Profil, layanan, portofolio, dan rekrutmen untuk meyakinkan calon klien.</span>
                    <span class="harga">Mulai {{ $perusahaan['paket']['Bronze']['harga'] }}</span>
                    <span class="lihat">Lihat website perusahaan <i aria-hidden="true">→</i></span>
                </span>
            </a>
        </div>
    </div>
</section>
@endsection
