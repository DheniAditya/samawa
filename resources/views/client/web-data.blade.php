@extends('layouts.site')
@section('title', 'Data website · '.$order->code)
@section('merek', $order->jasa()['nama'])
@section('noindex', '1')
@section('nav')
@include('partials.nav-jasa', ['kode' => $order->service])
@endsection
@section('content')
<div class="container page" style="max-width:900px">
    <a href="{{ route('client.show', $order->token) }}" class="small back-link">@include('partials.icon-back') Kembali ke pesanan {{ $order->code }}</a>
    <h1 class="page-title" style="margin-top:10px">Data {{ $order->title() }}</h1>
    <p class="muted">Simpan kapan saja dan lanjutkan nanti.@if($order->status === 'pengisian_data') Tekan <b>Kirim data</b> jika sudah lengkap.@endif</p>
    @include('partials.flash')
    @include('partials.web-materi', ['action' => route('client.data.update', $order->token), 'kirim' => $order->status === 'pengisian_data'])
</div>
@endsection
