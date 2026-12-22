@extends('layouts.site')
@use('App\Models\Order')
@use('App\Support\Fmt')

@push('head')
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{{ $templates->flatMap(fn ($t) => array_values($t->theme['fonts'] ?? []))->unique()->map(fn ($f) => 'family='.str_replace(' ', '+', $f).':ital@0;1')->implode('&') }}&display=swap">
@endpush

@section('content')
<section class="hero">
    <div class="container">
        <div>
            <h1>Undangan Digital Terima Beres</h1>
            <p class="lead">Pilih template siap pakai atau kreasikan idemu sendiri. Bebas pilih section: Rangkaian Acara, Ayat-ayat Suci, Lokasi, RSVP, Galeri, Gift dan lain-lain.</p>
            <div class="paths">
                <a class="path" href="#katalog">
                    <span class="path-kicker">Pilih desain siap pakai</span>
                    <b>Mulai dari {{ $packages->first()?->priceLabel() }}</b>
                    <span class="path-sub"> Lebih dari {{ $templates->count() - 1 }} desain, lalu order</span>
                    <span class="path-cta" style="display:inline-flex;align-items:center;gap:6px">Lihat katalog
                        <svg class="cta-arrow" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="display:block;flex-shrink:0">
                            <path d="M5 12h14"/><path d="m13 6 6 6-6 6"/>
                        </svg>
                    </span>
                </a>
                <a class="path path-custom" href="#full-custom">
                    <span class="path-kicker">Full Custom</span>
                    <b>Kreasikan idemu</b>
                    <span class="path-sub">Chat admin, konsultasi hingga jadi.</span>
                    <span class="path-cta" style="display:inline-flex;align-items:center;gap:6px;white-space:nowrap">Order sekarang
                        <svg class="cta-arrow" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="display:block;flex-shrink:0">
                            <path d="M5 12h14"/><path d="m13 6 6 6-6 6"/>
                        </svg>
                    </span>
                </a>
            </div>
        </div>
        <div class="phones" aria-hidden="true">
            @php
                // HP depan: White Peony; HP belakang: Boho & Cream (keduanya dengan ornamen hidup)
                $heroMain = $templates->firstWhere('slug', 'white-peony') ?? $templates->first();
                $heroBack = $templates->firstWhere('slug', 'boho-cream');
                if (! $heroBack || $heroBack->id === $heroMain?->id) { $heroBack = $templates->first(fn ($x) => $x->id !== $heroMain?->id); }
            @endphp
            @if($heroBack)<div class="phone p1">@include('partials.tthumb', ['t' => $heroBack, 'live' => true])</div>@endif
            @if($heroMain)<div class="phone p2">@include('partials.tthumb', ['t' => $heroMain, 'live' => true])</div>@endif
        </div>
    </div>
</section>

<section class="section" id="katalog">
    <div class="container">
        <div class="section-head">
            <div>
                <p class="kicker">Katalog desain</p>
                <h2>Pilih desain yang kamu suka</h2>
            </div>
        </div>
        <div class="catalog-tools">
            <label class="search">
                <svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><circle cx="11" cy="11" r="7" fill="none" stroke="currentColor" stroke-width="2"/><path d="M20 20l-3.5-3.5" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>
                <input type="search" id="q" placeholder="Cari desain, warna, atau hashtag" autocomplete="off">
            </label>
            <div class="chips" role="tablist">
                <button class="chip active" data-filter="all" type="button">Semua</button>
                @foreach($categories as $cat)
                    <button class="chip" data-filter="{{ $cat }}" type="button">{{ $cat }}</button>
                @endforeach
            </div>
        </div>
        @if($popularTags)
            <div class="tagline">@foreach($popularTags as $tag)<button type="button" class="hashtag" data-tag="{{ $tag }}">#{{ $tag }}</button>@endforeach</div>
        @endif
        <div class="catalog" id="catalog">
            <a class="tcard tcard-custom" href="#full-custom" data-cat="*" data-search="full custom desain sendiri custom">
                <div class="tcard-img"><div class="custom-face"><span>Full Custom</span><b>Kreasikan<br>idemu</b><small>Chat admin lalu kirim contoh yang kamu suka, konsultasi hingga jadi.</small>
                    <span class="path-cta" style="display:inline-flex;align-items:center;gap:6px;white-space:nowrap">Order sekarang
                        <svg class="cta-arrow" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="display:block;flex-shrink:0">
                            <path d="M5 12h14"/><path d="m13 6 6 6-6 6"/>
                        </svg>
                    </span>
                    </div>
                </div>
                <div class="tcard-meta"><span class="tcard-name">Full Custom</span><span class="tag">Andalan</span></div>
            </a>
            @foreach($templates as $t)
                <button type="button" class="tcard" data-cat="{{ $t->category }}" data-search="{{ mb_strtolower($t->name.' '.$t->category.' '.$t->description.' '.collect($t->tagList())->map(fn ($x) => '#'.$x.' '.$x)->implode(' ')) }}" data-slug="{{ $t->slug }}" data-name="{{ $t->name }}" data-desc="{{ $t->description }}" data-tags="{{ collect($t->tagList())->map(fn ($x) => '#'.$x)->implode(' ') }}" data-demo="{{ route('template.demo', $t) }}" data-order="{{ route('order.create', $t) }}" data-cat-label="{{ $t->category }}">
                    @include('partials.tthumb')
                    <div class="tcard-meta"><span class="tcard-name">{{ $t->name }}</span><span class="tag">{{ $t->category }}</span></div>
                </button>
            @endforeach
        </div>
        <div class="catalog-more" id="catMoreWrap" hidden>
            <button type="button" class="btn btn-secondary" id="catMore">Lihat selengkapnya</button>
        </div>
        <div class="empty-search card" id="emptySearch" hidden>
            <h3 style="margin:0 0 6px">Desain yang kamu cari belum ada</h3>
            <p class="muted" style="margin:0 0 14px">Tidak masalah. Ceritakan desain impianmu dan kami buatkan khusus lewat Full Custom.</p>
<<<<<<< Updated upstream
            <div class="toolbar"><a class="btn btn-primary" href="#full-custom">Coba Full Custom</a><a class="btn btn-ghost" target="_blank" rel="noopener" href="{{ Fmt::waLink(config('samawa.admin_wa'), 'Halo admin shafwah, saya mencari desain undangan: ') }}">Tanya admin</a></div>
=======
            <div class="toolbar"><a class="btn btn-primary" href="#full-custom">Coba Full Custom</a><a class="btn btn-ghost" target="_blank" rel="noopener" href="{{ Fmt::waLink(config('shafwah.admin_wa'), 'Halo admin shafwah, saya mencari desain undangan: ') }}">Tanya admin</a></div>
>>>>>>> Stashed changes
        </div>
    </div>
</section>

<section class="section white" id="cara-pesan">
    <div class="container">
        <p class="kicker">Cara pesan</p>
        <h2 style="margin-bottom:24px">Dari pilih desain sampai siap dibagikan</h2>
        <div class="steps steps-5">
            <div class="step"><h3>Pilih desain & paket</h3><p>Pilih desain di katalog, lalu tentukan paket dan section yang ingin ditampilkan.</p></div>
            <div class="step step-wa"><h3>Order</h3><p>Klik order via website atau lewat chat admin. Free konsultasi hingga jadi.</p>
<<<<<<< Updated upstream
                <a class="btn btn-success btn-sm" style="margin-top:12px" target="_blank" rel="noopener" href="{{ Fmt::waLink(config('samawa.admin_wa'), 'Halo admin shafwah, saya ingin memesan undangan digital.') }}">Chat Admin</a></div>
            <div class="step"><h3>Bayar DP minimal {{ config('samawa.dp_percent') }}%</h3><p>Unggah bukti pembayaran di halaman pesanan atau chat admin.</p></div>
=======
                <a class="btn btn-success btn-sm" style="margin-top:12px" target="_blank" rel="noopener" href="{{ Fmt::waLink(config('shafwah.admin_wa'), 'Halo admin shafwah, saya ingin memesan undangan digital.') }}">Chat Admin</a></div>
            <div class="step"><h3>Bayar DP minimal {{ config('shafwah.dp_percent') }}%</h3><p>Unggah bukti pembayaran di halaman pesanan atau chat admin.</p></div>
>>>>>>> Stashed changes
            <div class="step"><h3>Kirim data lalu review</h3><p>Isi nama, tanggal, lokasi, foto, dan lagu. Lihat preview, revisi jika diperlukan.</p></div>
            <div class="step"><h3>Pelunasan</h3><p>Unggah bukti pelunasan di halaman pesanan atau chat admin. Link undangan siap dibagikan.</p></div>
        </div>
    </div>
</section>

<section class="section" id="paket">
    <div class="container">
        <p class="kicker">Pilihan Paket</p>
        <h2 style="margin-bottom:28px">Harga jelas, Order mudah, Hasil berkualitas</h2>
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
            <div class="pkg pkg-custom">
                <h3>Full Custom</h3>
                <div class="pkg-price">{{ $pricing['base'] > 0 ? 'Mulai '.Order::rupiah($pricing['base']) : 'Start From Rp150rb' }}</div>
                <ul>
                    <li>Desain dibuat khusus dari contohmu</li>
                    <li>Semua section & fitur bisa dipilih</li>
                    <li>Dihitung per section dan revisi</li>
                    <li>Diskon {{ config('shafwah.discount_asset') }}% bila boleh dijadikan aset</li>
                </ul>
                <a class="btn btn-light btn-block" href="#full-custom">Gratis konsultasi</a>
            </div>
        </div>
        <div class="pkg-qa">
            <p class="pkg-qa-q"><span aria-hidden="true">🙋‍♀️</span><b>Kak, mau paket Bronze tapi upgrade dapat video undangan, apakah bisa?</b></p>
            <p class="pkg-qa-a"><span aria-hidden="true">👩‍💼</span><span>Boleh banget kakak. Silakan tambahkan keterangan ketika order ya.</span></p>
        </div>
        {{-- Catatan paket (disembunyikan sementara)
        <div class="notes">
            <div class="note"><b>Ornamen hidup mulai paket Gold.</b> Bunga dan hiasan di desain bergerak lembut seperti undangan animasi.</div>
        </div>
        --}}
    </div>
</section>

<section class="section white" id="full-custom">
    <div class="container">
        <div class="custom-wrap">
            <div>
                <p class="kicker">Full Custom</p>
                <h2>Punya contoh desain, sketsa, atau poster yang kamu suka?</h2>
                <p class="section-sub">Kirim referensinya, kita wujudkan idemu menjadi undangan digital dan siap dibagikan. Konsultasi gratis, harga dihitung per section dan revisi.</p>
                <ol class="custom-steps">
                    <li><b>Kirim referensi</b><span>Contoh, sketsa, warna, atau tema yang kamu inginkan.</span></li>
                    <li><b>Konsultasi</b><span>Konsultasikan dengan admin sepuasnya.</span></li>
                    <li><b>Desain & revisi</b><span>Tunggu hasilnya, review, revisi jika diperlukan.</span></li>
                    <li><b>Diskon {{ config('shafwah.discount_asset') }}%</b><span>Jika desainnya boleh dijadikan aset di katalog kami.</span></li>
                </ol>
                <div class="toolbar" style="margin-top:20px">
                    <a class="btn btn-primary" href="{{ route('custom.create') }}">Kirim referensi</a>
<<<<<<< Updated upstream
                    <a class="btn btn-success" target="_blank" rel="noopener" href="{{ Fmt::waLink(config('samawa.admin_wa'), 'Halo admin shafwah, saya ingin konsultasi undangan Full Custom.') }}">Konsultasi via WhatsApp</a>
=======
                    <a class="btn btn-success" target="_blank" rel="noopener" href="{{ Fmt::waLink(config('shafwah.admin_wa'), 'Halo admin shafwah, saya ingin konsultasi undangan Full Custom.') }}">Konsultasi via WhatsApp</a>
>>>>>>> Stashed changes
                </div>
            </div>
            <div>@include('public._estimator')</div>
        </div>
        @if($customShowcase->isNotEmpty())
            <h3 style="margin:40px 0 16px">Hasil Full Custom</h3>
            <div class="catalog">
                @foreach($customShowcase as $t)
                    <a class="tcard" href="{{ route('template.demo', $t) }}?paket=gold" target="_blank">@include('partials.tthumb')<div class="tcard-meta"><span class="tcard-name">{{ $t->name }}</span><span class="tag">Custom</span></div></a>
                @endforeach
            </div>
        @endif
    </div>
</section>

@if($reviews->isNotEmpty())
<section class="section">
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

{{-- Pratinjau mengambang --}}
<div class="modal" id="preview" hidden role="dialog" aria-modal="true" aria-labelledby="pvName" data-wa="{{ Fmt::waLink(config('shafwah.admin_wa')) }}">
    <div class="modal-box">
        <button class="modal-close" type="button" aria-label="Tutup" data-close>&times;</button>
        <div class="modal-phone"><div class="frame"><div class="screen"><iframe id="pvFrame" title="Pratinjau desain" loading="lazy" allow="autoplay; encrypted-media"></iframe></div></div></div>
        <div class="modal-info">
            <span class="tag" id="pvCat"></span>
            <h2 id="pvName" style="margin:10px 0 6px;font-size:26px"></h2>
            <p class="muted" id="pvDesc" style="margin-bottom:4px"></p>
            <p class="small" id="pvTags" style="color:var(--sec-text)"></p>
            <form id="pvForm" method="get">
                <p class="label" style="margin-top:14px">Pilih paket</p>
                <div class="pkg-pick">
                    @foreach($packages as $p)
                        <label class="pkg-opt">
                            <input type="radio" name="paket" value="{{ $p->code }}" data-name="{{ $p->name }}" data-price="{{ $p->priceLabel() }}" {{ $p->code === 'gold' ? 'checked' : '' }}>
                            <span style="flex:1"><b><span>{{ $p->name }}</span><span>{{ $p->priceLabel() }}</span></b><small>{{ implode(' · ', array_slice($p->featureList(), 0, 6)) }}</small></span>
                        </label>
                    @endforeach
                </div>
                <div class="toolbar">
                    <a class="btn btn-success" id="pvWa" target="_blank" rel="noopener">Pesan via WhatsApp</a>
                    <button class="btn btn-primary" type="submit">Pesan via website</button>
                </div>
                <a class="small" id="pvOpen" target="_blank" rel="noopener" style="display:inline-block;margin-top:12px">Buka preview di tab baru</a>
            </form>
        </div>
    </div>
</div>
@endsection

@push('scripts')
<script>
(function () {
  var cards = [].slice.call(document.querySelectorAll('#catalog .tcard')), chips = document.querySelectorAll('.chip');
  var q = document.getElementById('q'), cat = 'all', empty = document.getElementById('emptySearch');
  var grid = document.getElementById('catalog'), moreWrap = document.getElementById('catMoreWrap'), moreBtn = document.getElementById('catMore'), expanded = false;
  // Katalog awal hanya 2 baris; tombol "Lihat selengkapnya" membuka semua desain.
  function cols() { return getComputedStyle(grid).gridTemplateColumns.split(' ').filter(Boolean).length || 2; }
  function apply() {
    var terms = q.value.toLowerCase().trim().split(/\s+/).filter(Boolean), shown = 0, list = [];
    cards.forEach(function (k) {
      var isCustom = k.dataset.cat === '*';
      var okCat = cat === 'all' || k.dataset.cat === cat || isCustom;
      var okQ = terms.every(function (t) { return k.dataset.search.indexOf(t.replace(/^#/, '')) !== -1; });
      var vis = isCustom ? (cat === 'all' && !terms.length) || (terms.length && okQ) : okCat && okQ;
      if (vis) list.push(k); else k.style.display = 'none';
      if (vis && !isCustom) shown++;
    });
    var limit = cols() * 2, hidden = expanded ? 0 : Math.max(0, list.length - limit);
    list.forEach(function (k, i) { k.style.display = (expanded || i < limit) ? '' : 'none'; });
    moreWrap.hidden = list.length <= limit;
    moreBtn.textContent = expanded ? 'Tampilkan lebih sedikit' : 'Lihat selengkapnya';
    empty.hidden = shown > 0;
  }
  moreBtn.addEventListener('click', function () {
    expanded = !expanded; apply();
    if (!expanded) document.getElementById('katalog').scrollIntoView({ behavior: 'smooth' });
  });
  var rz; window.addEventListener('resize', function () { clearTimeout(rz); rz = setTimeout(apply, 150); });
  chips.forEach(function (c) { c.addEventListener('click', function () {
    chips.forEach(function (x) { x.classList.toggle('active', x === c); }); cat = c.dataset.filter; apply();
  }); });
  q.addEventListener('input', apply);
  document.querySelectorAll('.hashtag').forEach(function (h) { h.addEventListener('click', function () { q.value = '#' + h.dataset.tag; apply(); q.focus(); }); });
  apply();

  var m = document.getElementById('preview'), frame = document.getElementById('pvFrame'), form = document.getElementById('pvForm'), current = null;
  var waBase = m.dataset.wa;
  function pkg() { return form.querySelector('input[name=paket]:checked'); }
  function sync() {
    if (!current) return;
    var p = pkg(), url = current.dataset.demo + '?paket=' + (p ? p.value : 'gold');
    frame.src = url; document.getElementById('pvOpen').href = url;
    var msg = 'Halo admin shafwah, saya tertarik dengan desain ' + current.dataset.name + ' paket ' + (p ? p.dataset.name + ' (' + p.dataset.price + ')' : '') + '. Bisa dibantu prosesnya?';
    document.getElementById('pvWa').href = waBase + '?text=' + encodeURIComponent(msg);
  }
  cards.forEach(function (k) { if (k.dataset.cat === '*') return; k.addEventListener('click', function () {
    current = k;
    document.getElementById('pvName').textContent = k.dataset.name;
    document.getElementById('pvDesc').textContent = k.dataset.desc;
    document.getElementById('pvCat').textContent = k.dataset.catLabel;
    document.getElementById('pvTags').textContent = k.dataset.tags;
    form.action = k.dataset.order; sync();
    m.hidden = false; document.body.style.overflow = 'hidden'; fit();
  }); });
  form.addEventListener('change', sync);
  var screen = frame.parentNode;
  function fit() {
    var w = screen.clientWidth, h = screen.clientHeight; if (!w) return;
    var k = w / 390;
    frame.style.height = (h / k) + 'px'; frame.style.transform = 'scale(' + k + ')';
  }
  window.addEventListener('resize', function () { if (!m.hidden) fit(); });
  function close() { m.hidden = true; frame.src = 'about:blank'; document.body.style.overflow = ''; }
  m.addEventListener('click', function (e) { if (e.target === m || e.target.hasAttribute('data-close')) close(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !m.hidden) close(); });
})();
</script>
@endpush
