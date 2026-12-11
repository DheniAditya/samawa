@extends('layouts.site')
@use('App\Models\Order')
@use('App\Support\Fmt')
@section('title', 'Pesanan '.$order->code)
@section('noindex', '1')

@php
    $steps = ['Pesanan', 'DP', 'Isi data', 'Dikerjakan', 'Preview & revisi', 'Pelunasan', 'Tayang'];
    $pos = ['konsultasi' => 0, 'menunggu_dp' => 1, 'pengisian_data' => 2, 'pengerjaan' => 3, 'preview' => 4, 'revisi' => 4, 'menunggu_pelunasan' => 5, 'aktif' => 6, 'selesai' => 7, 'batal' => -1][$order->status] ?? 0;
    $badge = ['aktif' => 'green', 'batal' => 'red', 'selesai' => 'grey', 'menunggu_dp' => 'amber', 'menunggu_pelunasan' => 'amber'][$order->status] ?? '';
    $banks = config('samawa.bank_accounts');
@endphp

@section('content')
<div class="container page">
    <div class="toolbar" style="justify-content:space-between">
        <div>
            <p class="muted small" style="margin:0">Pesanan {{ $order->code }}</p>
            <h1 class="page-title">{{ $order->d('mempelai.wanita.panggilan') ? $order->coupleTitle() : 'Halo, '.$order->customer_name }}</h1>
        </div>
        <span class="badge {{ $badge }}">{{ $order->statusLabel() }}</span>
    </div>
    @if($pos >= 0)
        <ol class="progress">@foreach($steps as $i => $s)<li class="{{ $i < $pos ? 'done' : ($i === $pos ? 'now' : '') }}">{{ $s }}</li>@endforeach</ol>
    @endif
    <p class="small muted">Simpan tautan halaman ini. Siapa pun yang memegang tautan ini bisa mengurus pesananmu.</p>
    @include('partials.flash')

    <div class="layout-2">
        <div>
            {{-- ===== Aksi sesuai status ===== --}}
            @switch($order->status)
                @case('konsultasi')
                    <div class="card">
                        <h3>Permintaan full custom diterima</h3>
                        <p>Tim kami sedang mempelajari referensimu dan akan menghubungi <b>{{ $order->customer_wa }}</b> lewat WhatsApp dengan penawaran harga. Setelah harga disepakati, halaman ini menampilkan nominal DP.</p>
                        <p class="muted small">Brief: {{ $order->custom_brief }}</p>
                        @if($order->custom_refs)<div class="thumbs">@foreach($order->custom_refs as $r)<a class="thumb" href="{{ asset($r) }}" target="_blank"><img src="{{ asset($r) }}" alt="Referensi"></a>@endforeach</div>@endif
                    </div>
                    @break

                @case('menunggu_dp')
                    <div class="card">
                        <h3>Bayar DP minimal {{ Order::rupiah($order->dp_amount) }}</h3>
                        <p>Transfer minimal {{ Order::rupiah($order->dp_amount) }} ({{ config('samawa.dp_percent') }}% dari total). Boleh lebih besar, dan sisa pelunasan akan menyesuaikan. Transfer ke salah satu rekening berikut, lalu unggah bukti transfernya.</p>
                        @foreach($banks as $b)
                            <div class="summary" style="margin-bottom:10px"><dl><dt>{{ $b['bank'] }}</dt><dd>{{ $b['number'] }}</dd><dt>Atas nama</dt><dd>{{ $b['name'] }}</dd></dl></div>
                        @endforeach
                        @include('client._proof', ['type' => 'dp', 'current' => $order->dp_proof])
                    </div>
                    @break

                @case('pengisian_data')
                    <div class="card">
                        <h3>DP diterima, saatnya isi data undangan</h3>
                        <p>Isi nama mempelai, acara, lokasi, foto, rekening amplop digital, dan lagu. Bisa disimpan bertahap, lalu tekan <b>Kirim data</b> jika sudah lengkap.</p>
                        <a class="btn btn-primary" href="{{ route('client.data', $order->token) }}">Isi Data Undangan</a>
                    </div>
                    @break

                @case('pengerjaan')
                    <div class="card">
                        <h3>Undanganmu sedang kami siapkan</h3>
                        <p>Kami kabari lewat WhatsApp saat preview siap. Data masih bisa diubah sementara ini.</p>
                        <div class="toolbar"><a class="btn btn-secondary" href="{{ route('client.data', $order->token) }}">Ubah Data</a><a class="btn btn-ghost" href="{{ $order->previewUrl() }}" target="_blank">Lihat draf</a></div>
                    </div>
                    @break

                @case('preview')
                @case('revisi')
                    <div class="card">
                        <h3>{{ $order->status === 'revisi' ? 'Revisi sedang kami kerjakan' : 'Preview siap dilihat' }}</h3>
                        <p>Buka preview dan cek semua bagian. Ada yang perlu diubah? Ajukan revisi di bawah. Sudah sesuai? Tekan setuju lalu lanjut pelunasan.</p>
                        <div class="toolbar">
                            <a class="btn btn-primary" href="{{ $order->previewUrl() }}" target="_blank">Buka Preview</a>
                            <a class="btn btn-secondary" href="{{ route('client.data', $order->token) }}">Ubah Data Sendiri</a>
                            @if($order->status === 'preview')
                                <form method="post" action="{{ route('client.approve', $order->token) }}" class="inline-form">@csrf<button class="btn btn-success">Setuju, lanjut pelunasan</button></form>
                            @endif
                        </div>
                    </div>
                    @include('client._revision')
                    @break

                @case('menunggu_pelunasan')
                    <div class="card">
                        <h3>Pelunasan {{ Order::rupiah($order->remaining()) }}</h3>
                        <p>Transfer sisa pembayaran, lalu unggah buktinya. Undangan tayang setelah pelunasan kami verifikasi.</p>
                        @foreach($banks as $b)
                            <div class="summary" style="margin-bottom:10px"><dl><dt>{{ $b['bank'] }}</dt><dd>{{ $b['number'] }}</dd><dt>Atas nama</dt><dd>{{ $b['name'] }}</dd></dl></div>
                        @endforeach
                        @include('client._proof', ['type' => 'full', 'current' => $order->full_proof])
                        <p class="small muted" style="margin-top:12px">Belum menulis ulasan? Tulis di bawah untuk potongan {{ config('samawa.discount_review') }}% sebelum transfer.</p>
                        <a class="btn btn-ghost btn-sm" href="{{ $order->previewUrl() }}" target="_blank">Buka Preview</a>
                    </div>
                    @include('client._revision')
                    @break

                @case('aktif')
                    <div class="card">
                        <h3>Undanganmu sudah tayang 🎉</h3>
                        <p>Tayang sampai <b>{{ $order->active_until?->locale('id')->translatedFormat('j F Y') }}</b>.</p>
                        <div class="field"><label>Link undangan</label><input class="input" readonly value="{{ $order->publicUrl() }}" onclick="this.select()"></div>
                        <div class="field" style="margin-top:14px">
                            <label for="guest">Buat link per tamu (nama tampil di cover)</label>
                            <div class="toolbar"><input class="input" id="guest" placeholder="Contoh: Bapak Budi & Keluarga" style="flex:1;min-width:200px"><button type="button" class="btn btn-secondary" id="guestBtn">Salin link</button></div>
                            <input class="input" id="guestOut" readonly style="margin-top:8px" hidden>
                        </div>
                        <div class="toolbar" style="margin-top:16px">
                            <a class="btn btn-primary" href="{{ $order->publicUrl() }}" target="_blank">Buka Undangan</a>
                            @if($order->hasFeature('pdf'))<a class="btn btn-secondary" href="{{ route('invite.print', $order->token) }}" target="_blank">Unduh PDF</a>@endif
                            @if($order->hasFeature('video') && $order->video_url)<a class="btn btn-secondary" href="{{ $order->video_url }}" target="_blank">Versi Video</a>@endif
                            <a class="btn btn-ghost" href="{{ route('client.data', $order->token) }}">Ubah Data</a>
                        </div>
                        @if($order->hasFeature('video') && ! $order->video_url)<p class="small muted" style="margin-top:10px">Versi video sedang kami siapkan.</p>@endif
                    </div>
                    @if($order->hasFeature('rsvp_table'))
                        @php $rsvps = $order->rsvps; @endphp
                        <div class="card">
                            <div class="toolbar" style="justify-content:space-between"><h3 style="margin:0">Rekap RSVP</h3><a class="btn btn-ghost btn-sm" href="{{ route('client.rsvp', $order->token) }}">Unduh CSV</a></div>
                            <p class="muted small" style="margin:8px 0 12px">{{ $rsvps->where('attendance', 'hadir')->count() }} konfirmasi hadir ({{ $rsvps->where('attendance', 'hadir')->sum('guests') }} orang) · {{ $rsvps->where('attendance', 'tidak')->count() }} berhalangan</p>
                            @include('partials.rsvp-table', ['rsvps' => $rsvps])
                        </div>
                    @endif
                    @include('client._revision')
                    @break

                @case('selesai')
                    <div class="card"><h3>Masa tayang sudah berakhir</h3><p>Ingin memperpanjang? Hubungi kami via WhatsApp.</p><a class="btn btn-primary" href="https://wa.me/{{ config('samawa.admin_wa') }}?text={{ rawurlencode('Halo, saya ingin memperpanjang undangan '.$order->code) }}" target="_blank">Hubungi Admin</a></div>
                    @break

                @default
                    <div class="card"><h3>Pesanan dibatalkan</h3><p>Hubungi kami jika ini keliru.</p></div>
            @endswitch

            {{-- ===== Ulasan ===== --}}
            @if(in_array($order->status, ['preview', 'revisi', 'menunggu_pelunasan', 'aktif', 'selesai'], true))
                <div class="card">
                    @if($order->review)
                        <h3>Ulasanmu</h3>
                        <div class="stars" style="color:#F59E0B">{{ str_repeat('★', $order->review->rating) }}</div>
                        <p>{{ $order->review->body }}</p>
                    @else
                        <h3>Tulis ulasan, dapat diskon {{ config('samawa.discount_review') }}%</h3>
                        <p class="muted small">Ceritakan pengalamanmu dengan jujur, minimal {{ config('samawa.review_min_sentences') }} kalimat. Diskon berlaku jika ulasan dikirim sebelum pelunasan.</p>
                        <form method="post" action="{{ route('client.review', $order->token) }}" class="form-grid">
                            @csrf
                            <div class="field"><label>Nama yang ditampilkan</label><input class="input" name="name" value="{{ old('name', $order->customer_name) }}" required maxlength="80"></div>
                            <div class="field"><label>Penilaian</label>
                                <select class="input" name="rating">@for($i = 5; $i >= 1; $i--)<option value="{{ $i }}">{{ str_repeat('★', $i) }} ({{ $i }})</option>@endfor</select>
                            </div>
                            <div class="field"><label>Ulasan</label><textarea class="input" name="body" rows="4" required maxlength="2000">{{ old('body') }}</textarea></div>
                            <button class="btn btn-secondary" type="submit">Kirim Ulasan</button>
                        </form>
                    @endif
                </div>
            @endif

            @if($order->revisions->isNotEmpty())
                <div class="card">
                    <h3>Riwayat revisi</h3>
                    @foreach($order->revisions as $r)
                        <div class="summary" style="margin-bottom:10px">
                            <p class="small" style="margin:0 0 4px"><span class="badge {{ $r->status === 'done' ? 'green' : 'amber' }}">{{ $r->status === 'done' ? 'Selesai' : 'Diproses' }}</span> <span class="tag">{{ $r->kind === 'desain' ? 'Revisi desain' : 'Ganti kalimat' }}</span> <span class="muted">{{ $r->created_at->locale('id')->translatedFormat('j M Y, H.i') }}</span></p>
                            <p style="margin:0">{{ $r->body }}</p>
                            @if($r->admin_reply)<p class="small" style="margin:6px 0 0;color:var(--sec-text)">Admin: {{ $r->admin_reply }}</p>@endif
                        </div>
                    @endforeach
                </div>
            @endif
        </div>

        {{-- ===== Ringkasan ===== --}}
        <aside class="sticky">
            <div class="card">
                @if($order->template)<div class="tcard-img" style="aspect-ratio:3/4;margin-bottom:14px"><img src="{{ asset($order->template->thumb_path) }}" alt=""></div>@endif
                <div class="summary">
                    <dl>
                        <dt>Desain</dt><dd>{{ $order->template?->name ?? 'Full custom' }}</dd>
                        <dt>Paket</dt><dd>{{ $order->package?->name }}</dd>
                        @if($order->price)
                            <dt>Harga</dt><dd>{{ Order::rupiah($order->price) }}</dd>
                            @if($order->extra_fee)<dt>Biaya tambahan</dt><dd>{{ Order::rupiah($order->extra_fee) }}</dd>@endif
                            @if($order->discount_review)<dt>Diskon ulasan</dt><dd>−{{ Order::rupiah($order->discountReviewAmount()) }}</dd>@endif
                            @if($order->discount_asset)<dt>Diskon aset</dt><dd>−{{ Order::rupiah($order->discountAssetAmount()) }}</dd>@endif
                            <dt>Total</dt><dd>{{ Order::rupiah($order->total()) }}</dd>
                            <dt>DP</dt><dd>{{ Order::rupiah($order->dp_amount) }} {!! $order->dp_paid_at ? '<span class="badge green">lunas</span>' : '' !!}</dd>
                            <dt class="total">Sisa</dt><dd class="total">{{ Order::rupiah($order->remaining()) }}</dd>
                        @else
                            <dt>Harga</dt><dd>Menunggu penawaran</dd>
                        @endif
                    </dl>
                </div>
                @if($order->package)
                    <p class="small" style="margin:14px 0 4px"><b>Revisi desain:</b> sisa {{ $order->revisionsLeft() }} dari {{ $order->revisionQuota() }}</p>
                    <p class="small" style="margin:0"><b>Ganti kalimat/ayat:</b> sisa {{ $order->copyRevisionsLeft() }} dari {{ config('samawa.copywriting_limit') }}</p>
                @endif
                <a class="btn btn-ghost btn-block" style="margin-top:16px" href="https://wa.me/{{ config('samawa.admin_wa') }}?text={{ rawurlencode('Halo admin, saya ingin bertanya tentang pesanan '.$order->code) }}" target="_blank" rel="noopener">Tanya Admin via WhatsApp</a>
            </div>
        </aside>
    </div>
</div>
@endsection

@push('scripts')
<script>
(function () {
  var b = document.getElementById('guestBtn'); if (!b) return;
  b.addEventListener('click', function () {
    var name = document.getElementById('guest').value.trim(), out = document.getElementById('guestOut');
    var url = @json($order->publicUrl()) + (name ? '?to=' + encodeURIComponent(name) : '');
    out.hidden = false; out.value = url; out.select();
    if (navigator.clipboard) navigator.clipboard.writeText(url);
    b.textContent = 'Tersalin!'; setTimeout(function () { b.textContent = 'Salin link'; }, 1800);
  });
})();
</script>
@endpush
