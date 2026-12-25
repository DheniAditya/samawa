@php
    $th = $t->theme; $cv = $th['cover'] ?? [];
    $font = ($th['title'] ?? 'heading') === 'script' ? ($th['fonts']['script'] ?? 'serif') : ($th['fonts']['heading'] ?? 'serif');
    $hasM = (bool) $t->cover_m_path;
    // $live: tampilkan latar + ornamen hidup versi HP (dipakai mockup HP di hero), posisi sama seperti undangan di HP
    $live = ($live ?? false) && $t->orn_m_path && $t->bg_m_path;
    $left = ! $hasM && ($cv['layout'] ?? 'center') === 'left';
    $akad = \App\Models\Order::demoAkad(); // tanggal & kota akad contoh, sama dengan demo undangan
    $ty = $live ? ($cv['m_text_y'] ?? 50) : ($left ? 74 : ($hasM ? ($cv['thumb_text_y'] ?? $cv['m_text_y'] ?? 50) : ($cv['text_y'] ?? 50)));
    $bd = ($cv['backdrop'] ?? '') ?: ($left ? ($th['colors']['bg'] ?? '#fff') : 'transparent');
    // Warna tombol sama dengan cover undangan (invite.css: overlay-dark, cover-light)
    [$btn, $btnFg] = match (true) {
        ($cv['overlay'] ?? '') === 'dark' => ['#fff', '#111'],
        (bool) ($cv['light'] ?? false) => ['#fff', $th['colors']['primary'] ?? '#333'],
        default => [$th['colors']['primary'] ?? '#333', $th['colors']['on_primary'] ?? '#fff'],
    };
@endphp
@if($cc = \App\Support\CoupleCover::make($t))
<div class="tcard-img tthumb is-couple">
    @include('invite._couple', ['template' => $t, 'cc' => $cc, 'ccThumb' => true, 'ccNames' => $t->t('demo.nama', 'Anindya').' & Raka', 'ccAkad' => $akad, 'ccTitle' => 'The Wedding of'])
</div>
@else
<div class="tcard-img tthumb {{ $left ? 'is-left' : '' }} {{ ! $live && $ty >= 60 ? 'is-low' : '' }} {{ ($cv['overlay'] ?? '') === 'dark' ? 'is-darkov' : '' }}"
     style="--tc:{{ $cv['text_color'] ?? '#222' }};--tf:'{{ $font }}';--ta:{{ $th['colors']['accent'] ?? '#999' }};--tbd:{{ $bd }};--ty:{{ $ty }};--tbtn:{{ $btn }};--tbtnfg:{{ $btnFg }};--thf:'{{ $th['fonts']['heading'] ?? 'serif' }}';--tst:{{ ($th['title_italic'] ?? false) ? 'italic' : 'normal' }};--tsf:'{{ $th['fonts']['script'] ?? 'cursive' }}';--tbf:'{{ $th['fonts']['body'] ?? 'sans-serif' }}'">
    @if($live)
        <img class="tthumb-bg" src="{{ asset($t->bg_m_path) }}" alt="Desain {{ $t->name }}" style="object-position:center {{ $cv['m_pos'] ?? 'top' }}">
        <img class="tthumb-orn" src="{{ asset($t->orn_m_path) }}" alt="" aria-hidden="true" style="object-position:center {{ $cv['m_pos'] ?? 'top' }}">
    @else
        <img src="{{ asset($t->thumb_path) }}" alt="Desain {{ $t->name }}" loading="lazy">
    @endif
    {{-- Isi cover lengkap, urutannya sama dengan invite/sections/cover --}}
    <div class="tthumb-text" aria-hidden="true">
        <small>The Wedding of</small><b>Anindya</b><i>&amp;</i><b>Raka</b>
        <span class="tthumb-akad"><span>Akad Nikah</span><em>{{ \App\Support\Fmt::date($akad['tanggal'], 'd m Y') }}</em>{{ $akad['kota'] }}</span>
        <span class="tthumb-guest">Kepada Yth. Bapak/Ibu/Saudara/i<strong>Tamu Undangan</strong></span>
        <span class="tthumb-btn"><svg viewBox="0 0 24 24"><path fill="currentColor" d="M20 4H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2zm0 4-8 5-8-5V6l8 5 8-5z"/></svg>Buka Undangan</span>
    </div>
</div>
@endif
