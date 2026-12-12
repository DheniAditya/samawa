@use('App\Support\Fmt')
@php
    $toTable = $order->hasFeature('rsvp_table');
    $waNo = $order->d('rsvp.wa') ?: $order->customer_wa;
@endphp
<section class="sec sec-rsvp {{ $alt ? 'alt' : '' }}{{ !empty($band) ? ' band' : '' }}" id="rsvp">
    <div class="wrap narrow">
        @include('invite.sections._head', ['eyebrow' => 'Kehadiran', 'title' => 'Konfirmasi Kehadiran'])
        @if($order->d('rsvp.batas'))<p class="lead reveal">Mohon konfirmasi sebelum {{ Fmt::date($order->d('rsvp.batas')) }}.</p>@endif
        @unless($mode === 'print')
            <form class="card form reveal" id="rsvpForm" data-mode="{{ $toTable ? 'db' : 'wa' }}" data-wa="{{ $waNo ? Fmt::waLink($waNo) : '' }}" data-couple="{{ $order->coupleTitle() }}">
                <label>Nama<input name="name" required maxlength="80" value="{{ $guest }}"></label>
                <fieldset class="choice">
                    <label><input type="radio" name="attendance" value="hadir" checked> Hadir</label>
                    <label><input type="radio" name="attendance" value="tidak"> Berhalangan</label>
                </fieldset>
                <label>Jumlah tamu
                    <select name="guests">@for($i = 1; $i <= 5; $i++)<option value="{{ $i }}">{{ $i }} orang</option>@endfor</select>
                </label>
                <label>Pesan (opsional)<textarea name="message" maxlength="400" rows="2"></textarea></label>
                <button class="btn btn-primary" type="submit">{{ $toTable ? 'Kirim Konfirmasi' : 'Konfirmasi via WhatsApp' }}</button>
            </form>
        @endunless
    </div>
</section>
