@extends('layouts.admin')
@use('App\Models\Order')
@use('App\Support\Fmt')
@section('title', $order->code)

@php
    $act = fn ($a, $label, $cls = 'btn-primary', $confirm = null) => '<form method="post" action="'.route('admin.orders.action', $order).'" class="inline-form"'.($confirm ? ' onsubmit="return confirm(\''.e($confirm).'\')"' : '').'>'.csrf_field().'<input type="hidden" name="act" value="'.$a.'"><button class="btn '.$cls.' btn-sm">'.e($label).'</button></form>';
    $waText = 'Halo '.$order->customer_name.', berikut halaman pesanan undangan '.$order->code.': '.$order->clientUrl();
@endphp

@section('content')
<div class="main-head">
    <div>
        <p class="muted small" style="margin:0"><a href="{{ url()->previous() }}">&larr; Kembali</a> · {{ $order->code }} · dibuat {{ $order->created_at->locale('id')->translatedFormat('j M Y H.i') }}</p>
        <h1>{{ $order->d('mempelai.wanita.panggilan') ? $order->coupleTitle() : $order->customer_name }}</h1>
        <div class="toolbar" style="margin-top:6px">@include('admin._status')</div>
    </div>
    <div class="toolbar">
        @if($order->template)<a class="btn btn-ghost btn-sm" href="{{ $order->previewUrl() }}" target="_blank">Preview</a>@endif
        @if($order->isLive())<a class="btn btn-ghost btn-sm" href="{{ $order->publicUrl() }}" target="_blank">Buka undangan</a>@endif
        <a class="btn btn-ghost btn-sm" href="{{ $order->clientUrl() }}" target="_blank">Halaman klien</a>
        <a class="btn btn-secondary btn-sm" href="{{ Fmt::waLink($order->customer_wa, $waText) }}" target="_blank">Kirim link ke klien (WA)</a>
        <a class="btn btn-primary btn-sm" href="{{ route('admin.orders.data', $order) }}">Edit data undangan</a>
    </div>
</div>

<div class="layout-2">
<div>
    {{-- Langkah berikutnya --}}
    <div class="card">
        <h3>Langkah berikutnya</h3>
        @switch($order->status)
            @case('konsultasi')
                <p>Hubungi klien, sepakati harga, lalu isi <b>Harga</b> (dan desain jika sudah ada) di Rincian. Setelah itu kirim penawaran.</p>
                <div class="toolbar">{!! $act('quote', 'Kirim penawaran (minta DP)') !!}{!! $act('verify_dp', 'DP sudah diterima', 'btn-secondary') !!}</div>
                @break
            @case('menunggu_dp')
                @if($order->dp_proof)
                    <p>Klien mengunggah bukti DP (minimal {{ Order::rupiah($order->dp_amount) }}). Cek mutasi rekening, isi nominal yang benar-benar diterima, lalu verifikasi.</p>
                    <a href="{{ asset($order->dp_proof) }}" target="_blank"><img src="{{ asset($order->dp_proof) }}" alt="Bukti DP" style="max-height:220px;border-radius:10px;border:1px solid var(--line);margin-bottom:12px"></a>
                @else
                    <p>Menunggu klien membayar DP minimal {{ Order::rupiah($order->dp_amount) }}.</p>
                @endif
                <form method="post" action="{{ route('admin.orders.action', $order) }}" class="toolbar" style="align-items:flex-end">
                    @csrf<input type="hidden" name="act" value="verify_dp">
                    <div class="field" style="margin:0"><label>DP diterima</label><input class="input" type="number" name="dp_received" value="{{ $order->dp_amount }}" min="{{ $order->dp_amount }}" step="1000" style="max-width:160px"></div>
                    <button class="btn btn-primary btn-sm">Verifikasi DP</button>
                </form>
                @break
            @case('pengisian_data')
                <p>Klien sedang mengisi data. Kamu juga bisa mengisinya lewat tombol <b>Edit data undangan</b>.</p>
                <div class="toolbar">{!! $act('start', 'Data lengkap, mulai kerjakan', 'btn-secondary') !!}{!! $act('preview', 'Preview siap') !!}</div>
                @break
            @case('pengerjaan')
                <p>Rapikan data undangan, cek preview, lalu tandai preview siap agar klien bisa mereview.</p>
                <div class="toolbar">{!! $act('preview', 'Preview siap') !!}</div>
                @break
            @case('revisi')
                <p>Ada permintaan revisi. Kerjakan, lalu tandai selesai di daftar revisi (status kembali ke preview otomatis).</p>
                <div class="toolbar">{!! $act('preview', 'Semua revisi selesai, kembali ke preview', 'btn-secondary') !!}</div>
                @break
            @case('preview')
                <p>Menunggu klien menyetujui preview atau mengajukan revisi.</p>
                <div class="toolbar">{!! $act('verify_full', 'Pelunasan diterima & tayangkan', 'btn-secondary') !!}</div>
                @break
            @case('menunggu_pelunasan')
                @if($order->full_proof)
                    <p>Klien mengunggah bukti pelunasan {{ Order::rupiah($order->remaining()) }}.</p>
                    <a href="{{ asset($order->full_proof) }}" target="_blank"><img src="{{ asset($order->full_proof) }}" alt="Bukti pelunasan" style="max-height:220px;border-radius:10px;border:1px solid var(--line);margin-bottom:12px"></a>
                @else
                    <p>Menunggu pelunasan {{ Order::rupiah($order->remaining()) }}.</p>
                @endif
                <div class="toolbar">{!! $act('verify_full', 'Verifikasi pelunasan & tayangkan') !!}</div>
                @break
            @case('aktif')
                <p>Tayang di <a href="{{ $order->publicUrl() }}" target="_blank">{{ $order->publicUrl() }}</a> sampai <b>{{ $order->active_until?->locale('id')->translatedFormat('j F Y') }}</b>.</p>
                <form method="post" action="{{ route('admin.orders.action', $order) }}" class="toolbar">@csrf<input type="hidden" name="act" value="extend">
                    <input class="input" type="number" name="days" value="30" min="1" style="width:100px"><button class="btn btn-secondary btn-sm">Perpanjang (hari)</button>
                </form>
                <div class="toolbar" style="margin-top:10px">{!! $act('finish', 'Akhiri sekarang', 'btn-ghost', 'Pindahkan undangan ke history? Undangan tidak bisa dibuka tamu.') !!}</div>
                @break
            @case('selesai')
            @case('batal')
                <p>Pesanan ada di history.</p>
                <div class="toolbar">{!! $act('reopen', 'Buka kembali', 'btn-secondary') !!}
                    @if($order->status === 'selesai')
                        <form method="post" action="{{ route('admin.orders.action', $order) }}" class="inline-form">@csrf<input type="hidden" name="act" value="extend"><input type="hidden" name="days" value="30"><button class="btn btn-ghost btn-sm">Perpanjang 30 hari</button></form>
                    @endif
                </div>
                @break
        @endswitch
        <div class="toolbar" style="margin-top:14px">
            @unless(in_array($order->status, ['batal', 'selesai', 'aktif'], true)){!! $act('cancel', 'Batalkan pesanan', 'btn-ghost', 'Batalkan pesanan ini?') !!}@endunless
            <form method="post" action="{{ route('admin.orders.destroy', $order) }}" class="inline-form" onsubmit="return confirm('Hapus pesanan {{ $order->code }} permanen? Foto, RSVP, ucapan, dan ulasannya ikut terhapus{{ $order->status === 'aktif' ? ', dan link undangannya langsung mati' : '' }}.')">@csrf<button class="btn btn-danger btn-sm">Hapus permanen</button></form>
        </div>
    </div>

    {{-- Revisi --}}
    <div class="card">
        <h3>Revisi <span class="muted small">desain {{ $order->revisions_used }}/{{ $order->revisionQuota() }} · kalimat {{ $order->copy_revisions_used }}/{{ config('samawa.copywriting_limit') }}</span></h3>
        @forelse($order->revisions as $r)
            <div class="summary" style="margin-bottom:10px">
                <p class="small" style="margin:0 0 6px"><span class="badge {{ $r->status === 'done' ? 'green' : 'amber' }}">{{ $r->status === 'done' ? 'Selesai' : 'Terbuka' }}</span> <span class="tag">{{ $r->kind }}</span> <span class="muted">{{ $r->created_at->locale('id')->translatedFormat('j M Y H.i') }}</span></p>
                <p style="margin:0;white-space:pre-line">{{ $r->body }}</p>
                @if($r->status === 'open')
                    <form method="post" action="{{ route('admin.revisions.done', $r) }}" class="toolbar" style="margin-top:10px">@csrf
                        <input class="input" name="admin_reply" placeholder="Catatan untuk klien (opsional)" style="flex:1;min-width:180px"><button class="btn btn-success btn-sm">Tandai selesai</button>
                    </form>
                @elseif($r->admin_reply)
                    <p class="small" style="margin:6px 0 0;color:var(--sec-text)">Balasan: {{ $r->admin_reply }}</p>
                @endif
            </div>
        @empty
            <p class="muted small">Belum ada permintaan revisi.</p>
        @endforelse
    </div>

    @if($order->type === 'custom')
        <div class="card">
            <h3>Brief full custom</h3>
            <p style="white-space:pre-line">{{ $order->custom_brief }}</p>
            <p class="small">Boleh jadi aset: <b>{{ $order->discount_asset ? 'Ya (diskon '.config('samawa.discount_asset').'%)' : 'Tidak' }}</b></p>
            @if($order->custom_refs)<div class="thumbs">@foreach($order->custom_refs as $r)<a class="thumb" href="{{ asset($r) }}" target="_blank"><img src="{{ asset($r) }}" alt=""></a>@endforeach</div>@endif
        </div>
    @endif

    @if($order->hasFeature('rsvp_table') || $order->rsvps->isNotEmpty())
        <div class="card">
            <div class="toolbar" style="justify-content:space-between"><h3 style="margin:0">RSVP ({{ $order->rsvps->count() }})</h3><a class="btn btn-ghost btn-sm" href="{{ route('admin.orders.rsvp', $order) }}">Unduh CSV</a></div>
            <div style="margin-top:12px">@include('partials.rsvp-table', ['rsvps' => $order->rsvps])</div>
        </div>
    @endif

    <div class="card">
        <h3>Ucapan & doa ({{ $wishes->count() }})</h3>
        @forelse($wishes as $w)
            <div class="toolbar" style="justify-content:space-between;border-bottom:1px solid var(--line);padding:8px 0">
                <div><b class="small">{{ $w->name }}</b><p class="small" style="margin:0">{{ $w->message }}</p></div>
                <form method="post" action="{{ route('admin.wishes.delete', $w) }}" onsubmit="return confirm('Hapus ucapan ini?')">@csrf<button class="btn btn-ghost btn-sm">Hapus</button></form>
            </div>
        @empty
            <p class="muted small">Belum ada ucapan.</p>
        @endforelse
    </div>

    @if($order->review)
        <div class="card">
            <h3>Ulasan klien</h3>
            <div class="stars" style="color:#F59E0B">{{ str_repeat('★', $order->review->rating) }}</div>
            <p>{{ $order->review->body }}</p>
            <form method="post" action="{{ route('admin.reviews.toggle', $order->review) }}">@csrf<button class="btn btn-ghost btn-sm">{{ $order->review->is_published ? 'Sembunyikan dari situs' : 'Tampilkan di situs' }}</button></form>
        </div>
    @endif
</div>

{{-- Rincian pesanan --}}
<aside class="sticky">
    <form method="post" action="{{ route('admin.orders.update', $order) }}" class="card form-grid">
        @csrf
        <h3 style="margin:0">Rincian pesanan</h3>
        <div class="summary"><dl>
            <dt>Subtotal</dt><dd>{{ Order::rupiah($order->subtotal()) }}</dd>
            @if($order->discount_review)<dt>Diskon ulasan</dt><dd>−{{ Order::rupiah($order->discountReviewAmount()) }}</dd>@endif
            @if($order->discount_asset)<dt>Diskon aset</dt><dd>−{{ Order::rupiah($order->discountAssetAmount()) }}</dd>@endif
            <dt>Total</dt><dd>{{ Order::rupiah($order->total()) }}</dd>
            <dt>DP</dt><dd>{{ Order::rupiah($order->dp_amount) }} {!! $order->dp_paid_at ? '<span class="badge green">✓</span>' : '' !!}</dd>
            <dt class="total">Sisa</dt><dd class="total">{{ Order::rupiah($order->remaining()) }}</dd>
        </dl></div>
        <div class="field"><label>Nama klien</label><input class="input" name="customer_name" value="{{ $order->customer_name }}" required></div>
        <div class="field"><label>WhatsApp</label><input class="input" name="customer_wa" value="{{ $order->customer_wa }}" required></div>
        <div class="field"><label>Email</label><input class="input" name="customer_email" value="{{ $order->customer_email }}"></div>
        <div class="field"><label>Desain</label>
            <select class="input" name="template_id"><option value="">— belum dipilih —</option>@foreach($templates as $t)<option value="{{ $t->id }}" @selected($order->template_id === $t->id)>{{ $t->name }}</option>@endforeach</select>
        </div>
        <div class="field"><label>Paket</label>
            <select class="input" name="package_id">@foreach($packages as $p)<option value="{{ $p->id }}" @selected($order->package_id === $p->id)>{{ $p->name }} ({{ $p->priceLabel() }})</option>@endforeach</select>
        </div>
        <div class="form-grid two">
            <div class="field"><label>Harga</label><input class="input" type="number" name="price" value="{{ $order->price }}" min="0" step="1000"></div>
            <div class="field"><label>Biaya tambahan</label><input class="input" type="number" name="extra_fee" value="{{ $order->extra_fee }}" min="0" step="1000"></div>
        </div>
        <div class="field"><label>Nominal DP</label><input class="input" type="number" name="dp_amount" value="{{ $order->dp_amount }}" min="0" step="1000"></div>
        <label class="check"><input type="checkbox" name="discount_review" value="1" @checked($order->discount_review)> Diskon ulasan {{ config('samawa.discount_review') }}%</label>
        <label class="check"><input type="checkbox" name="discount_asset" value="1" @checked($order->discount_asset)> Diskon aset {{ config('samawa.discount_asset') }}%</label>
        <div class="field"><label>Section ({{ $order->package?->effectiveQuota() }} kuota)</label>
            <div class="checks" style="grid-template-columns:1fr">
                @foreach(config('samawa.sections') as $k => $s)
                    <label class="check {{ $s['required'] ? 'locked' : '' }}" style="padding:7px 10px"><input type="checkbox" name="sections[]" value="{{ $k }}" @checked(in_array($k, $order->sectionKeys(), true)) {{ $s['required'] ? 'disabled' : '' }}> {{ $s['label'] }}</label>
                @endforeach
            </div>
        </div>
        @if($order->status === 'aktif' || $order->active_until)
            <div class="field"><label>Tayang sampai</label><input class="input" type="date" name="active_until" value="{{ $order->active_until?->format('Y-m-d') }}"></div>
        @endif
        @if($order->hasFeature('video'))
            <div class="field"><label>Link versi video</label><input class="input" name="video_url" value="{{ $order->video_url }}" placeholder="https://drive.google.com/..."></div>
        @endif
        <div class="field"><label>Catatan admin</label><textarea class="input" name="admin_notes" rows="3">{{ $order->admin_notes }}</textarea></div>
        <button class="btn btn-primary btn-block">Simpan rincian</button>
    </form>
</aside>
</div>
@endsection
