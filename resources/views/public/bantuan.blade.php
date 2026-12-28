@extends('layouts.site')
@use('App\Models\Package')

@section('title', 'Bantuan · '.config('shafwah.brand'))
@section('description', 'Tanya jawab seputar harga, pembayaran, revisi, dan masa tayang undangan digital dan website di shafwah.id.')
@section('merek', config('shafwah.brand'))
@section('gambar_bagikan', 'img/brand/og-portal.png')
@section('wa_teks', 'Halo admin Shafwah, saya butuh bantuan.')
@section('nav_kelas', 'nav-tetap')
@section('nav')
@include('partials.nav-portal')
@endsection

@push('head')
<link rel="stylesheet" href="{{ asset('css/portal.css') }}?v=3">
@endpush

@section('content')
<section class="kepala-info kepala-bantuan">
    <div class="container">
        <p class="kepala-label">Bantuan</p>
        <h1>Ada kendala?</h1>
        <p class="lead">Cek pertanyaan yang sering muncul, atau langsung hubungi admin.</p>
    </div>
</section>
<main class="container info info-lebar">
    <section class="info-tanya" aria-label="Pertanyaan yang sering muncul">
        <details open>
            <summary>Berapa harganya?</summary>
            <p>@if($paketUndangan->isNotEmpty())Undangan digital mulai {{ $paketUndangan->first()->priceLabel() }}. @endif Website sekolah mulai {{ $sekolah['paket']['Bronze']['harga'] }} dan website perusahaan mulai {{ $perusahaan['paket']['Bronze']['harga'] }}, ditambah biaya tahunan (website sekolah mulai tahun kedua, website perusahaan mulai tahun pertama). Rinciannya ada di <a href="{{ route('undangan') }}#paket">paket undangan</a>, <a href="{{ route('jasa.sekolah') }}#paket">paket website sekolah</a>, dan <a href="{{ route('jasa.perusahaan') }}#paket">paket website perusahaan</a>.</p>
        </details>
        <details>
            <summary>Apakah harus langsung lunas?</summary>
            <p>Tidak. Cukup DP minimal {{ $dp }}% untuk memulai. Sisanya dibayar setelah hasilnya disetujui, sebelum tayang.</p>
        </details>
        <details>
            <summary>Berapa kali bisa revisi?</summary>
            <p>Tergantung paket.@if($paketUndangan->isNotEmpty()) Undangan: {{ $paketUndangan->map(fn ($p) => $p->name.' '.$p->revision_quota.'x')->join(', ') }}.@endif Website: Bronze 3x, Gold 6x, Platinum 10x.</p>
        </details>
        <details>
            <summary>Bisa memakai desain sendiri?</summary>
            <p>Bisa, lewat Full Custom. Kirim contoh desain, sketsa, atau poster ke admin. Konsultasinya gratis, dan harga disepakati sebelum dikerjakan.</p>
        </details>
        <details>
            <summary>Berapa lama undangan dan website tayang?</summary>
            <p>@if($paketUndangan->isNotEmpty())Undangan: {{ $paketUndangan->map(fn ($p) => $p->name.' '.Package::durationLabel($p->active_days))->join(', ') }}. @endif Website tayang satu tahun dan bisa diperpanjang setiap tahun.</p>
        </details>
        <details>
            <summary>Apakah website sudah termasuk domain?</summary>
            <p>Website sekolah: ya, .sch.id gratis untuk tahun pertama. Website perusahaan: domain .com dan hosting dibayar terpisah per tahun, mulai {{ $perusahaan['paket']['Bronze']['tahunan'] }}.</p>
        </details>
        <details>
            <summary>Tautan halaman pesanan hilang?</summary>
            <p>Chat admin dan sebutkan nama serta nomor WhatsApp yang dipakai saat memesan. Admin akan mengirim ulang tautannya.</p>
        </details>
    </section>
    <aside class="info-samping">
        <div class="info-kartu">
            <h2>Hubungi admin</h2>
            <p>Bingung memilih paket, pesanan bermasalah, atau butuh bantuan lain? Chat admin Shafwah.</p>
            <a class="btn btn-block tombol-wa" href="{{ $wa }}" target="_blank" rel="noopener">Chat admin di WhatsApp</a>
            @if(config('shafwah.instagram'))
            <a class="btn btn-block btn-ghost" href="{{ config('shafwah.instagram') }}" target="_blank" rel="noopener">Instagram &#64;{{ basename(rtrim(config('shafwah.instagram'), '/')) }}</a>
            @endif
            <a class="btn btn-block btn-ghost" href="{{ route('cara-order') }}">Lihat cara order</a>
        </div>
    </aside>
</main>
@endsection
