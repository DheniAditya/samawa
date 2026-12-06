@extends('layouts.site')
@section('title', 'Data undangan · '.$order->code)
@section('noindex', '1')
@section('content')
<div class="container page" style="max-width:900px">
    <p class="muted small" style="margin:0">Pesanan {{ $order->code }} · {{ $order->template?->name }} · paket {{ $order->package?->name }}</p>
    <h1 class="page-title">Data undangan</h1>
    <p class="muted">Yang tampil di sini hanya isian untuk section yang kamu pilih. Simpan kapan saja, lalu cek hasilnya di <a href="{{ $order->previewUrl() }}" target="_blank">preview</a>.</p>
    @include('partials.flash')
    @include('partials.data-form')
</div>
@endsection
