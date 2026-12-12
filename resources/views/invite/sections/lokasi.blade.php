@use('App\Support\Fmt')
@php
    $places = collect($order->d('acara', []))->unique(fn ($e) => trim(($e['tempat'] ?? '').($e['alamat'] ?? '')))->values();
@endphp
<section class="sec sec-lokasi {{ $alt ? 'alt' : '' }}{{ !empty($band) ? ' band' : '' }}" id="lokasi">
    <div class="wrap">
        @include('invite.sections._head', ['eyebrow' => 'Lokasi acara', 'title' => 'Sampai Jumpa di Sini'])
        <div class="places">
            @foreach($places as $ev)
                <article class="card place reveal">
                    @unless($mode === 'print')
                        <div class="map"><iframe src="{{ Fmt::mapsEmbed($ev) }}" loading="lazy" title="Peta {{ $ev['tempat'] ?? '' }}" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
                    @endunless
                    <p class="eyebrow">{{ $ev['nama'] ?? '' }}</p>
                    <h3 class="place-name">{{ $ev['tempat'] ?? '' }}</h3>
                    <p class="place-addr">{{ $ev['alamat'] ?? '' }}</p>
                    <a class="btn btn-primary btn-sm" href="{{ Fmt::mapsLink($ev) }}" target="_blank" rel="noopener">Buka Google Maps</a>
                </article>
            @endforeach
        </div>
    </div>
</section>
