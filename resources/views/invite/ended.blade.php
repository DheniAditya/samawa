<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8">
<link rel="icon" href="{{ asset('favicon.svg') }}?v=2" type="image/svg+xml"><link rel="alternate icon" href="{{ asset('favicon.ico') }}?v=2"><link rel="apple-touch-icon" href="{{ asset('apple-touch-icon.png') }}"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">
<title>Undangan telah berakhir</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700&display=swap">
<style>body{margin:0;min-height:100vh;display:grid;place-items:center;background:#F1F5F9;font-family:'Plus Jakarta Sans',sans-serif;color:#1E293B;text-align:center;padding:24px}
.box{background:#fff;border:1px solid #E2E8F0;border-radius:20px;padding:40px 28px;max-width:420px}h1{font-size:24px;margin:0 0 8px}p{color:#64748B;margin:0 0 6px}a{color:#0B6BD3}</style></head>
<body><div class="box">
<h1>{{ $ended ? 'Undangan telah berakhir' : 'Undangan belum tersedia' }}</h1>
<p>Terima kasih atas doa dan perhatian Anda untuk {{ $order->coupleTitle() }}.</p>
<p><a href="{{ route('undangan') }}">{{ config('shafwah.invitation') }}</a></p>
</div></body></html>
