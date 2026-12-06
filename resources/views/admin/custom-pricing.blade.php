@extends('layouts.admin')
@use('App\Models\Order')
@section('title', 'Harga Full Custom')
@section('content')
<div class="main-head"><h1>Harga Full Custom</h1></div>
<p class="muted small" style="max-width:720px">Harga ini dipakai kalkulator estimasi di halaman depan dan halaman Full Custom. Selama <b>harga dasar = 0</b>, kalkulator disembunyikan dan diganti ajakan konsultasi. Harga akhir tetap kamu tentukan per pesanan.</p>
<form method="post" action="{{ route('admin.settings.custom.update') }}" class="card form-grid" style="max-width:760px">
    @csrf
    <div class="form-grid two">
        <div class="field"><label>Harga dasar (mulai dari)</label><input class="input" type="number" name="base" value="{{ $p['base'] }}" min="0" step="1000"><span class="hint">Desain custom + semua section.</span></div>
        <div class="field"><label>Revisi gratis</label><input class="input" type="number" name="free_revisions" value="{{ $p['free_revisions'] }}" min="0"></div>
        <div class="field"><label>Harga per revisi tambahan</label><input class="input" type="number" name="per_revision" value="{{ $p['per_revision'] }}" min="0" step="1000"></div>
    </div>
    <div class="field">
        <label>Fitur tambahan (opsional, bisa dicentang klien)</label>
        <div class="rows" id="feat">
            @foreach(array_merge($p['features'], [['name' => '', 'price' => '']]) as $i => $f)
                <div class="form-grid two row-item" style="grid-template-columns:2fr 1fr">
                    <input class="input" name="features[{{ $i }}][name]" value="{{ $f['name'] }}" placeholder="Contoh: Ornamen animasi hidup">
                    <input class="input" type="number" name="features[{{ $i }}][price]" value="{{ $f['price'] }}" placeholder="Harga" min="0" step="1000">
                </div>
            @endforeach
        </div>
        <button type="button" class="btn btn-secondary btn-sm" style="margin-top:8px" onclick="var b=document.getElementById('feat'),n=b.children.length;b.insertAdjacentHTML('beforeend','<div class=&quot;form-grid two row-item&quot; style=&quot;grid-template-columns:2fr 1fr&quot;><input class=&quot;input&quot; name=&quot;features['+n+'][name]&quot; placeholder=&quot;Nama fitur&quot;><input class=&quot;input&quot; type=&quot;number&quot; name=&quot;features['+n+'][price]&quot; placeholder=&quot;Harga&quot; min=&quot;0&quot; step=&quot;1000&quot;></div>')">+ Tambah fitur</button>
        <span class="hint">Kosongkan nama untuk menghapus fitur.</span>
    </div>
    <div><button class="btn btn-primary">Simpan</button></div>
</form>
@endsection
