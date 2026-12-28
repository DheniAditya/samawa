{{-- Halaman pesanan klien untuk website sekolah & perusahaan. Undangan memakai client/show. --}}
@extends('layouts.site')
@use('App\Models\Order')
@use('App\Support\Fmt')
@use('Illuminate\Support\Str')
@php
    $kode = $order->service;
    $jasa = $order->jasa();
    $steps = ['Pesanan', 'DP', 'Kirim data', 'Dikerjakan', 'Preview & revisi', 'Pelunasan', 'Tayang'];
    $pos = ['konsultasi' => 0, 'menunggu_dp' => 1, 'pengisian_data' => 2, 'pengerjaan' => 3, 'preview' => 4, 'revisi' => 4, 'menunggu_pelunasan' => 5, 'aktif' => 6, 'selesai' => 7, 'batal' => -1][$order->status] ?? 0;
    $badge = ['aktif' => 'green', 'batal' => 'red', 'selesai' => 'grey', 'menunggu_dp' => 'amber', 'menunggu_pelunasan' => 'amber'][$order->status] ?? '';
    $kuota = $order->revisionsUnlimited() ? null : 'sisa '.$order->revisionsLeft().' dari '.$order->revisionQuota();
@endphp
@section('title', 'Pesanan '.$order->code)
@section('merek', $jasa['nama'])
@section('noindex', '1')
@section('nav')
@include('partials.nav-jasa')
@endsection

@section('content')
<div class="container page">
    <div class="toolbar" style="justify-content:space-between">
        <div>
            <p class="muted small" style="margin:0">Pesanan {{ $order->code }} · {{ $order->serviceLabel() }}</p>
            <h1 class="page-title">{{ $order->title() }}</h1>
        </div>
        <span class="badge {{ $badge }}">{{ $order->statusLabel() }}</span>
    </div>
    @if($pos >= 0)
        <ol class="progress">@foreach($steps as $i => $s)<li class="{{ $i < $pos ? 'done' : ($i === $pos ? 'now' : '') }}">{{ $s }}</li>@endforeach</ol>
    @endif

    @include('partials.flash')

    <div class="layout-2">
        <div>
            @switch($order->status)
                @case('konsultasi')
                    <div class="card">
                        <h3>Permintaan Full Custom diterima</h3>
                        <p>Kami mempelajari kebutuhan Anda dan akan menghubungi <b>{{ $order->customer_wa }}</b> lewat WhatsApp dengan penawaran harga. Setelah harga disepakati, halaman ini menampilkan nominal DP.</p>
                    </div>
                    @break

                @case('menunggu_dp')
                @case('menunggu_pelunasan')
                    @php $dp = $order->status === 'menunggu_dp'; @endphp
                    <div class="card">
                        <h3>{{ $dp ? 'Bayar DP minimal '.Order::rupiah($order->dp_amount) : 'Pelunasan '.Order::rupiah($order->remaining()) }}</h3>
                        <p>Transfer ke rekening berikut, lalu unggah buktinya.</p>
                        @foreach(config('shafwah.bank_accounts') as $b)
                            <div class="summary" style="margin-bottom:10px"><dl><dt>{{ $b['bank'] }}</dt><dd>{{ $b['number'] }}</dd><dt>Atas nama</dt><dd>{{ $b['name'] }}</dd></dl></div>
                        @endforeach
                        @include('client._proof', ['type' => $dp ? 'dp' : 'full', 'current' => $dp ? $order->dp_proof : $order->full_proof])
                        @if(! $dp && $order->site_url)<a class="btn btn-ghost btn-sm" style="margin-top:12px" href="{{ $order->site_url }}" target="_blank" rel="noopener">Buka preview</a>@endif
                    </div>
                    @break

                @case('pengisian_data')
                    <div class="card">
                        <h3>DP diterima, saatnya kirim data {{ $jasa['sebutan'] }}</h3>
                        <p>Isi alamat, kontak, profil, logo, dan foto. Bisa disimpan bertahap, lalu tekan <b>Kirim data</b> jika sudah lengkap.</p>
                        <a class="btn btn-primary" href="{{ route('client.data', $order->token) }}">Isi data</a>
                    </div>
                    @break

                @case('pengerjaan')
                    <div class="card">
                        <h3>Website Anda sedang dikerjakan</h3>
                        <p>Kami kabari lewat WhatsApp saat preview siap. Jika ada data yang tertinggal, Anda masih bisa menambahkannya.</p>
                        <a class="btn btn-secondary" href="{{ route('client.data', $order->token) }}">Lihat atau ubah data</a>
                    </div>
                    @break

                @case('preview')
                @case('revisi')
                    <div class="card">
                        <h3>{{ $order->status === 'revisi' ? 'Revisi sedang kami kerjakan' : 'Preview siap dilihat' }}</h3>
                        <p>Buka preview dan cek semua halaman. Ada yang perlu diubah? Ajukan revisi di bawah. Sudah sesuai? Setujui, lalu lanjut pelunasan.</p>
                        <div class="toolbar">
                            @if($order->site_url)<a class="btn btn-primary" href="{{ $order->site_url }}" target="_blank" rel="noopener">Buka preview</a>@endif
                            @if($order->status === 'preview')
                                <form method="post" action="{{ route('client.approve', $order->token) }}" class="inline-form">@csrf<button class="btn btn-success">Setuju, lanjut pelunasan</button></form>
                            @endif
                        </div>
                    </div>
                    @break

                @case('aktif')
                    <div class="card">
                        <h3>Website Anda sudah tayang</h3>
                        <p>Alamat: <a href="{{ $order->site_url }}" target="_blank" rel="noopener">{{ $order->site_url }}</a><br>Aktif sampai <b>{{ $order->active_until?->locale('id')->translatedFormat('j F Y') }}</b>, bisa diperpanjang setiap tahun.</p>
                        <a class="btn btn-primary" href="{{ $order->site_url }}" target="_blank" rel="noopener">Buka website</a>
                    </div>
                    @break

                @case('selesai')
                    <div class="card"><h3>Masa aktif website sudah berakhir</h3><p>Ingin memperpanjang? Hubungi admin.</p><a class="btn btn-primary" href="{{ Fmt::waLink(config('shafwah.admin_wa'), 'Halo admin Shafwah, saya ingin memperpanjang website pesanan '.$order->code.'.') }}" target="_blank" rel="noopener">Hubungi admin</a></div>
                    @break

                @default
                    <div class="card"><h3>Pesanan dibatalkan</h3><p>Hubungi admin jika ini keliru.</p></div>
            @endswitch

            @if(in_array($order->status, ['preview', 'revisi', 'menunggu_pelunasan', 'aktif'], true))
                <div class="card">
                    <div class="toolbar" style="justify-content:space-between"><h3 style="margin:0">Ajukan revisi</h3>@if($kuota)<span class="tag">{{ $kuota }}</span>@endif</div>
                    @if($order->canRevise())
                        <form method="post" action="{{ route('client.revision', $order->token) }}" class="form-grid" style="margin-top:12px">
                            @csrf
                            <div class="field"><label for="revisi">Apa yang perlu diubah?</label>
                                <textarea class="input" id="revisi" name="body" rows="4" required maxlength="2000"></textarea>
                                @if($kuota)<span class="hint">Tulis semua perubahan sekaligus. Satu kali kirim dihitung satu revisi.</span>@endif
                            </div>
                            <button class="btn btn-secondary" type="submit">Kirim revisi</button>
                        </form>
                    @else
                        <p class="muted small" style="margin:10px 0 0">Kuota revisi sudah habis. Hubungi admin bila masih ada yang perlu diubah.</p>
                    @endif
                </div>
            @endif

            @if($order->revisions->isNotEmpty())
                <div class="card">
                    <h3>Riwayat revisi</h3>
                    @foreach($order->revisions as $r)
                        <div class="summary" style="margin-bottom:10px">
                            <p class="small" style="margin:0 0 4px"><span class="badge {{ $r->status === 'done' ? 'green' : 'amber' }}">{{ $r->status === 'done' ? 'Selesai' : 'Diproses' }}</span> <span class="muted">{{ $r->created_at->locale('id')->translatedFormat('j M Y, H.i') }}</span></p>
                            <p style="margin:0;white-space:pre-line">{{ $r->body }}</p>
                            @if($r->admin_reply)<p class="small" style="margin:6px 0 0;color:var(--sec-text)">Admin: {{ $r->admin_reply }}</p>@endif
                        </div>
                    @endforeach
                </div>
            @endif

            @if(in_array($order->status, ['aktif', 'selesai'], true))
                <div class="card">
                    @if($order->review)
                        <h3>Ulasan Anda</h3>
                        <div class="stars stars-yellow">{{ str_repeat('★', $order->review->rating) }}<span class="off">{{ str_repeat('★', 5 - $order->review->rating) }}</span></div>
                        <p>{{ $order->review->body }}</p>
                    @else
                        <h3>Beri rating dan ulasan</h3>
                        <form method="post" action="{{ route('client.review', $order->token) }}" class="form-grid">
                            @csrf
                            <div class="field"><label for="rvNama">Nama yang ditampilkan</label><input class="input" id="rvNama" name="name" value="{{ old('name', $order->customer_name) }}" required maxlength="80"></div>
                            <div class="field"><label>Penilaian</label>
                                <div class="star-input" role="radiogroup" aria-label="Penilaian">@for($i = 5; $i >= 1; $i--)<input type="radio" id="rate{{ $i }}" name="rating" value="{{ $i }}" @checked((int) old('rating', 5) === $i)><label for="rate{{ $i }}" title="{{ $i }} bintang">★</label>@endfor</div>
                            </div>
                            <div class="field"><label for="rvIsi">Ulasan</label><textarea class="input" id="rvIsi" name="body" rows="4" required maxlength="2000">{{ old('body') }}</textarea></div>
                            <button class="btn btn-secondary" type="submit">Kirim ulasan</button>
                        </form>
                    @endif
                </div>
            @endif

            @if($order->type === 'custom')
                <div class="card">
                    <h3>Permintaan Anda</h3>
                    <p style="white-space:pre-line">{{ $order->custom_brief }}</p>
                    @if($order->custom_refs)<div class="thumbs">@foreach($order->custom_refs as $r)<a class="thumb" href="{{ asset($r) }}" target="_blank"><img src="{{ asset($r) }}" alt="Referensi"></a>@endforeach</div>@endif
                </div>
            @endif
        </div>

        <aside class="sticky">
            <div class="card">
                @if($order->designName())<img src="{{ asset('jasa/'.$kode.'/desain/'.Str::slug($order->designName()).'-kecil.webp') }}" width="560" height="700" alt="" style="width:100%;height:auto;border-radius:12px;border:1px solid var(--line);margin-bottom:14px">@endif
                <div class="summary"><dl>
                    <dt>Desain</dt><dd>{{ $order->designName() ?? 'Full Custom' }}</dd>
                    @if($order->packageName())<dt>Paket</dt><dd>{{ $order->packageName() }}</dd>@endif
                    @if($order->price)
                        <dt>Harga</dt><dd>{{ Order::rupiah($order->price) }}</dd>
                        @if($order->extra_fee)<dt>{{ $order->labelBiayaTambahan() }}</dt><dd>{{ Order::rupiah($order->extra_fee) }}</dd><dt>Total</dt><dd>{{ Order::rupiah($order->total()) }}</dd>@endif
                        <dt>DP</dt><dd>{{ Order::rupiah($order->dp_amount) }} @if($order->dp_paid_at)<span class="badge green">lunas</span>@endif</dd>
                        <dt class="total">Sisa</dt><dd class="total">{{ Order::rupiah($order->remaining()) }}</dd>
                    @else
                        <dt>Harga</dt><dd>Menunggu penawaran</dd>
                    @endif
                </dl></div>
                <p class="small" style="margin:14px 0 0"><b>Halaman:</b> {{ implode(', ', $order->d('halaman', [])) }}</p>
                @if($kuota)<p class="small" style="margin:6px 0 0"><b>Revisi:</b> {{ $kuota }}</p>@endif
                <a class="btn btn-ghost btn-block" style="margin-top:16px" href="{{ Fmt::waLink(config('shafwah.admin_wa'), 'Halo admin Shafwah, saya ingin bertanya tentang pesanan '.$order->code.'.') }}" target="_blank" rel="noopener">Tanya admin via WhatsApp</a>
            </div>
        </aside>
    </div>
</div>
@endsection
