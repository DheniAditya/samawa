@extends('layouts.admin')
@section('title', 'Data '.$order->code)
@section('content')
<div class="main-head">
    <div><p class="muted small" style="margin:0"><a class="back-link" href="{{ route('admin.orders.show', $order) }}">@include('partials.icon-back') {{ $order->code }}</a> · {{ $order->template?->name ?? 'desain belum dipilih' }} · {{ $order->package?->name }}</p><h1>Data undangan</h1></div>
    @if($order->template)<a class="btn btn-ghost btn-sm" href="{{ $order->previewUrl() }}" target="_blank">Buka preview</a>@endif
</div>
<div style="max-width:900px">@include('partials.data-form')</div>
@endsection
