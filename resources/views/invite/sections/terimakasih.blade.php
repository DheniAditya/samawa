@use('App\Support\Fmt')
<section class="sec sec-terimakasih {{ $alt ? 'alt' : '' }}{{ !empty($band) ? ' band' : '' }}" id="terimakasih">
    <div class="wrap narrow">
        <div class="thanks reveal">
            <h2 class="sec-title">Terima Kasih</h2>
            <span class="divider" aria-hidden="true"><i></i></span>
            <p class="lead">{{ $order->d('terimakasih.pesan') }}</p>
            <p class="eyebrow">{{ $order->d('terimakasih.penutup', 'Kami yang berbahagia') }}</p>
            <p class="thanks-names">{{ $order->coupleTitle() }}</p>
        </div>
        @if(!empty($ytId) && $mode !== 'print')
            <div class="now-playing">
                <p class="muted-sm">Lagu pengiring</p>
                <div class="yt-frame"><div id="ytPlayer"></div></div>
            </div>
        @endif
        <p class="credit">Undangan digital oleh <a href="{{ route('undangan') }}">{{ config('shafwah.invitation') }}</a></p>
    </div>
</section>
