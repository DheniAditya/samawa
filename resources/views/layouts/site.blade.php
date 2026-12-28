<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<link rel="icon" href="{{ asset('favicon.svg') }}?v=5" type="image/svg+xml"><link rel="alternate icon" href="{{ asset('favicon.ico') }}?v=3"><link rel="apple-touch-icon" href="{{ asset('apple-touch-icon.png') }}?v=3">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>@yield('title', config('shafwah.invitation').' · Jasa Undangan Digital')</title>
<meta name="description" content="@yield('description', 'Undangan pernikahan digital siap pakai mulai Rp50rb. Pilih desain, isi data, revisi gratis, langsung dibagikan.')">
@hasSection('noindex')<meta name="robots" content="noindex, nofollow">@endif
<meta name="theme-color" content="#0B2246">
<link rel="manifest" href="{{ asset('site.webmanifest') }}?v=3">
<meta property="og:site_name" content="@yield('merek', config('shafwah.invitation'))">
<meta property="og:title" content="@yield('title', config('shafwah.invitation').' · Jasa Undangan Digital')">
<meta property="og:description" content="@yield('description', 'Undangan pernikahan digital siap pakai mulai Rp50rb. Pilih desain, isi data, revisi gratis, langsung dibagikan.')">
<meta property="og:image" content="{{ asset(trim(View::yieldContent('gambar_bagikan', 'img/brand/og-invitation.png'))) }}?v=1">
<meta property="og:type" content="website">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap">
<link rel="stylesheet" href="{{ asset('css/app.css') }}?v=15">
<link rel="stylesheet" href="{{ asset('css/couple.css') }}?v=1">
@stack('head')
</head>
<body>
<header class="site-head">
    <div class="container">
        @include('partials.brand', ['merek' => trim(View::yieldContent('merek', config('shafwah.invitation')))])
        <nav class="nav">
            @section('nav')
            <a href="{{ route('undangan') }}#katalog">Katalog</a>
            <a href="{{ route('undangan') }}#cara-pesan">Cara Pesan</a>
            <a href="{{ route('undangan') }}#paket">Paket</a>
            <a href="{{ route('undangan') }}#full-custom">Full Custom</a>
            @show
        </nav>
    </div>
</header>
@yield('content')
<footer class="site-foot">
    <div class="container">
        <span>© {{ date('Y') }} shafwah.id<br><a href="{{ route('undangan') }}">{{ config('shafwah.invitation') }}</a> · <a href="{{ route('jasa.sekolah') }}">{{ config('jasa.sekolah.nama') }}</a> · <a href="{{ route('jasa.perusahaan') }}">{{ config('jasa.perusahaan.nama') }}</a><br>All photos by <a href="https://www.pexels.com" target="_blank" rel="noopener">Pexels</a>
        @if(config('shafwah.instagram'))
        <br>Instagram: <a href="{{ config('shafwah.instagram') }}" target="_blank" rel="noopener">&#64;{{ basename(rtrim(config('shafwah.instagram'), '/')) }}</a>
        @endif
        </span>
    </div>
</footer>
@unless(View::hasSection('noindex'))
<a class="wa-float" href="{{ \App\Support\Fmt::waLink(config('shafwah.admin_wa'), trim(View::yieldContent('wa_teks', 'Halo admin Shafwah, saya ingin konsultasi Full Custom.'))) }}" target="_blank" rel="noopener" aria-label="Chat admin via WhatsApp">
    <svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.4.1-.6.3-.2.2-.8.8-.8 2s.8 2.3.9 2.5c.1.2 1.6 2.5 4 3.5 1.5.6 2.1.7 2.8.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/></svg>
    <span>Chat Admin</span>
</a>
@endunless
<script>
(function () {
  var links = [].slice.call(document.querySelectorAll('.nav a[href*="#"]'));
  var items = links.map(function (a) { return { a: a, el: document.getElementById(a.hash.slice(1)) }; }).filter(function (x) { return x.el; });
  if (!items.length) return;
  var lock = 0;
  function set(a) { links.forEach(function (x) { x.classList.toggle('active', x === a); }); }
  function spy() {
    if (Date.now() < lock) return;
    var y = window.scrollY + 120, cur = null;
    items.forEach(function (x) { if (x.el.getBoundingClientRect().top + window.scrollY <= y) cur = x.a; });
    if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 4) cur = items[items.length - 1].a;
    set(cur);
  }
  links.forEach(function (a) { a.addEventListener('click', function () { set(a); lock = Date.now() + 900; }); });
  window.addEventListener('scroll', spy, { passive: true });
  window.addEventListener('load', spy); spy();
})();
</script>
@stack('scripts')
</body>
</html>
