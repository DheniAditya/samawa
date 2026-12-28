@extends('layouts.admin')
@section('title', $title)
@section('content')
<div class="main-head">
    <h1>{{ $title }}</h1>
    <form class="toolbar" method="get">
        @if($view !== 'custom')
        <select class="input" name="jasa" style="width:auto" aria-label="Jasa" onchange="this.form.submit()">
            <option value="">Semua jasa</option>
            @foreach(['undangan' => 'Undangan', 'sekolah' => 'Website sekolah', 'perusahaan' => 'Website perusahaan'] as $k => $l)<option value="{{ $k }}" @selected(request('jasa') === $k)>{{ $l }}</option>@endforeach
        </select>
        @endif
        @if(count($statuses) > 1)
            <select class="input" name="status" style="width:auto" onchange="this.form.submit()">
                <option value="">Semua status</option>
                @foreach($statuses as $s)<option value="{{ $s }}" @selected(request('status') === $s)>{{ config('shafwah.statuses.'.$s) }}</option>@endforeach
            </select>
        @endif
        <input class="input" name="q" value="{{ request('q') }}" placeholder="Cari kode, nama, link, WA" style="width:240px">
        <button class="btn btn-ghost">Cari</button>
    </form>
</div>
@if($view === 'custom')<p class="muted small">Permintaan Full Custom. Yang berstatus <b>Konsultasi</b> perlu dihubungi dan diberi penawaran harga. Atur harga kalkulator di <a href="{{ route('admin.settings.custom') }}">Harga Full Custom</a>.</p>@endif
@if($view === 'active')<p class="muted small">Undangan dan website yang sedang tayang. Buka detail untuk memproses revisi dari klien atau memperpanjang masa tayang.</p>@endif
@include('admin.orders._table')
<div style="margin-top:16px">{{ $orders->links('admin._pager') }}</div>
@endsection
