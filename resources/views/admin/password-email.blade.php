<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8">
<link rel="icon" href="{{ asset('favicon.svg') }}?v=5" type="image/svg+xml"><link rel="alternate icon" href="{{ asset('favicon.ico') }}?v=3"><link rel="apple-touch-icon" href="{{ asset('apple-touch-icon.png') }}?v=3"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">
<title>Lupa kata sandi · {{ config('shafwah.brand') }}</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700&display=swap">
<link rel="stylesheet" href="{{ asset('css/app.css') }}?v=14"></head>
<body><div class="auth">
<form method="post" action="{{ route('admin.password.email') }}" class="card form-grid">
    @csrf
    <div style="background:var(--navy);border-radius:12px;padding:12px 14px">@include('partials.brand')</div>
    <h2 style="margin:6px 0 0">Lupa kata sandi</h2>
    <p style="margin:0;font-size:14px;color:#475569">Tulis email admin. Kami kirim tautan untuk membuat kata sandi baru.</p>
    @include('partials.flash')
    <div class="field"><label for="email">Email</label><input class="input" id="email" type="email" name="email" value="{{ old('email') }}" autocomplete="username" required autofocus></div>
    <button class="btn btn-primary btn-block" type="submit">Kirim tautan ke email</button>
    <a href="{{ route('admin.login') }}" style="text-align:center;font-size:14px">Kembali ke halaman masuk</a>
</form>
</div></body></html>
