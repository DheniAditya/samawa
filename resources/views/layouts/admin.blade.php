@use('App\Models\Order')
@php
    $nav = [
        ['admin.dashboard', 'Dashboard', null],
        ['admin.templates.index', 'Template', null],
        ['admin.orders.custom', 'Full Custom', Order::where('type', 'custom')->where('status', 'konsultasi')->count()],
        ['admin.orders.index', 'Order berjalan', Order::whereNotIn('status', [...Order::ACTIVE, ...Order::HISTORY])->count()],
        ['admin.orders.active', 'Sedang tayang', Order::where('status', 'aktif')->count()],
        ['admin.orders.history', 'History', null],
        ['admin.packages.index', 'Paket', null],
        ['admin.settings.custom', 'Harga Full Custom', null],
        ['admin.reviews.index', 'Ulasan', null],
    ];
@endphp
<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<link rel="icon" href="{{ asset('favicon.svg') }}?v=5" type="image/svg+xml"><link rel="alternate icon" href="{{ asset('favicon.ico') }}?v=3"><link rel="apple-touch-icon" href="{{ asset('apple-touch-icon.png') }}?v=3"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex, nofollow">
<title>@yield('title', 'Admin') · {{ config('shafwah.brand') }}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap">
<<<<<<< Updated upstream
<link rel="stylesheet" href="{{ asset('css/app.css') }}?v=7">
=======
<link rel="stylesheet" href="{{ asset('css/app.css') }}?v=11">
>>>>>>> Stashed changes
</head>
<body>
<div class="admin">
    <aside class="side">
        @include('partials.brand')
        @foreach($nav as [$route, $label, $count])
            <a class="nav-item {{ request()->routeIs($route.'*') || (request()->routeIs('admin.orders.show', 'admin.orders.data') && $route === 'admin.orders.index') ? 'active' : '' }}" href="{{ route($route) }}">{{ $label }}@if($count)<span class="count">{{ $count }}</span>@endif</a>
        @endforeach
        <div class="side-foot">
            <a href="{{ url('/') }}" target="_blank" style="color:#94A3B8">Lihat situs</a><br>
            <form method="post" action="{{ route('admin.logout') }}">@csrf<button type="submit">Keluar ({{ auth()->user()->name }})</button></form>
        </div>
    </aside>
    <main class="main">
        @include('partials.flash')
        @yield('content')
    </main>
</div>
@stack('scripts')
</body>
</html>
