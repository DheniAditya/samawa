@extends('layouts.site')
@section('title', 'Pesan '.$template->name.' · '.config('samawa.brand'))
@section('noindex', '1')

@push('head')<link rel="stylesheet" href="{{ $template->googleFontsUrl() }}">@endpush

@section('content')
<div class="container page">
    <a href="{{ url('/') }}#katalog" class="small">&larr; Kembali ke katalog</a>
    <h1 class="page-title" style="margin-top:10px">Pesan desain {{ $template->name }}</h1>
    
    @include('partials.flash')

    <form method="post" action="{{ route('order.store', $template) }}" class="layout-2" id="orderForm" data-dp="{{ config('samawa.dp_percent') }}">
        @csrf
        <div>
            <div class="card">
                <h3>1. Paket</h3>
                <div class="pkg-pick" style="margin:0">
                    @foreach($packages as $p)
                        <label class="pkg-opt">
                            <input type="radio" name="package" value="{{ $p->code }}" data-price="{{ $p->price }}" data-quota="{{ $p->effectiveQuota() }}" data-rsvp="{{ $p->has('rsvp') ? 1 : 0 }}" data-name="{{ $p->name }}" {{ old('package', $selected) === $p->code ? 'checked' : '' }}>
                            <span style="flex:1"><b><span>{{ $p->name }}</span><span>{{ $p->priceLabel() }}</span></b><small>{{ implode(' · ', $p->featureList()) }}</small></span>
                        </label>
                    @endforeach
                </div>
            </div>

            <div class="card">
                <h3>2. Section undangan</h3>
                <p class="muted small" id="quotaText"></p>
                <div class="checks" id="sectionChecks">
                    @foreach(config('samawa.sections') as $key => $s)
                        <label class="check {{ $s['required'] ? 'locked' : '' }}" data-key="{{ $key }}" data-feature="{{ $s['feature'] ?? '' }}">
                            <input type="checkbox" name="sections[]" value="{{ $key }}" {{ $s['required'] ? 'checked disabled' : '' }} {{ in_array($key, old('sections', []), true) ? 'checked' : '' }}>
                            {{ $s['label'] }} @if($s['required'])<span class="tag" style="margin-left:auto">wajib</span>@endif
                        </label>
                    @endforeach
                </div>
            </div>

            <div class="card">
                <h3>3. Kontak pemesan</h3>
                <div class="form-grid two">
                    <div class="field"><label for="name">Nama</label><input class="input" id="name" name="customer_name" value="{{ old('customer_name') }}" required maxlength="80"></div>
                    <div class="field"><label for="wa">Nomor WhatsApp</label><input class="input" id="wa" name="customer_wa" value="{{ old('customer_wa') }}" required maxlength="20" inputmode="tel" placeholder="08xxxxxxxxxx"></div>
                    <div class="field" style="grid-column:1/-1"><label for="email">Email (opsional)</label><input class="input" id="email" type="text" inputmode="email" autocomplete="email" name="customer_email" value="{{ old('customer_email') }}" maxlength="120" placeholder="Boleh dikosongkan"></div>
                </div>
            </div>
        </div>

        <aside class="sticky">
            <div class="card">
                <div style="margin-bottom:14px">@include('partials.tthumb', ['t' => $template])</div>
                <div class="summary">
                    <dl>
                        <dt>Desain</dt><dd>{{ $template->name }}</dd>
                        <dt>Paket</dt><dd id="sumPkg">-</dd>
                        <dt>Harga</dt><dd id="sumPrice">-</dd>
                        <dt>DP minimal {{ config('samawa.dp_percent') }}%</dt><dd id="sumDp">-</dd>
                    </dl>
                </div>
<<<<<<< HEAD
                <label class="check" style="margin:14px 0;border:0;padding:0;background:none;align-items:flex-start">
                    <input type="checkbox" required style="margin-top:4px"> <span class="small">Saya telah membaca dan memahami rincian paket undangan digital yang saya pilih</span>
                </label>
=======
                <p class="small muted" style="margin:14px 0">Revisi desain mengikuti kuota paket yang dipilih.</p>
>>>>>>> 8cb7006b4dd39b9212816f1b1b0d1fb6aed6e6da
                <button class="btn btn-primary btn-block" type="submit">Buat Pesanan</button>
                <p class="small muted" style="margin:10px 0 0">Setelah pesanan dibuat, kamu mendapat tautan pribadi untuk tahap selanjutnya.</p>
            </div>
        </aside>
    </form>
</div>
@endsection

@push('scripts')
<script>
(function () {
  var form = document.getElementById('orderForm'), dpPct = +form.dataset.dp;
  var rp = function (n) { return 'Rp' + n.toLocaleString('id-ID'); };
  function sync() {
    var p = form.querySelector('input[name=package]:checked'); if (!p) return;
    var quota = +p.dataset.quota, rsvp = p.dataset.rsvp === '1';
    var boxes = [].slice.call(form.querySelectorAll('#sectionChecks .check'));
    boxes.forEach(function (b) {
      var inp = b.querySelector('input'), feat = b.dataset.feature;
      var unavailable = feat === 'rsvp' && !rsvp;
      b.classList.toggle('disabled', unavailable);
      if (unavailable) { inp.checked = false; inp.disabled = true; }
      else if (!b.classList.contains('locked')) inp.disabled = false;
    });
    var chosen = boxes.filter(function (b) { return b.querySelector('input').checked; }).length;
    if (!form.dataset.touched) { // isi otomatis sesuai kuota
      boxes.forEach(function (b) { var i = b.querySelector('input'); if (!i.disabled && !b.classList.contains('locked')) i.checked = false; });
      chosen = boxes.filter(function (b) { return b.querySelector('input').checked; }).length;
      boxes.forEach(function (b) { var i = b.querySelector('input'); if (!i.disabled && !i.checked && chosen < quota) { i.checked = true; chosen++; } });
    }
    boxes.forEach(function (b) { var i = b.querySelector('input'); if (!i.checked && !b.classList.contains('locked') && !b.classList.contains('disabled')) i.disabled = chosen >= quota; });
    document.getElementById('quotaText').textContent = 'Kuota paket ' + p.dataset.name + ': ' + quota + ' section. Terpilih ' + chosen + '.';
    document.getElementById('sumPkg').textContent = p.dataset.name;
    document.getElementById('sumPrice').textContent = rp(+p.dataset.price);
    document.getElementById('sumDp').textContent = rp(Math.round(+p.dataset.price * dpPct / 100 / 1000) * 1000);
  }
  form.addEventListener('change', function (e) { if (e.target.name === 'sections[]') form.dataset.touched = 1; if (e.target.name === 'package') form.dataset.touched = ''; sync(); });
  sync();
})();
</script>
@endpush
