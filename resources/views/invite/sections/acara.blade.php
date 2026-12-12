@use('App\Support\Fmt')
<section class="sec sec-acara {{ $alt ? 'alt' : '' }}{{ !empty($band) ? ' band' : '' }}" id="acara">
    <div class="wrap">
        @include('invite.sections._head', ['eyebrow' => 'Save the date', 'title' => 'Rangkaian Acara'])
        @if($first && $mode !== 'print')
            <div class="countdown reveal" id="countdown" aria-label="Hitung mundur">
                <div><b data-cd="d">0</b><span>Hari</span></div>
                <div><b data-cd="h">0</b><span>Jam</span></div>
                <div><b data-cd="m">0</b><span>Menit</span></div>
                <div><b data-cd="s">0</b><span>Detik</span></div>
            </div>
        @endif
        <div class="events">
            @foreach($order->d('acara', []) as $ev)
                <article class="card event reveal">
                    <h3 class="event-name">{{ $ev['nama'] ?? 'Acara' }}</h3>
                    <p class="event-day">{{ Fmt::date($ev['tanggal'] ?? null, 'l') }}</p>
                    <p class="event-date"><span>{{ Fmt::date($ev['tanggal'] ?? null, 'j') }}</span>{{ Fmt::date($ev['tanggal'] ?? null, 'F Y') }}</p>
                    <p class="event-time">{{ Fmt::time($ev['mulai'] ?? null, $ev['selesai'] ?? null) }}</p>
                    <p class="event-place"><strong>{{ $ev['tempat'] ?? '' }}</strong><br>{{ $ev['alamat'] ?? '' }}</p>
                    @unless($mode === 'print')
                        <a class="btn btn-ghost btn-sm" href="{{ Fmt::gcal($ev, $order->coupleTitle()) }}" target="_blank" rel="noopener">Simpan ke Kalender</a>
                    @endunless
                </article>
            @endforeach
        </div>
    </div>
</section>
