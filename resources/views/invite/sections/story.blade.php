<section class="sec sec-story {{ $alt ? 'alt' : '' }}{{ !empty($band) ? ' band' : '' }}" id="story">
    <div class="wrap">
        @include('invite.sections._head', ['eyebrow' => 'Kisah kami', 'title' => 'Perjalanan Cinta'])
        <ol class="timeline">
            @foreach($order->d('story', []) as $s)
                <li class="card moment reveal">
                    <p class="moment-when">{{ $s['waktu'] ?? '' }}</p>
                    <h3 class="moment-title">{{ $s['judul'] ?? '' }}</h3>
                    <p>{{ $s['isi'] ?? '' }}</p>
                </li>
            @endforeach
        </ol>
    </div>
</section>
