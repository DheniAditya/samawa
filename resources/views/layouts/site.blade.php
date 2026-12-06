<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<link rel="icon" href="{{ asset('favicon.svg') }}?v=2" type="image/svg+xml"><link rel="alternate icon" href="{{ asset('favicon.ico') }}?v=2"><link rel="apple-touch-icon" href="{{ asset('apple-touch-icon.png') }}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>@yield('title', config('samawa.brand').' · Jasa Undangan Digital')</title>
<meta name="description" content="@yield('description', 'Undangan pernikahan digital siap pakai mulai Rp100rb. Pilih desain, isi data, revisi gratis, langsung dibagikan.')">
@hasSection('noindex')<meta name="robots" content="noindex, nofollow">@endif
<meta name="theme-color" content="#0B2246">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap">
<link rel="stylesheet" href="{{ asset('css/app.css') }}?v=1">
@stack('head')
</head>
<body>
<header class="site-head">
    <div class="container">
        @include('partials.brand')
        <nav class="nav">
            <a href="{{ url('/') }}#katalog">Katalog</a>
            <a href="{{ url('/') }}#cara-pesan">Cara Pesan</a>
            <a href="{{ url('/') }}#paket">Paket</a>
            <a href="{{ route('custom.create') }}">Full Custom</a>
        </nav>
        <a class="btn btn-primary btn-sm" href="{{ url('/') }}#katalog">Mulai Rp100rb</a>
    </div>
</header>
@yield('content')
<footer class="site-foot">
    <div class="container">
        <span>© {{ date('Y') }} {{ config('samawa.brand') }} · Jasa undangan digital</span>
        <a href="https://wa.me/{{ config('samawa.admin_wa') }}" target="_blank" rel="noopener">Hubungi kami via WhatsApp</a>
    </div>
</footer>
@stack('scripts')
</body>
</html>
