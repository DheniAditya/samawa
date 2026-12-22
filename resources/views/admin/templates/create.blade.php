@extends('layouts.admin')
@section('title', 'Add template')
@section('content')
<div class="main-head"><div><p class="small muted" style="margin:0"><a class="back-link" href="{{ route('admin.templates.index') }}">@include('partials.icon-back') Template</a></p><h1>Add template</h1></div></div>
<div class="layout-2">
<form method="post" action="{{ route('admin.templates.store') }}" enctype="multipart/form-data" class="card form-grid">
    @csrf
    <div class="field"><label>Nama desain</label><input class="input" name="name" value="{{ old('name') }}" required maxlength="80"></div>
    <div class="field"><label>Kategori</label><select class="input" name="category">@foreach(config('shafwah.categories') as $c)<option @selected(old('category') === $c)>{{ $c }}</option>@endforeach</select></div>
    <div class="field"><label>Hashtag</label><input class="input" name="tags" value="{{ old('tags') }}" placeholder="#floral #islami #pastel"><span class="hint">Dipakai untuk pencarian dan filter di katalog.</span></div>
    <div class="field"><label>Deskripsi singkat</label><textarea class="input" name="description" rows="2" maxlength="300">{{ old('description') }}</textarea></div>
    <div class="field">
        <label>File desain</label>
        <div class="dropzone"><input type="file" name="file" accept=".svg,.jpg,.jpeg,.png,.webp" required></div>
        <span class="hint">SVG disarankan. Teks contoh di dalam file dibuang otomatis dan diganti data klien.</span>
    </div>
    <div class="field">
        <label>File versi HP (opsional, disarankan)</label>
        <div class="dropzone"><input type="file" name="file_m" accept=".svg,.jpg,.jpeg,.png,.webp"></div>
        <span class="hint">Desain mobile (lebar 390). Jika ada, cover di HP memakai artwork ini, bukan potongan versi desktop.</span>
    </div>
    <div class="field"><label>Tinggi cover versi HP (px)</label><input class="input" type="number" name="cover_height_m" value="{{ old('cover_height_m', 900) }}" min="300" max="3000"></div>
    <div class="form-grid two">
        <div class="field"><label>Tinggi area cover (px pada desain)</label><input class="input" type="number" name="cover_height" value="{{ old('cover_height', 900) }}" min="300" max="3000"><span class="hint">Bagian atas desain yang dipakai sebagai cover.</span></div>
        <div class="field"><label>Titik fokus horizontal (%)</label><input class="input" type="number" name="focus_x" value="{{ old('focus_x', 50) }}" min="0" max="100"><span class="hint">Bagian art yang tetap terlihat di layar HP. 50 = tengah.</span></div>
    </div>
    <button class="btn btn-primary">Unggah & buat template</button>
</form>
<div class="card">
    <h3>Kenapa SVG?</h3>
    <p class="small">SVG tetap tajam di semua layar, ukurannya kecil, dan teks contohnya bisa dibuang otomatis. JPG/PNG dipakai apa adanya sebagai gambar cover, jadi pastikan tidak ada tulisan nama di dalamnya. PDF belum didukung.</p>
    <h3 style="margin-top:18px">Konvensi layer (Figma)</h3>
    <ul class="small" style="padding-left:18px;margin:0">
        <li><code>txt_…</code> teks contoh, selalu dibuang</li>
        <li><code>orn_…</code> ornamen hidup (paket Gold ke atas). Jenis gerak bisa ditulis di nama: <code>orn_swing_…</code> (berayun dari atas), <code>orn_sway-l_…</code>/<code>orn_sway-r_…</code> (bergoyang dari sisi), <code>orn_grow_…</code> (tumbuh dari bawah), <code>orn_float_…</code> (melayang), <code>orn_draw_…</code> (garis tergambar)</li>
        <li><code>sec_cover</code> persegi panjang penanda tinggi cover</li>
    </ul>
    <p class="small muted" style="margin-top:12px">Dari file yang diunggah, sistem menebak palet warna dan font. Setelah itu kamu bisa merapikan tema di halaman edit.</p>
</div>
</div>
@endsection
