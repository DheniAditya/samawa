@use('App\Support\Fmt')
@php
    /* Cover berlatar foto mempelai. Dipakai undangan (section) dan thumbnail katalog ($ccThumb). */
    $thumb = $ccThumb ?? false;
    $kind = $cc['kind'];
    $ph = $cc['photos'];
    [$n1, $n2] = array_pad(explode(' & ', $ccNames, 2), 2, '');
    $slots = $kind === 'joint' ? ['j'] : ($cc['first'] === 'm' ? ['m', 'w'] : ['w', 'm']);
    $label = ['w' => 'Mempelai wanita', 'm' => 'Mempelai pria', 'j' => 'Kedua mempelai'];
    $tag = $thumb ? 'div' : 'section';
    $akadName = str_contains(mb_strtolower($ccAkad['nama'] ?? ''), 'akad') ? $ccAkad['nama'] : 'Akad Nikah';
@endphp
<{{ $tag }} class="{{ $thumb ? '' : 'sec sec-cover ' }}cc cc-{{ $kind }} {{ $cc['cfg']['class'] ?? '' }} {{ $thumb ? 'cc-thumb' : '' }} {{ mb_strlen($guest ?? '') > 20 ? 'cc-longguest' : '' }} {{ in_array($mode ?? '', ['demo', 'preview'], true) && ! $thumb ? 'cc-ribbon' : '' }}" @unless($thumb) id="cover" @endunless
    style="{{ \App\Support\CoupleCover::vars($cc, $template, $ccNames) }};--cc-ft:'{{ $template->t('fonts.heading') }}',serif;--cc-fb:'{{ $template->t('fonts.body') }}',sans-serif;--cc-fsc:'{{ $template->t('fonts.script') }}',cursive;--cc-it:{{ $template->t('title_italic') ? 'italic' : 'normal' }}">
    <div class="cc-in">
        @foreach($slots as $i => $k)
            @if($kind === 'slant' && $i === 1)<i class="cc-line" aria-hidden="true"></i>@endif
            <div class="cc-ph cc-ph{{ $i + 1 }}" style="{{ $ph[$k]['style'] }}">
                <div class="cc-crop">
                    @if($ph[$k]['src'])<img src="{{ $ph[$k]['src'] }}" alt="{{ $label[$k] }}" @if($thumb) loading="lazy" @endif>
                    @elseif(($mode ?? '') !== 'live')<span class="cc-empty">{{ $k === 'j' ? 'Foto berdua' : 'Foto '.mb_strtolower($label[$k]) }} belum diunggah</span>@endif
                </div>
            </div>
        @endforeach
        <i class="cc-shade cc-shade-t" aria-hidden="true"></i><i class="cc-shade cc-shade-m" aria-hidden="true"></i><i class="cc-shade cc-shade-b" aria-hidden="true"></i>
        @if($kind === 'stamp' && ! empty($ccAkad['tanggal']))
            <svg class="cc-mark" viewBox="0 0 120 120" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><circle cx="60" cy="60" r="56"/><circle cx="60" cy="60" r="40"/><g text-anchor="middle" font-size="18" fill="currentColor" stroke="none"><text x="60" y="58">{{ mb_strtoupper(Fmt::date($ccAkad['tanggal'], 'd M')) }}</text><text x="60" y="78">{{ Fmt::date($ccAkad['tanggal'], 'Y') }}</text></g></svg>
        @endif
        <div class="cc-text">
            <div class="cc-head">
                <p class="cc-eye">{{ $ccTitle }}</p>
                <{{ $thumb ? 'div' : 'h1' }} class="cc-names"><span>{{ $n1 }}</span> <span class="cc-amp">&amp;</span> <span>{{ $n2 }}</span></{{ $thumb ? 'div' : 'h1' }}>
            </div>
            @if($ccAkad && (! empty($ccAkad['tanggal']) || ! empty($ccAkad['kota'])))
                <p class="cc-akad"><span>{{ $akadName }}</span> @if(! empty($ccAkad['tanggal']))<b>{{ Fmt::date($ccAkad['tanggal'], 'd m Y') }}</b>@endif @if(! empty($ccAkad['kota']))<em>{{ $ccAkad['kota'] }}</em>@endif</p>
            @endif
            @if(($mode ?? '') !== 'print')
                <div class="cc-foot">
                    <p class="cc-guest">Kepada Yth. Bapak/Ibu/Saudara/i<b>{{ ($guest ?? '') ?: 'Tamu Undangan' }}</b></p>
                    @if($thumb)<span class="cc-btn">@else<button type="button" class="cc-btn" id="openBtn">@endif
                        <svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M20 4H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2zm0 4-8 5-8-5V6l8 5 8-5z"/></svg>Buka Undangan
                    @if($thumb)</span>@else</button>@endif
                </div>
            @endif
        </div>
    </div>
</{{ $tag }}>
