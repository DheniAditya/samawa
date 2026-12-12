@php $wishes = $order->exists ? $order->wishes()->limit(50)->get() : collect(); @endphp
<section class="sec sec-ucapan {{ $alt ? 'alt' : '' }}{{ !empty($band) ? ' band' : '' }}" id="ucapan">
    <div class="wrap narrow">
        @include('invite.sections._head', ['eyebrow' => 'Doa restu', 'title' => 'Ucapan & Doa'])
        @unless($mode === 'print')
            <form class="card form reveal" id="wishForm">
                <label>Nama<input name="name" required maxlength="80" value="{{ $guest }}"></label>
                <label>Ucapan & doa<textarea name="message" required maxlength="600" rows="3"></textarea></label>
                <button class="btn btn-primary" type="submit">Kirim Ucapan</button>
            </form>
        @endunless
        <p class="muted-sm wish-count reveal"><span id="wishCount">{{ $order->exists ? $order->wishes()->count() : 0 }}</span> ucapan</p>
        <ul class="wishes" id="wishList">
            @foreach($wishes as $w)
                <li class="card wish"><b>{{ $w->name }}</b><p>{{ $w->message }}</p><time>{{ $w->created_at->locale('id')->diffForHumans() }}</time></li>
            @endforeach
        </ul>
    </div>
</section>
