<section class="sec sec-gift {{ $alt ? 'alt' : '' }}{{ !empty($band) ? ' band' : '' }}" id="gift">
    <div class="wrap">
        @include('invite.sections._head', ['eyebrow' => 'Tanda kasih', 'title' => 'Amplop Digital'])
        @if($order->d('gift.pengantar'))<p class="lead reveal">{{ $order->d('gift.pengantar') }}</p>@endif
        <div class="gifts">
            @foreach($order->d('gift.rekening', []) as $r)
                <article class="card gift-card reveal">
                    <p class="eyebrow">{{ $r['bank'] ?? '' }}</p>
                    <p class="gift-no">{{ $r['nomor'] ?? '' }}</p>
                    <p class="muted-sm">a.n. {{ $r['nama'] ?? '' }}</p>
                    @unless($mode === 'print')<button type="button" class="btn btn-ghost btn-sm" data-copy="{{ $r['nomor'] ?? '' }}">Salin Nomor</button>@endunless
                </article>
            @endforeach
            @php
                $kadoAddr = $order->d('gift.alamat_kado');
                $kadoHp = $order->d('gift.kado_hp');
                $kadoNama = $order->d('gift.kado_nama') ?: $order->d('mempelai.wanita.nama');
            @endphp
            @if($kadoAddr)
                <article class="card gift-card reveal">
                    <p class="eyebrow">Kirim Kado</p>
                    @if($kadoNama)<p class="gift-name">{{ $kadoNama }}</p>@endif
                    @if($kadoHp)<p class="muted-sm gift-hp">{{ $kadoHp }}</p>@endif
                    <p class="gift-addr">{{ $kadoAddr }}</p>
                    @unless($mode === 'print')<button type="button" class="btn btn-ghost btn-sm" data-copy="{{ trim(implode("\n", array_filter([$kadoNama, $kadoHp, $kadoAddr]))) }}">Salin Alamat</button>@endunless
                </article>
            @endif
        </div>
    </div>
</section>
