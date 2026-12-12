<section class="sec sec-ayat {{ $alt ? 'alt' : '' }}{{ !empty($band) ? ' band' : '' }}" id="ayat">
    <div class="wrap narrow">
        <div class="card ayat-card reveal">
            @if($order->d('ayat.arab'))<p class="arab" dir="rtl" lang="ar">{{ $order->d('ayat.arab') }}</p>@endif
            <p class="ayat-arti">“{{ $order->d('ayat.arti') }}”</p>
            <p class="eyebrow">{{ $order->d('ayat.sumber') }}</p>
        </div>
    </div>
</section>
