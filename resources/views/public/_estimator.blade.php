@use('App\Models\Order')
@use('App\Support\Fmt')
@php $pricing = $pricing ?? \App\Models\Setting::customPricing(); @endphp
@if($pricing['base'] > 0)
    <div class="card estimator" id="estimator" data-base="{{ $pricing['base'] }}" data-rev="{{ $pricing['per_revision'] }}" data-free="{{ $pricing['free_revisions'] }}">
        <p class="kicker" style="margin:0 0 4px">Kalkulator estimasi</p>
        <h3 style="margin:0 0 14px">Perkiraan biaya Full Custom</h3>
        <div class="summary" style="margin-bottom:12px"><dl><dt>Desain custom (semua section)</dt><dd>{{ Order::rupiah($pricing['base']) }}</dd></dl></div>
        @if($pricing['features'])
            <p class="label" style="margin:0 0 8px">Fitur tambahan</p>
            <div class="checks" style="grid-template-columns:1fr;margin-bottom:12px">
                @foreach($pricing['features'] as $f)
                    <label class="check"><input type="checkbox" data-price="{{ $f['price'] }}" value="{{ $f['name'] }}"> <span style="flex:1">{{ $f['name'] }}</span> <span class="small muted">+{{ Order::rupiah($f['price']) }}</span></label>
                @endforeach
            </div>
        @endif
        <div class="field">
            <label for="estRev">Perkiraan jumlah revisi <span class="muted small">({{ $pricing['free_revisions'] }}x gratis{{ $pricing['per_revision'] ? ', selebihnya '.Order::rupiah($pricing['per_revision']).'/revisi' : '' }})</span></label>
            <input class="input" id="estRev" type="number" min="0" max="30" value="{{ $pricing['free_revisions'] }}">
        </div>
        <label class="check" style="margin-top:12px"><input type="checkbox" id="estAsset"> Boleh dijadikan aset katalog (−{{ config('samawa.discount_asset') }}%)</label>
        <div class="est-total"><span>Estimasi</span><b id="estTotal">{{ Order::rupiah($pricing['base']) }}</b></div>
        <p class="small muted" style="margin:6px 0 14px">Harga final dikonfirmasi admin setelah melihat referensimu.</p>
        <a class="btn btn-primary btn-block" id="estWa" target="_blank" rel="noopener" href="{{ Fmt::waLink(config('samawa.admin_wa'), 'Halo admin samawa, saya ingin konsultasi Full Custom.') }}">Konsultasikan estimasi ini</a>
    </div>
    @push('scripts')
    <script>
    (function () {
      var e = document.getElementById('estimator'); if (!e) return;
      var wa = @json(Fmt::waLink(config('samawa.admin_wa'))), pct = {{ config('samawa.discount_asset') }};
      var rp = function (n) { return 'Rp' + Math.round(n).toLocaleString('id-ID'); };
      function calc() {
        var t = +e.dataset.base, picked = [];
        e.querySelectorAll('input[data-price]:checked').forEach(function (c) { t += +c.dataset.price; picked.push(c.value); });
        var rev = Math.max(0, (+document.getElementById('estRev').value || 0) - (+e.dataset.free));
        t += rev * (+e.dataset.rev);
        var asset = document.getElementById('estAsset').checked; if (asset) t = t * (100 - pct) / 100;
        document.getElementById('estTotal').textContent = rp(t);
        var msg = 'Halo admin samawa, saya ingin konsultasi Full Custom.\nFitur: ' + (picked.join(', ') || '-') + '\nPerkiraan revisi: ' + (document.getElementById('estRev').value || 0) + 'x' + (asset ? '\nBoleh dijadikan aset katalog' : '') + '\nEstimasi: ' + rp(t);
        document.getElementById('estWa').href = wa + '?text=' + encodeURIComponent(msg);
      }
      e.addEventListener('input', calc); e.addEventListener('change', calc); calc();
    })();
    </script>
    @endpush
@else
    <div class="card estimator estimator-empty">
        <p class="kicker" style="margin:0 0 4px">Konsultasi gratis</p>
        <h3 style="margin:0 0 8px">Harga mengikuti tingkat kerumitan desain</h3>
        <p class="muted">Kirim contoh atau ceritakan desain impianmu. Admin akan membalas dengan penawaran harga yang jelas sebelum pengerjaan.</p>
        <a class="btn btn-success btn-block" target="_blank" rel="noopener" href="{{ Fmt::waLink(config('samawa.admin_wa'), 'Halo admin samawa, saya ingin konsultasi Full Custom.') }}">Chat admin sekarang</a>
    </div>
@endif
