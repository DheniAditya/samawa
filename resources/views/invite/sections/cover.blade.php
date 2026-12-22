@use('App\Support\Fmt')
@if(!empty($cc))
@include('invite._couple', ['ccNames' => $order->coupleTitle(), 'ccAkad' => $order->akadEvent(), 'ccTitle' => $order->d('cover.judul', 'The Wedding of')])
@else
@php $live = $anim && $template->orn_path; @endphp
@php $m = (bool) $template->cover_m_path; $liveM = $live && $template->orn_m_path; @endphp
<section class="sec sec-cover" id="cover" style="--cover-img:url('{{ asset($template->cover_path) }}');@if($m)--cover-img-m:url('{{ asset($template->cover_m_path) }}');@endif">
    @if($live)
        <div class="cover-art cover-layers" aria-hidden="true">
            <picture>@if($liveM)<source media="(max-width: 759px)" srcset="{{ asset($template->bg_m_path) }}">@elseif($m)<source media="(max-width: 759px)" srcset="{{ asset($template->cover_m_path) }}">@endif<img class="cover-bg" src="{{ asset($template->bg_path) }}" alt=""></picture>
            <picture>@if($liveM)<source media="(max-width: 759px)" srcset="{{ asset($template->orn_m_path) }}">@elseif($m)<source media="(max-width: 759px)" srcset="data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==">@endif<img class="cover-orn" src="{{ asset($template->orn_path) }}" alt=""></picture>
        </div>
    @else
        <div class="cover-art" aria-hidden="true"></div>
    @endif
    <div class="cover-shade" aria-hidden="true"></div>
    <div class="cover-body">
        <p class="eyebrow">{{ $order->d('cover.judul', 'The Wedding of') }}</p>
        <h1 class="cover-names">
            @php [$n1, $n2] = array_pad(explode(' & ', $order->coupleTitle(), 2), 2, ''); @endphp
            <span>{{ $n1 }}</span><span class="amp">&amp;</span><span>{{ $n2 }}</span>
        </h1>
        @php $akad = $order->akadEvent(); @endphp
        @if($akad && (! empty($akad['tanggal']) || ! empty($akad['kota'])))
            <p class="cover-date">
                <span class="cover-date-label">{{ str_contains(mb_strtolower($akad['nama'] ?? ''), 'akad') ? $akad['nama'] : 'Akad Nikah' }}</span>
                @if(! empty($akad['tanggal']))<span class="cover-date-val">{{ Fmt::date($akad['tanggal'], 'd m Y') }}</span>@endif
                @if(! empty($akad['kota']))<span class="cover-date-place">{{ $akad['kota'] }}</span>@endif
            </p>
        @endif
        @unless($mode === 'print')
            <div class="cover-guest">
                <p class="muted-sm">Kepada Yth. Bapak/Ibu/Saudara/i</p>
                <p class="guest-name">{{ $guest ?: 'Tamu Undangan' }}</p>
            </div>
            <button type="button" class="btn btn-primary" id="openBtn">
                <svg viewBox="0 0 24 24" width="16" height="16"><path fill="currentColor" d="M20 4H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2zm0 4-8 5-8-5V6l8 5 8-5z"/></svg>
                Buka Undangan
            </button>
        @endunless
    </div>
</section>
@endif
