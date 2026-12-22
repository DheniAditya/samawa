@extends('layouts.admin')
@use('App\Http\Controllers\Admin\TemplateController as TC')
@section('title', 'Edit '.$t->name)
@php
    $th = $t->theme;
    $colorLabels = ['bg' => 'Latar', 'alt' => 'Latar selang-seling', 'surface' => 'Kartu', 'text' => 'Teks', 'muted' => 'Teks redup', 'primary' => 'Utama (tombol)', 'on_primary' => 'Teks di tombol', 'accent' => 'Aksen', 'line' => 'Garis'];
@endphp
@section('content')
<div class="main-head">
    <div><p class="small muted" style="margin:0"><a class="back-link" href="{{ route('admin.templates.index') }}">@include('partials.icon-back') Template</a></p><h1>{{ $t->name }}</h1></div>
    <div class="toolbar">
        <a class="btn btn-ghost btn-sm" href="{{ route('template.demo', $t) }}?paket=bronze" target="_blank">Demo Bronze</a>
        <a class="btn btn-ghost btn-sm" href="{{ route('template.demo', $t) }}?paket=gold" target="_blank">Demo Gold (animasi)</a>
        <form method="post" action="{{ route('admin.templates.destroy', $t) }}" class="inline-form" onsubmit="return confirm('Hapus template {{ $t->name }}?')">@csrf<button class="btn btn-danger btn-sm">Hapus</button></form>
    </div>
</div>

<div class="layout-2">
<form method="post" action="{{ route('admin.templates.update', $t) }}" enctype="multipart/form-data">
    @csrf
    <div class="card form-grid">
        <h3 style="margin:0">Informasi</h3>
        <div class="form-grid two">
            <div class="field"><label>Nama</label><input class="input" name="name" value="{{ old('name', $t->name) }}" required></div>
            <div class="field"><label>Kategori</label><select class="input" name="category">@foreach(config('shafwah.categories') as $c)<option @selected($t->category === $c)>{{ $c }}</option>@endforeach</select></div>
        </div>
        <div class="field"><label>Deskripsi</label><textarea class="input" name="description" rows="2">{{ old('description', $t->description) }}</textarea></div>
        <div class="field"><label>Hashtag</label><input class="input" name="tags" value="{{ old('tags', collect($t->tagList())->map(fn ($x) => '#'.$x)->implode(' ')) }}" placeholder="#floral #islami #pastel"><span class="hint">Pisahkan dengan spasi. Dipakai untuk pencarian dan filter di katalog.</span></div>
        <div class="form-grid two">
            <div class="field"><label>Urutan di katalog</label><input class="input" type="number" min="1" name="sort" value="{{ $t->sort }}"><span class="hint">Desain yang nomornya tertimpa otomatis bergeser, jadi tidak ada nomor ganda.</span></div>
            <label class="check" style="align-self:end"><input type="checkbox" name="is_active" value="1" @checked($t->is_active)> Tampil di katalog</label>
        </div>
    </div>

    <div class="card form-grid">
        <h3 style="margin:0">Warna</h3>
        @if($pal = data_get($t->detected, 'palette'))
            <div><span class="small muted">Palet dari file desain (klik untuk menyalin):</span>
                <div class="swatches" style="margin-top:6px">@foreach($pal as $hex)<button type="button" class="swatch" style="background:{{ $hex }}" title="{{ $hex }}" data-hex="{{ $hex }}"></button>@endforeach</div>
            </div>
        @endif
        <div class="form-grid two">
            @foreach($colorLabels as $k => $label)
                <div class="field"><label>{{ $label }}</label>
                    <div class="color-field"><input type="color" value="{{ $th['colors'][$k] ?? '#ffffff' }}" data-sync="c-{{ $k }}"><input class="input" id="c-{{ $k }}" name="theme[colors][{{ $k }}]" value="{{ $th['colors'][$k] ?? '#FFFFFF' }}" pattern="#[0-9A-Fa-f]{6}" maxlength="7"></div>
                </div>
            @endforeach
        </div>
        <label class="check"><input type="checkbox" name="theme[dark]" value="1" @checked($th['dark'] ?? false)> Tema gelap</label>
    </div>

    <div class="card form-grid">
        <h3 style="margin:0">Font & gaya</h3>
        @if($fonts = data_get($t->detected, 'fonts'))<p class="small muted" style="margin:0">Font di file desain: {{ implode(', ', $fonts) }}</p>@endif
        <datalist id="fonts">@foreach(TC::FONTS as $f)<option value="{{ $f }}">@endforeach</datalist>
        <div class="form-grid two">
            <div class="field"><label>Judul</label><input class="input" list="fonts" name="theme[fonts][heading]" value="{{ $th['fonts']['heading'] ?? '' }}"></div>
            <div class="field"><label>Script / tulisan tangan</label><input class="input" list="fonts" name="theme[fonts][script]" value="{{ $th['fonts']['script'] ?? '' }}"></div>
            <div class="field"><label>Isi</label><input class="input" list="fonts" name="theme[fonts][body]" value="{{ $th['fonts']['body'] ?? '' }}"></div>
            <div class="field"><label>Font nama mempelai</label><select class="input" name="theme[title]"><option value="heading" @selected(($th['title'] ?? '') === 'heading')>Font judul</option><option value="script" @selected(($th['title'] ?? '') === 'script')>Font script</option></select></div>
            <div class="field"><label>Gaya kartu</label><select class="input" name="theme[card]">@foreach(TC::CARDS as $k => $l)<option value="{{ $k }}" @selected(($th['card'] ?? '') === $k)>{{ $l }}</option>@endforeach</select></div>
            <div class="field"><label>Bentuk foto</label><select class="input" name="theme[photo]">@foreach(TC::PHOTOS as $k => $l)<option value="{{ $k }}" @selected(($th['photo'] ?? '') === $k)>{{ $l }}</option>@endforeach</select></div>
            <div class="field"><label>Foto contoh (demo)</label><select class="input" name="theme[photo_set]"><option value="">Otomatis dari warna utama</option>@foreach(['blue' => 'Biru', 'green' => 'Hijau', 'sage' => 'Sage / teal', 'warm' => 'Hangat (krem, emas, cokelat)', 'pink' => 'Pink / ungu / merah', 'neutral' => 'Netral'] as $k => $l)<option value="{{ $k }}" @selected(($th['photo_set'] ?? '') === $k)>{{ $l }}</option>@endforeach</select></div>
        </div>
        <label class="check"><input type="checkbox" name="theme[title_italic]" value="1" @checked($th['title_italic'] ?? false)> Judul miring (italic)</label>
        <p class="small muted" style="margin:0">Nama font mengikuti Google Fonts. Font yang tidak ada di Google Fonts ganti dengan yang mirip.</p>
    </div>

    @php $sx = $t->sec(); $SO = \App\Models\Template::SEC_OPTIONS; $secLabels = ['ayat' => 'Ayat', 'mempelai' => 'Mempelai', 'acara' => 'Acara', 'lokasi' => 'Lokasi', 'story' => 'Kisah', 'galeri' => 'Galeri', 'gift' => 'Gift', 'ucapan' => 'Ucapan', 'rsvp' => 'RSVP', 'terimakasih' => 'Terima kasih']; @endphp
    <div class="card form-grid">
        <h3 style="margin:0">Gaya isi section</h3>
        <p class="small muted" style="margin:0">Supaya isi undangan senada dengan cover: section pilihan memakai artwork/pola cover, sisanya memakai latar, tepi, judul, dan motif pembatas di bawah.</p>
        <div class="form-grid two">
            <div class="field"><label>Latar section pilihan</label><select class="input" name="theme[sec][band]">@foreach($SO['band'] as $k => $l)@if(($k !== 'pattern' || !empty($th['sec']['img'])) && ($k !== 'duo' || $t->couple()))<option value="{{ $k }}" @selected($sx['band'] === $k)>{{ $l }}</option>@endif @endforeach</select></div>
            <div class="field"><label>Latar section lain</label><select class="input" name="theme[sec][bg]">@foreach($SO['bg'] as $k => $l)<option value="{{ $k }}" @selected($sx['bg'] === $k)>{{ $l }}</option>@endforeach</select></div>
            <div class="field"><label>Gaya judul</label><select class="input" name="theme[sec][head]">@foreach($SO['head'] as $k => $l)<option value="{{ $k }}" @selected($sx['head'] === $k)>{{ $l }}</option>@endforeach</select></div>
            <div class="field"><label>Motif pembatas</label><select class="input" name="theme[sec][divider]">@foreach($SO['divider'] as $k => $l)<option value="{{ $k }}" @selected($sx['divider'] === $k)>{{ $l }}</option>@endforeach</select></div>
            <div class="field"><label>Tepi atas section</label><select class="input" name="theme[sec][edge]">@foreach($SO['edge'] as $k => $l)<option value="{{ $k }}" @selected($sx['edge'] === $k)>{{ $l }}</option>@endforeach</select></div>
            <div class="field"><label>Warna aksen di section gelap</label><input class="input" type="color" name="theme[sec][accent_dark]" value="{{ $th['sec']['accent_dark'] ?? ($th['colors']['on_primary'] ?? '#FFFFFF') }}"></div>
        </div>
        <div class="field"><label>Section yang memakai artwork/pola cover</label>
            <div style="display:flex;flex-wrap:wrap;gap:6px 16px">@foreach($secLabels as $k => $l)<label class="check"><input type="checkbox" name="theme[sec][bands][]" value="{{ $k }}" @checked(in_array($k, $sx['bands'], true))> {{ $l }}</label>@endforeach</div>
        </div>
        <label class="check"><input type="checkbox" name="theme[sec][alt_dark]" value="1" @checked($sx['alt_dark'])> Section selang-seling berwarna gelap (warna utama)</label>
        <label class="check"><input type="checkbox" name="theme[sec][photo_all]" value="1" @checked($sx['photo_all'])> Foto cover jadi latar semua section (untuk desain berfoto asli; latar section pilihan harus "Foto cover + panel kaca")</label>
    </div>

    <div class="card form-grid">
        <h3 style="margin:0">Cover</h3>
        @if($cp = $t->couple())
            <p class="small muted" style="margin:0">Cover desain ini memakai foto mempelai yang diunggah klien ({{ \App\Support\CoupleCover::KINDS[$cp['kind']] ?? $cp['kind'] }}). Yang berlaku di bawah: warna teks cover dan tiga warna ini. Gambar di bawah hanya contoh.</p>
            <div class="form-grid two">
                @foreach(['bg' => 'Warna gelap cover', 'btn' => 'Tombol cover', 'btn_fg' => 'Teks tombol cover'] as $k => $l)
                    <div class="field"><label>{{ $l }}</label><div class="color-field"><input type="color" value="{{ $cp[$k] }}" data-sync="c-cc-{{ $k }}"><input class="input" id="c-cc-{{ $k }}" name="theme[cover][couple][{{ $k }}]" value="{{ $cp[$k] }}" pattern="#[0-9A-Fa-f]{6}" maxlength="7"></div></div>
                @endforeach
            </div>
        @endif
        <div class="tcard-img" style="aspect-ratio:16/9"><img src="{{ asset($t->cover_path) }}" alt="" style="object-position:{{ $th['cover']['focus_x'] ?? 50 }}% center"></div>
        <div class="form-grid two">
            <div class="field"><label>Tata letak</label><select class="input" name="theme[cover][layout]"><option value="center" @selected(($th['cover']['layout'] ?? '') === 'center')>Teks di tengah</option><option value="left" @selected(($th['cover']['layout'] ?? '') === 'left')>Teks kiri, art kanan</option></select></div>
            <div class="field"><label>Lapisan</label><select class="input" name="theme[cover][overlay]">@foreach(['none' => 'Tanpa', 'light' => 'Terang', 'dark' => 'Gelap'] as $k => $l)<option value="{{ $k }}" @selected(($th['cover']['overlay'] ?? '') === $k)>{{ $l }}</option>@endforeach</select></div>
            <div class="field"><label>Fokus horizontal di HP (%)</label><input class="input" type="number" name="theme[cover][focus_x]" value="{{ $th['cover']['focus_x'] ?? 50 }}" min="0" max="100"></div>
            <div class="field"><label>Posisi vertikal teks (%)</label><input class="input" type="number" name="theme[cover][text_y]" value="{{ $th['cover']['text_y'] ?? 50 }}" min="20" max="85"></div>
            <div class="field"><label>Warna teks cover</label><div class="color-field"><input type="color" value="{{ $th['cover']['text_color'] ?? '#222222' }}" data-sync="c-cover"><input class="input" id="c-cover" name="theme[cover][text_color]" value="{{ $th['cover']['text_color'] ?? '#222222' }}" maxlength="7"></div></div>
            <label class="check" style="align-self:end"><input type="checkbox" name="use_shade" value="1" @checked(($th['cover']['shade'] ?? true) !== false)> Gradasi pemudar di sisi teks (tata letak teks kiri)</label>
            <div class="field"><label>Lapisan lembut di belakang nama</label>
                <div class="color-field"><input type="color" value="{{ ($th['cover']['backdrop'] ?? '') ?: data_get($t->detected, 'center_color', '#FFFFFF') }}" data-sync="c-backdrop"><input class="input" id="c-backdrop" name="theme[cover][backdrop]" value="{{ ($th['cover']['backdrop'] ?? '') ?: data_get($t->detected, 'center_color', '#FFFFFF') }}" maxlength="7"></div>
                <label class="check" style="border:0;padding:4px 0 0"><input type="checkbox" name="use_backdrop" value="1" @checked(!empty($th['cover']['backdrop']))> Pakai (menutup garis hias dari desain yang menabrak nama)</label>
            </div>
            @if($t->tile_path)
                <div class="field"><label>Tekstur latar</label><select class="input" name="theme[tile_on]">@foreach(['none' => 'Tidak dipakai', 'alt' => 'Section selang-seling', 'all' => 'Semua section'] as $k => $l)<option value="{{ $k }}" @selected(($th['tile_on'] ?? 'none') === $k)>{{ $l }}</option>@endforeach</select></div>
            @endif
        </div>
        <div class="form-grid two">
            <div class="field"><label>Posisi vertikal teks di HP (%)</label><input class="input" type="number" name="theme[cover][m_text_y]" value="{{ $th['cover']['m_text_y'] ?? '' }}" min="15" max="85" placeholder="sama dengan desktop"><span class="hint">{{ $t->cover_m_path ? 'Dipakai untuk artwork versi HP.' : 'Berlaku bila ada artwork versi HP.' }}</span></div>
            <div class="field"><label>Artwork versi HP</label>
                @if($t->cover_m_path)<div class="tcard-img" style="aspect-ratio:9/16;max-width:120px"><img src="{{ asset($t->cover_m_path) }}" alt=""></div>@else<span class="hint">Belum ada. Cover di HP memakai potongan versi desktop.</span>@endif
            </div>
            <div class="field"><label>Ganti / unggah artwork versi HP</label><input type="file" name="cover_file_m" accept=".svg,.jpg,.jpeg,.png,.webp"></div>
            <div class="field"><label>Tinggi cover versi HP (px)</label><input class="input" type="number" name="cover_height_m" value="900" min="300" max="3000"></div>
        </div>
        <div class="form-grid two">
            <div class="field"><label>Ganti artwork cover (SVG/JPG/PNG)</label><input type="file" name="cover_file" accept=".svg,.jpg,.jpeg,.png,.webp"></div>
            <div class="field"><label>Tinggi area cover (px)</label><input class="input" type="number" name="cover_height" value="{{ data_get($t->detected, 'cover_height', 900) }}" min="300" max="3000"></div>
        </div>
    </div>

    <div class="card form-grid">
        <h3 style="margin:0">Ornamen hidup</h3>
        @if($t->orn_path)
            <p class="small" style="margin:0">Aktif. Ornamen di cover bergerak{{ $t->corners ? ' dan dipakai sebagai hiasan sudut di setiap section' : '' }} untuk paket dengan fitur animasi (Gold ke atas).</p>
        @else
            <p class="small muted" style="margin:0">Belum ada. Desain berbasis foto memakai efek kamera bergerak dan kelopak jatuh. Untuk ornamen bergerak, unggah ulang SVG dengan layer <code>orn_…</code>.</p>
        @endif
    </div>

    <div class="card toolbar" style="position:sticky;bottom:12px;justify-content:flex-end;box-shadow:var(--shadow)">
        <button class="btn btn-primary">Simpan tema</button>
    </div>
</form>

<aside class="sticky">
    <div class="card" style="padding:14px">
        <div class="toolbar" style="justify-content:space-between;margin-bottom:10px;gap:8px">
            <b class="small">Pratinjau (setelah disimpan)</b>
            <div class="pv-tools">
                <div class="pv-seg" role="group" aria-label="Ukuran pratinjau"><button type="button" class="on" data-pv="hp">HP</button><button type="button" data-pv="laptop">Laptop</button></div>
                <button type="button" class="btn btn-ghost btn-sm" id="pvReload">Muat ulang</button>
            </div>
        </div>
        <div class="pv-device" id="pvDevice" data-mode="hp"><div class="pv-screen" id="pvScreen"><iframe id="pv" src="{{ route('template.demo', $t) }}?paket=gold" title="Pratinjau" allow="autoplay"></iframe></div></div>
    </div>
</aside>
</div>
@endsection
@push('scripts')
<script>
(function () {
  var dev = document.getElementById('pvDevice'), scr = document.getElementById('pvScreen'), fr = document.getElementById('pv');
  var size = { hp: [390, 844], laptop: [1440, 900] };
  function fit() {
    var s = size[dev.dataset.mode], k = scr.clientWidth / s[0];
    if (!k) return;
    fr.style.width = s[0] + 'px'; fr.style.height = (scr.clientHeight / k) + 'px';
    fr.style.transform = 'scale(' + k + ')';
  }
  document.querySelectorAll('[data-pv]').forEach(function (b) { b.addEventListener('click', function () {
    document.querySelectorAll('[data-pv]').forEach(function (x) { x.classList.toggle('on', x === b); });
    dev.dataset.mode = b.dataset.pv; requestAnimationFrame(fit);
  }); });
  document.getElementById('pvReload').addEventListener('click', function () { fr.src = fr.src; });
  window.addEventListener('resize', fit);
  if (window.ResizeObserver) new ResizeObserver(fit).observe(scr);
  fit();
})();
document.querySelectorAll('[data-sync]').forEach(function (c) {
  var t = document.getElementById(c.dataset.sync);
  c.addEventListener('input', function () { t.value = c.value.toUpperCase(); });
  t.addEventListener('input', function () { if (/^#[0-9a-f]{6}$/i.test(t.value)) c.value = t.value; });
});
document.querySelectorAll('[data-hex]').forEach(function (s) { s.addEventListener('click', function () {
  if (navigator.clipboard) navigator.clipboard.writeText(s.dataset.hex); s.title = 'Tersalin ' + s.dataset.hex;
}); });
</script>
@endpush
