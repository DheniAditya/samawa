@extends('layouts.admin')
@section('title', 'Dashboard')
@section('content')
<div class="main-head"><h1>Dashboard</h1><a class="btn btn-primary" href="{{ route('admin.templates.create') }}">+ Tambah template</a></div>
<div class="stats">@foreach($stats as $label => $val)<div class="stat"><b>{{ $val }}</b><span>{{ $label }}</span></div>@endforeach</div>
<div class="layout-2">
    <div>
        <h3 style="margin-bottom:12px">Order terbaru yang berjalan</h3>
        @include('admin.orders._table', ['orders' => $todo])
    </div>
    <div class="card">
        <h3>Masa tayang hampir habis</h3>
        @forelse($ending as $o)
            <p class="small" style="margin:0 0 8px"><a href="{{ route('admin.orders.show', $o) }}">{{ $o->coupleTitle() }}</a><br><span class="muted">berakhir {{ $o->active_until->locale('id')->diffForHumans() }}</span></p>
        @empty
            <p class="muted small">Tidak ada dalam 7 hari ke depan.</p>
        @endforelse
    </div>
</div>
@endsection
