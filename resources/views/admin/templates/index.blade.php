@extends('layouts.admin')
@section('title', 'Template')
@section('content')
<div class="main-head">
    <h1>Template desain</h1>
    <a class="btn btn-primary" href="{{ route('admin.templates.create') }}">+ Add template</a>
</div>
<p class="muted small">Tombol <b>Buat</b> dipakai untuk pesanan yang masuk lewat chat: pilih paket, isi nama klien, lalu langsung isi data undangannya.</p>
<div class="tgrid">
    @foreach($templates as $t)
        <div class="tadmin">
            <div class="tcard-img" style="position:relative"><img src="{{ asset($t->thumb_path) }}" alt="" loading="lazy">
                @unless($t->is_active)<span class="badge grey" style="position:absolute;top:8px;left:8px">nonaktif</span>@endunless
            </div>
            <div class="tadmin-body">
                <div class="toolbar" style="justify-content:space-between"><b>{{ $t->name }}</b><span class="tag">{{ $t->category }}</span></div>
                <span class="small muted">No. {{ $t->sort }} · {{ $t->active_count }} undangan tayang @if($t->orn_path)· <span class="tag">ornamen hidup</span>@endif</span>
                @if($t->tagList())<span class="small" style="color:var(--sec-text)">{{ collect($t->tagList())->map(fn ($x) => '#'.$x)->implode(' ') }}</span>@endif
                <div class="tadmin-actions">
                    <a class="btn btn-ghost btn-sm" href="{{ route('template.demo', $t) }}" target="_blank">Demo</a>
                    <a class="btn btn-secondary btn-sm" href="{{ route('admin.templates.edit', $t) }}">Edit tema</a>
                    <button type="button" class="btn btn-primary btn-sm" data-buat="{{ route('admin.templates.order', $t) }}" data-name="{{ $t->name }}">Buat</button>
                    <form method="post" action="{{ route('admin.templates.destroy', $t) }}" class="inline-form" onsubmit="return confirm('Hapus template {{ $t->name }}? File desainnya ikut terhapus.')">@csrf<button class="btn btn-ghost btn-sm">Hapus</button></form>
                </div>
            </div>
        </div>
    @endforeach
</div>

<div class="modal" id="buat" hidden>
    <form method="post" class="card form-grid" style="width:min(440px,100%)" id="buatForm">
        @csrf
        <h3 style="margin:0">Buat undangan <span id="buatName"></span></h3>
        <div class="field"><label>Paket</label><select class="input" name="package">@foreach($packages as $p)<option value="{{ $p->code }}" @selected($p->code === 'gold')>{{ $p->name }} ({{ $p->priceLabel() }})</option>@endforeach</select></div>
        <div class="field"><label>Nama klien</label><input class="input" name="customer_name" required></div>
        <div class="field"><label>WhatsApp klien</label><input class="input" name="customer_wa" required></div>
        <label class="check"><input type="checkbox" name="dp_paid" value="1" checked> DP sudah dibayar</label>
        <div class="toolbar"><button class="btn btn-primary">Buat & isi data</button><button type="button" class="btn btn-ghost" data-close>Batal</button></div>
    </form>
</div>
@endsection
@push('scripts')
<script>
document.querySelectorAll('[data-buat]').forEach(function (b) { b.addEventListener('click', function () {
  var m = document.getElementById('buat'); document.getElementById('buatForm').action = b.dataset.buat;
  document.getElementById('buatName').textContent = b.dataset.name; m.hidden = false;
}); });
document.getElementById('buat').addEventListener('click', function (e) { if (e.target === this || e.target.hasAttribute('data-close')) this.hidden = true; });
</script>
@endpush
