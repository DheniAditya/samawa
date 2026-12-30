<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{ $info['halaman'][$halaman] }}: contoh desain {{ $info['nama'] }}</title>
<meta name="robots" content="noindex">
<link rel="icon" href="{{ asset('jasa/'.$jasa.'/ikon.svg') }}?v=2" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
@foreach($info['font'] as $f)
<link rel="stylesheet" href="{{ $f }}">
@endforeach
<link rel="stylesheet" href="{{ asset('jasa/demo.css') }}?v=1">
<style>:root{--huruf:{!! $info['huruf'] !!};--latar:{{ $info['latar'] }};--tinta:{{ $info['tinta'] }}}</style>
<script src="{{ asset('jasa/demo.js') }}?v=1"></script>
</head>
<body>
<main>
{!! $isi !!}
</main>

<dialog id="menu" aria-label="Menu">
<button type="button" class="tutup" aria-label="Tutup menu">&times;</button>
<nav aria-label="Menu HP">
@foreach($info['halaman'] as $kode => $nama)
<a href="{{ $alamat.($kode === 'beranda' ? '' : '/'.$kode) }}" @if($kode === $halaman) aria-current="page" @endif>{{ $nama }}</a>
@endforeach
</nav>
</dialog>

<div id="kabar" role="status" hidden>Ini contoh desain, jadi pesan tidak dikirim.</div>

<aside class="pita" aria-label="Contoh desain">
<a href="{{ route('jasa.'.$jasa) }}#katalog">&larr; Katalog</a>
<span>{{ $info['nama'] }}</span>
<a class="pesan" href="{{ route('web.order', ['jasa' => $jasa, 'desain' => $info['nama']]) }}">Pesan desain ini</a>
</aside>
</body>
</html>
