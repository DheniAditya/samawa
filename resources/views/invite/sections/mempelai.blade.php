@use('App\Support\Fmt')
@php
    $people = $order->d('mempelai.urutan') === 'pria' ? ['pria', 'wanita'] : ['wanita', 'pria'];
@endphp
<section class="sec sec-mempelai {{ $alt ? 'alt' : '' }}{{ !empty($band) ? ' band' : '' }}" id="mempelai">
    <div class="wrap">
        @include('invite.sections._head', ['eyebrow' => 'Dengan penuh syukur', 'title' => 'Yang Berbahagia'])
        @if($order->d('mempelai.pembuka'))<p class="lead reveal">{{ $order->d('mempelai.pembuka') }}</p>@endif
        <div class="couple">
            @foreach($people as $idx => $who)
                @php $p = $order->d('mempelai.'.$who, []); @endphp
                @if($idx === 1)<div class="couple-amp reveal" aria-hidden="true">&amp;</div>@endif
                <article class="card person person-{{ $who }} reveal">
                    <div class="photo">
                        @if(!empty($p['foto']))
                            <img src="{{ Fmt::img($p['foto']) }}" alt="{{ $p['nama'] ?? '' }}" >
                        @else
                            <span class="photo-ph">{{ Fmt::initials($p['panggilan'] ?? ($p['nama'] ?? '?')) }}</span>
                        @endif
                    </div>
                    <h3 class="person-nick">{{ $p['panggilan'] ?? '' }}</h3>
                    <p class="person-name">{{ $p['nama'] ?? '' }}</p>
                    <p class="person-parent">
                        {{ ($p['anak_ke'] ?? '') ?: ($who === 'pria' ? 'Putra' : 'Putri') }} dari<br>
                        {{ $p['ayah'] ?? '' }}@if(!empty($p['ayah']) && !empty($p['ibu'])) &amp; @endif{{ $p['ibu'] ?? '' }}
                    </p>
                    @if(!empty($p['instagram']))
                        <a class="ig" href="https://instagram.com/{{ ltrim($p['instagram'], '@') }}" target="_blank" rel="noopener">@{{ ltrim($p['instagram'], '@') }}</a>
                    @endif
                </article>
            @endforeach
        </div>
    </div>
</section>
