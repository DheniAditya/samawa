@php
    $th = $t->theme; $cv = $th['cover'] ?? [];
    $font = ($th['title'] ?? 'heading') === 'script' ? ($th['fonts']['script'] ?? 'serif') : ($th['fonts']['heading'] ?? 'serif');
    $left = ($cv['layout'] ?? 'center') === 'left';
    $bd = ($cv['backdrop'] ?? '') ?: ($left ? ($th['colors']['bg'] ?? '#fff') : 'transparent');
@endphp
<div class="tcard-img tthumb {{ $left ? 'is-left' : '' }} {{ ($cv['overlay'] ?? '') === 'dark' ? 'is-darkov' : '' }}"
     style="--tc:{{ $cv['text_color'] ?? '#222' }};--tf:'{{ $font }}';--ta:{{ $th['colors']['accent'] ?? '#999' }};--tbd:{{ $bd }};--ty:{{ $left ? 74 : ($cv['text_y'] ?? 50) }}%;--tst:{{ ($th['title_italic'] ?? false) ? 'italic' : 'normal' }};--tsf:'{{ $th['fonts']['script'] ?? 'cursive' }}';--tbf:'{{ $th['fonts']['body'] ?? 'sans-serif' }}'">
    <img src="{{ asset($t->thumb_path) }}" alt="Desain {{ $t->name }}" loading="lazy">
    <div class="tthumb-text" aria-hidden="true"><small>The Wedding of</small><b>Anindya</b><i>&amp;</i><b>Raka</b></div>
</div>
