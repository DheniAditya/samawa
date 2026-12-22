<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<link rel="icon" href="{{ asset('favicon.svg') }}?v=5" type="image/svg+xml"><link rel="alternate icon" href="{{ asset('favicon.ico') }}?v=3"><link rel="apple-touch-icon" href="{{ asset('apple-touch-icon.png') }}?v=3">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>@yield('title', config('shafwah.brand').' · Jasa Undangan Digital')</title>
<meta name="description" content="@yield('description', 'Undangan pernikahan digital siap pakai mulai Rp100rb. Pilih desain, isi data, revisi gratis, langsung dibagikan.')">
@hasSection('noindex')<meta name="robots" content="noindex, nofollow">@endif
<meta name="theme-color" content="#0B2246">
<link rel="manifest" href="{{ asset('site.webmanifest') }}?v=3">
<<<<<<< Updated upstream
<meta property="og:site_name" content="{{ config('samawa.brand') }}">
<meta property="og:title" content="@yield('title', config('samawa.brand').' · Jasa Undangan Digital')">
=======
<meta property="og:site_name" content="shafwah.id">
<meta property="og:title" content="@yield('title', config('shafwah.brand').' · Jasa Undangan Digital')">
>>>>>>> Stashed changes
<meta property="og:description" content="@yield('description', 'Undangan pernikahan digital siap pakai mulai Rp100rb. Pilih desain, isi data, revisi gratis, langsung dibagikan.')">
<meta property="og:image" content="{{ asset('img/brand/og-image.png') }}?v=3">
<meta property="og:type" content="website">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap">
<link rel="stylesheet" href="{{ asset('css/app.css') }}?v=11">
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
            <a href="{{ url('/') }}#full-custom" >Full Custom</a>
        </nav>
    </div>
</header>
@yield('content')
<footer class="site-foot">
    <div class="container">
        <span>© {{ date('Y') }} {{ config('shafwah.brand') }} · Jasa undangan digital<br>All photos by <a href="https://www.pexels.com" target="_blank" rel="noopener">Pexels</a>
        @if(config('shafwah.instagram'))
        <br>Instagram: <a href="{{ config('shafwah.instagram') }}" target="_blank" rel="noopener">&#64;{{ basename(rtrim(config('shafwah.instagram'), '/')) }}</a>
        @endif
        </span>
    </div>
</footer>
@unless(View::hasSection('noindex'))
<<<<<<< Updated upstream
<a class="wa-float" href="{{ \App\Support\Fmt::waLink(config('samawa.admin_wa'), 'Halo admin shafwah, saya ingin konsultasi Full Custom.') }}" target="_blank" rel="noopener" aria-label="Konsultasi Full Custom via WhatsApp">
=======
<a class="wa-float" href="{{ \App\Support\Fmt::waLink(config('shafwah.admin_wa'), 'Halo admin shafwah, saya ingin konsultasi Full Custom.') }}" target="_blank" rel="noopener" aria-label="Konsultasi Full Custom via WhatsApp">
>>>>>>> Stashed changes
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
