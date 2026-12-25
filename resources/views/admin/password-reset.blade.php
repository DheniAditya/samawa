<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8">
<link rel="icon" href="{{ asset('favicon.svg') }}?v=5" type="image/svg+xml"><link rel="alternate icon" href="{{ asset('favicon.ico') }}?v=3"><link rel="apple-touch-icon" href="{{ asset('apple-touch-icon.png') }}?v=3"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">
<title>Kata sandi baru · {{ config('shafwah.brand') }}</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700&display=swap">
<link rel="stylesheet" href="{{ asset('css/app.css') }}?v=14"></head>
<body><div class="auth">
<form method="post" action="{{ route('admin.password.update') }}" class="card form-grid">
    @csrf
    <input type="hidden" name="token" value="{{ $token }}">
    <div style="background:var(--navy);border-radius:12px;padding:12px 14px">@include('partials.brand')</div>
    <h2 style="margin:6px 0 0">Buat kata sandi baru</h2>
    @include('partials.flash')
    <div class="field"><label for="email">Email</label><input class="input" id="email" type="email" name="email" value="{{ old('email', $email) }}" autocomplete="username" required readonly></div>
    <div class="field"><label for="pw">Kata sandi baru</label><input class="input" id="pw" type="password" name="password" autocomplete="new-password" minlength="10" required autofocus><small style="color:#64748B">Minimal 10 karakter, ada huruf dan angka.</small></div>
    <div class="field"><label for="pw2">Ulangi kata sandi baru</label><input class="input" id="pw2" type="password" name="password_confirmation" autocomplete="new-password" minlength="10" required></div>
    <button class="btn btn-primary btn-block" type="submit">Simpan kata sandi</button>
</form>
</div></body></html>
