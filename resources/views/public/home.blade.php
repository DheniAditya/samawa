@extends('layouts.site')

@push('head')
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{{ $templates->flatMap(fn ($t) => array_values($t->theme['fonts'] ?? []))->unique()->map(fn ($f) => 'family='.str_replace(' ', '+', $f).':ital@0;1')->implode('&') }}&display=swap">
@endpush

@section('content')
<section class="hero">
    <div class="container">
        <div>
            <span class="hero-kicker">Mulai {{ $packages->first()?->priceLabel() }} · terima beres</span>
            <h1>Undangan pernikahan digital yang siap kamu bagikan.</h1>
            <p class="lead">Pilih desain, kirim data mempelai, kami yang menyusun. Tamu cukup buka satu tautan: lokasi, RSVP, amplop digital, dan doa restu ada di sana.</p>
            <div class="hero-actions">
                <a class="btn btn-light" href="#katalog">Lihat Desain</a>
                <a class="btn btn-outline-light" href="{{ route('custom.create') }}">Pesan Full Custom</a>
            </div>
            <div class="hero-meta">
                <span><b>{{ $templates->count() }}</b>desain siap pakai</span>
                <span><b>11</b>section undangan</span>
                <span><b>3–10x</b>revisi gratis</span>
            </div>
        </div>
        <div class="phones" aria-hidden="true">
            @foreach($templates->take(2) as $i => $t)
                <div class="phone p{{ $i + 1 }}">@include('partials.tthumb')</div>
            @endforeach
        </div>
    </div>
</section>

<section class="section" id="katalog">
    <div class="container">
        <div class="section-head">
            <div>
                <p class="kicker">Katalog desain</p>
                <h2>Pilih desain yang kamu suka</h2>
                <p class="section-sub">Klik desain untuk melihat contoh undangannya dan memilih paket.</p>
            </div>
            <div class="chips" role="tablist">
                <button class="chip active" data-filter="all" type="button">Semua</button>
                @foreach($categories as $cat)
                    <button class="chip" data-filter="{{ $cat }}" type="button">{{ $cat }}</button>
                @endforeach
            </div>
        </div>
        <div class="catalog">
            @foreach($templates as $t)
                <button type="button" class="tcard" data-cat="{{ $t->category }}" data-slug="{{ $t->slug }}" data-name="{{ $t->name }}" data-desc="{{ $t->description }}" data-demo="{{ route('template.demo', $t) }}" data-order="{{ route('order.create', $t) }}">
                    @include('partials.tthumb')
                    <div class="tcard-meta"><span class="tcard-name">{{ $t->name }}</span><span class="tag">{{ $t->category }}</span></div>
                </button>
            @endforeach
        </div>
    </div>
</section>

<section class="section white" id="cara-pesan">
    <div class="container">
        <p class="kicker">Cara pesan</p>
        <h2 style="margin-bottom:24px">Dari pilih desain sampai dibagikan</h2>
        <div class="steps">
            <div class="step"><h3>Pilih desain & paket</h3><p>Tentukan desain, paket, dan section yang ingin ditampilkan.</p></div>
            <div class="step"><h3>Bayar DP {{ config('samawa.dp_percent') }}%</h3><p>Transfer DP lalu unggah buktinya di halaman pesananmu.</p></div>
            <div class="step"><h3>Kirim data & preview</h3><p>Isi nama, tanggal, lokasi, foto, dan lagu. Lihat preview, revisi gratis sesuai paket.</p></div>
            <div class="step"><h3>Pelunasan & tayang</h3><p>Setelah lunas, undangan tayang dan siap dibagikan ke tamu.</p></div>
        </div>
    </div>
</section>

<section class="section" id="paket">
    <div class="container">
        <p class="kicker">Paket</p>
        <h2>Harga jelas, fitur bertambah di tiap paket</h2>
        <p class="section-sub" style="margin-bottom:28px">Semua paket sudah termasuk backsong dengan tombol play dan versi PDF bila diperlukan.</p>
        <div class="packages">
            @foreach($packages as $p)
                <div class="pkg {{ $p->code === 'gold' ? 'featured' : '' }}">
                    @if($p->code === 'gold')<span class="pkg-badge">Paling diminati</span>@endif
                    <h3>{{ $p->name }}</h3>
                    <div class="pkg-price">{{ $p->priceLabel() }}</div>
                    <ul>@foreach($p->featureList() as $f)<li>{{ $f }}</li>@endforeach</ul>
                    <a class="btn {{ $p->code === 'gold' ? 'btn-primary' : 'btn-secondary' }} btn-block" href="#katalog">Pilih desain</a>
                </div>
            @endforeach
        </div>
        <div class="notes">
            <div class="note"><b>Ganti kalimat tidak memotong kuota.</b> Perubahan copywriting atau ayat tidak dihitung revisi (maksimal {{ config('samawa.copywriting_limit') }}x per pesanan).</div>
            <div class="note"><b>Diskon {{ config('samawa.discount_review') }}% untuk ulasan.</b> Tulis ulasan jujur minimal {{ config('samawa.review_min_sentences') }} kalimat sebelum pelunasan.</div>
            <div class="note"><b>Full custom dihitung per revisi & fitur.</b> Potongan {{ config('samawa.discount_asset') }}% jika desainnya boleh kami jadikan aset katalog.</div>
        </div>
    </div>
</section>

@if($reviews->isNotEmpty())
<section class="section white">
    <div class="container">
        <p class="kicker">Ulasan</p>
        <h2 style="margin-bottom:24px">Kata mereka</h2>
        <div class="reviews">
            @foreach($reviews as $r)
                <div class="review"><div class="stars">{{ str_repeat('★', $r->rating) }}{{ str_repeat('☆', 5 - $r->rating) }}</div><p style="margin:10px 0">{{ $r->body }}</p><b class="small">{{ $r->name }}</b></div>
            @endforeach
        </div>
    </div>
</section>
@endif

<section class="section">
    <div class="container">
        <div class="cta">
            <p class="kicker" style="color:var(--sky)">Full custom</p>
            <h2>Punya contoh desain atau poster yang kamu suka?</h2>
            <p>Kirim referensinya, kita wujudkan kreasimu. Dapat potongan {{ config('samawa.discount_asset') }}% di akhir jika desainnya boleh dijadikan aset.</p>
            <a class="btn btn-light" href="{{ route('custom.create') }}">Mulai Full Custom</a>
        </div>
    </div>
</section>

{{-- Pratinjau mengambang --}}
<div class="modal" id="preview" hidden role="dialog" aria-modal="true" aria-labelledby="pvName">
    <div class="modal-box">
        <button class="modal-close" type="button" aria-label="Tutup" data-close>&times;</button>
        <div class="modal-phone"><div class="frame"><iframe id="pvFrame" title="Pratinjau desain" loading="lazy"></iframe></div></div>
        <div class="modal-info">
            <span class="tag" id="pvCat"></span>
            <h2 id="pvName" style="margin:10px 0 6px;font-size:26px"></h2>
            <p class="muted" id="pvDesc"></p>
            <form id="pvForm" method="get">
                <p class="label" style="margin-top:18px">Pilih paket</p>
                <div class="pkg-pick">
                    @foreach($packages as $p)
                        <label class="pkg-opt">
                            <input type="radio" name="paket" value="{{ $p->code }}" {{ $p->code === 'gold' ? 'checked' : '' }}>
                            <span style="flex:1"><b><span>{{ $p->name }}</span><span>{{ $p->priceLabel() }}</span></b><small>{{ implode(' · ', array_slice($p->featureList(), 0, 4)) }}</small></span>
                        </label>
                    @endforeach
                </div>
                <div class="toolbar">
                    <button class="btn btn-primary" type="submit">Pesan desain ini</button>
                    <a class="btn btn-ghost" id="pvOpen" target="_blank" rel="noopener">Buka contoh penuh</a>
                </div>
            </form>
        </div>
    </div>
</div>
@endsection

@push('scripts')
<script>
(function () {
  var chips = document.querySelectorAll('.chip'), cards = document.querySelectorAll('.tcard');
  chips.forEach(function (c) { c.addEventListener('click', function () {
    chips.forEach(function (x) { x.classList.toggle('active', x === c); });
    var f = c.dataset.filter;
    cards.forEach(function (k) { k.style.display = (f === 'all' || k.dataset.cat === f) ? '' : 'none'; });
  }); });

  var m = document.getElementById('preview'), frame = document.getElementById('pvFrame'), form = document.getElementById('pvForm');
  function demoUrl(base) { var p = form.querySelector('input[name=paket]:checked'); return base + '?paket=' + (p ? p.value : 'gold'); }
  var current = null;
  cards.forEach(function (k) { k.addEventListener('click', function () {
    current = k;
    document.getElementById('pvName').textContent = k.dataset.name;
    document.getElementById('pvDesc').textContent = k.dataset.desc;
    document.getElementById('pvCat').textContent = k.dataset.cat;
    form.action = k.dataset.order;
    frame.src = demoUrl(k.dataset.demo);
    document.getElementById('pvOpen').href = demoUrl(k.dataset.demo);
    m.hidden = false; document.body.style.overflow = 'hidden';
  }); });
  form.addEventListener('change', function () { if (!current) return; frame.src = demoUrl(current.dataset.demo); document.getElementById('pvOpen').href = demoUrl(current.dataset.demo); });
  function close() { m.hidden = true; frame.src = 'about:blank'; document.body.style.overflow = ''; }
  m.addEventListener('click', function (e) { if (e.target === m || e.target.hasAttribute('data-close')) close(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !m.hidden) close(); });
})();
</script>
@endpush
