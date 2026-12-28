@extends('layouts.admin')
@section('title', 'Data '.$order->code)
@section('content')
<div class="main-head"><div>
    <p class="muted small" style="margin:0"><a class="back-link" href="{{ route('admin.orders.show', $order) }}">@include('partials.icon-back') {{ $order->code }}</a> · {{ $order->serviceLabel() }}</p>
    <h1>Data {{ $order->title() }}</h1>
</div></div>
<div style="max-width:900px">@include('partials.web-materi', ['action' => route('admin.orders.data.update', $order), 'kirim' => false])</div>
@endsection
