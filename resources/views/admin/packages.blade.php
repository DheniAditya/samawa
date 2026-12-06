@extends('layouts.admin')
@use('App\Http\Controllers\Admin\PackageController as PC')
@section('title', 'Paket')
@section('content')
<div class="main-head"><h1>Paket</h1></div>
<p class="muted small">Perubahan harga berlaku untuk pesanan baru. Kuota section kosong = semua section. Fitur berlaku langsung untuk undangan yang memakai paket ini.</p>
<div class="form-grid" style="max-width:900px">
@foreach($packages as $p)
    <form method="post" action="{{ route('admin.packages.update', $p) }}" class="card form-grid">
        @csrf
        <div class="toolbar" style="justify-content:space-between"><h3 style="margin:0">{{ $p->name }}</h3><label class="check" style="padding:6px 10px"><input type="checkbox" name="is_active" value="1" @checked($p->is_active)> Aktif</label></div>
        <div class="form-grid two">
            <div class="field"><label>Nama</label><input class="input" name="name" value="{{ $p->name }}" required></div>
            <div class="field"><label>Harga (Rp)</label><input class="input" type="number" name="price" value="{{ $p->price }}" step="1000" min="0" required></div>
            <div class="field"><label>Kuota section</label><input class="input" type="number" name="section_quota" value="{{ $p->section_quota }}" min="2" max="11" placeholder="semua"></div>
            <div class="field"><label>Kuota revisi gratis</label><input class="input" type="number" name="revision_quota" value="{{ $p->revision_quota }}" min="0" required></div>
            <div class="field"><label>Masa tayang (hari)</label><input class="input" type="number" name="active_days" value="{{ $p->active_days }}" min="1" required></div>
        </div>
        <div class="checks">@foreach(PC::FEATURES as $k => $l)<label class="check"><input type="checkbox" name="features[]" value="{{ $k }}" @checked($p->has($k))> {{ $l }}</label>@endforeach</div>
        <div><button class="btn btn-primary btn-sm">Simpan {{ $p->name }}</button></div>
    </form>
@endforeach
</div>
@endsection
