@extends('layouts.site')
@use('App\Models\Order')
@use('App\Support\Fmt')
@use('Illuminate\Support\Str')
@section('title', ($custom ? 'Full Custom' : 'Pesan').' · '.$jasa['nama'])
@section('merek', $jasa['nama'])
@section('noindex', '1')
@section('nav')
@include('partials.nav-jasa')
@endsection

@php
    $no = 1;
    $gambar = fn ($d) => asset("jasa/$kode/desain/".Str::slug($d).'-kecil.webp');
    $pilihDesain = old('desain', $desain);
    $pilihPaket = old('paket', $paket);
    $pilihHalaman = (array) old('halaman', $halaman);
@endphp

@section('content')
<div class="container page">
    <a href="{{ route('jasa.'.$kode) }}#{{ $custom ? 'full-custom' : 'katalog' }}" class="small back-link">@include('partials.icon-back') Kembali ke {{ $custom ? 'Full Custom' : 'katalog' }}</a>
    <h1 class="page-title" style="margin-top:10px">Pesan website {{ $jasa['sebutan'] }}{{ $custom ? ' Full Custom' : '' }}</h1>

    @include('partials.flash')

    <form method="post" action="{{ route($custom ? 'web.custom.store' : 'web.order.store', $kode) }}" class="layout-2" id="formWeb" data-dp="{{ config('shafwah.dp_percent') }}" @if($custom) enctype="multipart/form-data" @endif>
        @csrf
        <div>
            @if($custom)
                <div class="card">
                    <h3>{{ $no++ }}. Ceritakan website yang Anda inginkan</h3>
                    <div class="form-grid">
                        <div class="field"><label for="brief">Penjelasan</label><textarea class="input" id="brief" name="custom_brief" rows="6" required maxlength="3000" placeholder="Contoh: warna dominan hijau, mirip website www.contoh.com, ada halaman berita">{{ old('custom_brief') }}</textarea></div>
                        <div class="field"><label for="refs">Gambar referensi (opsional)</label>
                            <div class="dropzone"><input id="refs" type="file" name="refs[]" accept="image/*" multiple></div>
                            <span class="hint">Maksimal 5 gambar, masing-masing 5 MB.</span>
                        </div>
                    </div>
                </div>
            @else
                <div class="card">
                    <h3>{{ $no++ }}. Desain dan paket</h3>
                    <div class="field"><label for="desain">Desain</label>
                        <select class="input" id="desain" name="desain">@foreach($jasa['desain'] as $d => $kata)<option value="{{ $d }}" data-gambar="{{ $gambar($d) }}" @selected($pilihDesain === $d)>{{ $d }}</option>@endforeach</select>
                    </div>
                    <div class="pkg-pick" role="radiogroup" aria-label="Paket" style="margin-bottom:0">
                        @foreach($jasa['paket'] as $nama => $p)
                            <label class="pkg-opt">
                                <input type="radio" name="paket" value="{{ $nama }}" data-price="{{ Order::angka($p['harga']) }}" data-tahunan="{{ $p['tahunan'] }}" data-quota="{{ $p['halaman'] ?? '' }}" @checked($pilihPaket === $nama)>
                                <span style="flex:1"><b><span>{{ $nama }}</span><span>{{ $p['harga'] }}</span></b><small>{{ $p['halaman'] ? $p['halaman'].' halaman pilihan' : 'Semua halaman bisa dipilih' }} · {{ $p['revisi'] }}x revisi gratis · {{ empty($jasa['terpisah']) ? $p['tahunan'].' per tahun berikutnya' : 'domain + hosting '.$p['tahunan'].' per tahun' }}</small></span>
                            </label>
                        @endforeach
                    </div>
                    <p class="small" style="margin:12px 0 0"><a href="{{ route('jasa.'.$kode) }}#paket" target="_blank">Lihat isi lengkap tiap paket</a></p>
                </div>
            @endif

            <div class="card">
                <h3>{{ $no++ }}. Halaman website</h3>
                <p class="muted small" id="infoHalaman" aria-live="polite">Centang halaman yang dibutuhkan.</p>
                <div class="checks" id="daftarHalaman">
                    @foreach($jasa['halaman'] as $h)
                        <label class="check" data-khusus="{{ $custom ? '' : implode(',', $jasa['khusus'][$h] ?? []) }}">
                            <input type="checkbox" name="halaman[]" value="{{ $h }}" @checked(in_array($h, $pilihHalaman, true))> {{ $h }}
                            @if(! $custom && isset($jasa['khusus'][$h]))<span class="tag" style="margin-left:auto">{{ implode(', ', $jasa['khusus'][$h]) }}</span>@endif
                        </label>
                    @endforeach
                </div>
            </div>

            <div class="card">
                <h3>{{ $no++ }}. Data pemesan</h3>
                <div class="form-grid two">
                    <div class="field" style="grid-column:1/-1"><label for="org">Nama {{ $jasa['sebutan'] }}</label><input class="input" id="org" name="org_name" value="{{ old('org_name') }}" required maxlength="120" autocomplete="organization"></div>
                    <div class="field"><label for="name">Nama pemesan</label><input class="input" id="name" name="customer_name" value="{{ old('customer_name') }}" required maxlength="80" autocomplete="name"></div>
                    <div class="field"><label for="wa">Nomor WhatsApp</label><input class="input" id="wa" name="customer_wa" value="{{ old('customer_wa') }}" required maxlength="20" inputmode="tel" autocomplete="tel" placeholder="08xxxxxxxxxx"></div>
                    <div class="field" style="grid-column:1/-1"><label for="email">Email (opsional)</label><input class="input" id="email" type="text" inputmode="email" autocomplete="email" name="customer_email" value="{{ old('customer_email') }}" maxlength="120"></div>
                </div>
            </div>
        </div>

        <aside class="sticky">
            <div class="card">
                @unless($custom)<img id="gambarDesain" src="{{ $gambar($pilihDesain) }}" width="560" height="700" alt="" style="width:100%;height:auto;border-radius:12px;border:1px solid var(--line);margin-bottom:14px">@endunless
                <div class="summary"><dl>
                    <dt>Desain</dt><dd id="sumDesain">{{ $custom ? 'Full Custom' : $pilihDesain }}</dd>
                    @if($custom)
                        <dt>Harga</dt><dd>Mulai {{ $jasa['custom'] }}</dd>
                    @else
                        <dt>Paket</dt><dd id="sumPaket">{{ $pilihPaket }}</dd>
                        <dt>Harga</dt><dd id="sumHarga"></dd>
                        @if(! empty($jasa['terpisah']))<dt>Domain + hosting</dt><dd><span id="sumTahunan"></span> per tahun</dd>@endif
                        <dt>DP minimal {{ config('shafwah.dp_percent') }}%</dt><dd id="sumDp"></dd>
                    @endif
                </dl></div>
                <button class="btn btn-primary btn-block" type="submit" style="margin-top:16px">{{ $custom ? 'Kirim permintaan' : 'Buat pesanan' }}</button>
                <p class="small muted" style="margin:10px 0 0">{{ $custom ? 'Konsultasi gratis. Admin menghubungi Anda lewat WhatsApp untuk menyepakati harga.' : (empty($jasa['terpisah']) ? '' : 'Domain dan hosting tahun pertama dibayar bersama pelunasan. ').'Setelah ini Anda mendapat halaman pesanan untuk membayar DP, mengirim data, dan melihat hasilnya.' }}</p>
                <a class="btn btn-ghost btn-block" style="margin-top:14px" id="viaWa" target="_blank" rel="noopener" data-wa="{{ Fmt::waLink(config('shafwah.admin_wa')) }}" data-jasa="website {{ $jasa['sebutan'] }}" href="{{ Fmt::waLink(config('shafwah.admin_wa'), 'Halo admin Shafwah, saya ingin memesan website '.$jasa['sebutan'].($custom ? ' Full Custom.' : '.')) }}">Pesan via WhatsApp saja</a>
            </div>
        </aside>
    </form>
</div>
@endsection

@push('scripts')
<script>
(function () {
  var f = document.getElementById('formWeb'), desain = document.getElementById('desain');
  var info = document.getElementById('infoHalaman'), baris = [].slice.call(document.querySelectorAll('#daftarHalaman .check'));
  var rp = function (n) { return 'Rp' + n.toLocaleString('id-ID'); };
  var isi = function (id, t) { document.getElementById(id).textContent = t; };
  var kotak = function (b) { return b.querySelector('input'); };
  // Sudah ada pilihan (kembali dari validasi)? Jangan ditimpa pilihan otomatis.
  var disentuh = baris.some(function (b) { return kotak(b).checked; });

  function sync() {
    if (!desain) { // Full Custom: bebas
      info.textContent = 'Terpilih ' + baris.filter(function (b) { return kotak(b).checked; }).length + ' halaman.';
      return;
    }
    var p = f.querySelector('input[name=paket]:checked'), kuota = p.dataset.quota ? +p.dataset.quota : Infinity, jumlah = 0;
    baris.forEach(function (b) {
      var i = kotak(b), tutup = b.dataset.khusus && b.dataset.khusus.split(',').indexOf(p.value) < 0;
      b.classList.toggle('disabled', !!tutup);
      i.disabled = !!tutup;
      if (tutup) i.checked = false;
      else if (!disentuh) i.checked = jumlah < Math.min(kuota, 6) || !!b.dataset.khusus;
      if (i.checked && ++jumlah > kuota) { i.checked = false; jumlah--; }
    });
    baris.forEach(function (b) { var i = kotak(b); if (!b.classList.contains('disabled')) i.disabled = !i.checked && jumlah >= kuota; });
    info.textContent = (kuota === Infinity ? 'Paket ' + p.value + ' bebas memilih halaman.' : 'Paket ' + p.value + ' berisi ' + kuota + ' halaman.') + ' Terpilih ' + jumlah + '.';
    var o = desain.selectedOptions[0], harga = +p.dataset.price;
    document.getElementById('gambarDesain').src = o.dataset.gambar;
    isi('sumDesain', o.value); isi('sumPaket', p.value); isi('sumHarga', rp(harga));
    if (document.getElementById('sumTahunan')) isi('sumTahunan', p.dataset.tahunan);
    isi('sumDp', rp(Math.round(harga * f.dataset.dp / 100 / 1000) * 1000));
    var wa = document.getElementById('viaWa');
    wa.href = wa.dataset.wa + '?text=' + encodeURIComponent('Halo admin Shafwah, saya ingin memesan ' + wa.dataset.jasa + ' dengan desain ' + o.value + ', paket ' + p.value + '.');
  }
  f.addEventListener('change', function (e) {
    if (e.target.name === 'halaman[]') disentuh = true;
    sync();
  });
  sync();
})();
</script>
@endpush
