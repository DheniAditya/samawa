@extends('layouts.site')
@section('title', 'Full Custom · '.config('samawa.brand'))

@section('content')
<div class="container page">
    <h1 class="page-title">Full Custom</h1>
    <p class="muted">Kirim contoh, sketsa, atau poster yang kamu suka. Kami hitung biayanya per revisi dan fitur, lalu menghubungimu lewat WhatsApp dengan penawaran harga.</p>
    @include('partials.flash')
    <div class="layout-2">
    <form method="post" action="{{ route('custom.store') }}" enctype="multipart/form-data" class="card">
        @csrf
        <div class="form-grid two">
            <div class="field"><label for="n">Nama</label><input class="input" id="n" name="customer_name" value="{{ old('customer_name') }}" required maxlength="80"></div>
            <div class="field"><label for="w">Nomor WhatsApp</label><input class="input" id="w" name="customer_wa" value="{{ old('customer_wa') }}" required maxlength="20" inputmode="tel"></div>
            <div class="field" style="grid-column:1/-1"><label for="e">Email (opsional)</label><input class="input" id="e" type="email" name="customer_email" value="{{ old('customer_email') }}"></div>
            <div class="field" style="grid-column:1/-1">
                <label for="p">Fitur yang diinginkan (setara paket)</label>
                <select class="input" id="p" name="package">
                    @foreach($packages as $p)<option value="{{ $p->code }}" {{ old('package', 'gold') === $p->code ? 'selected' : '' }}>{{ $p->name }} — {{ implode(', ', array_slice($p->featureList(), 0, 4)) }}</option>@endforeach
                </select>
                <span class="hint">Harga akhir disesuaikan dengan tingkat kerumitan desain.</span>
            </div>
            <div class="field" style="grid-column:1/-1"><label for="b">Ceritakan desain impianmu</label><textarea class="input" id="b" name="custom_brief" rows="5" required maxlength="3000" placeholder="Warna, suasana, tema dekorasi, elemen yang wajib ada, tanggal acara...">{{ old('custom_brief') }}</textarea></div>
            <div class="field" style="grid-column:1/-1">
                <label for="r">Contoh / referensi (gambar, maks 5 file, 5 MB per file)</label>
                <div class="dropzone"><input id="r" type="file" name="refs[]" accept="image/*" multiple></div>
            </div>
            <label class="check" style="grid-column:1/-1;align-items:flex-start">
                <input type="checkbox" name="asset_ok" value="1" {{ old('asset_ok') ? 'checked' : '' }} style="margin-top:4px">
                <span><b>Boleh dijadikan aset katalog</b> — dapat potongan {{ config('samawa.discount_asset') }}% di akhir. Data pribadi dan foto kalian tidak ikut dipakai.</span>
            </label>
        </div>
        <button class="btn btn-primary" type="submit" style="margin-top:20px">Kirim Permintaan</button>
    </form>
    <aside class="sticky">@include('public._estimator')</aside>
    </div>
</div>
@endsection
