@use('App\Support\Fmt')
@php
    $s = $order->sectionKeys();
    $has = fn ($k) => in_array($k, $s, true);
    $d = fn ($k, $def = '') => old('data.'.$k, data_get($order->data ?? [], $k, $def));
    $acara = old('data.acara', $order->d('acara', []));
    $story = old('data.story', $order->d('story', []));
    $rek = old('data.gift.rekening', $order->d('gift.rekening', []));
    $isAdmin = $isAdmin ?? false;
    $couple = $order->template?->couple(); // desain berlatar foto mempelai
@endphp

<form method="post" action="{{ $action }}" enctype="multipart/form-data" id="dataForm">
    @csrf
    <div class="card">
        <div class="sec-block">
            <h3>Link undangan</h3>
            <div class="field">
                <label for="slug">{{ url('/') }}/<b>…</b></label>
                <input class="input" id="slug" name="slug" value="{{ old('slug', $order->slug) }}" placeholder="contoh: anindya-raka" pattern="[a-z0-9]+(-[a-z0-9]+)*" maxlength="60">
                <span class="hint">Huruf kecil, angka, dan tanda strip. Kosongkan agar dibuat otomatis dari nama panggilan.</span>
            </div>
        </div>

        <div class="sec-block">
            <h3>Cover</h3>
            <div class="field"><label>Judul kecil di cover</label><input class="input" name="data[cover][judul]" value="{{ $d('cover.judul', 'The Wedding of') }}" maxlength="60"></div>
            @if($couple && $couple['kind'] === 'joint')
                <div class="field" style="margin-top:14px">
                    <label>Foto berdua untuk cover</label>
                    @if($foto = $order->d('cover.foto'))
                        <div class="thumbs"><div class="thumb"><img src="{{ Fmt::img($foto) }}" alt=""><label><input type="checkbox" name="remove_photo_cover" value="1"> hapus</label></div></div>
                    @endif
                    <input type="file" name="photo_cover" accept="image/*">
                    <span class="hint">Foto tegak (potret) paling pas. Foto ini memenuhi layar cover dan menjadi latar beberapa bagian undangan.</span>
                    @include('partials.data-fokus', ['who' => 'bersama'])
                </div>
            @elseif($couple)
                <p class="hint" style="margin:10px 0 0">Cover desain ini memakai foto mempelai wanita dan pria di bawah. Foto tegak (potret) dengan ruang di atas kepala paling pas.</p>
            @endif
        </div>

        <div class="sec-block">
            <h3>Mempelai</h3>
            <div class="field" style="margin-bottom:14px">
                <label>Urutan nama</label>
                <select class="input" name="data[mempelai][urutan]">
                    <option value="wanita" @selected($d('mempelai.urutan') !== 'pria')>Mempelai wanita dulu</option>
                    <option value="pria" @selected($d('mempelai.urutan') === 'pria')>Mempelai pria dulu</option>
                </select>
            </div>
            @if($has('mempelai'))
                <div class="field" style="margin-bottom:14px"><label>Kalimat pembuka</label><textarea class="input" name="data[mempelai][pembuka]" rows="2" maxlength="400">{{ $d('mempelai.pembuka') }}</textarea></div>
            @endif
            <div class="form-grid two">
                @foreach(['wanita' => 'Mempelai wanita', 'pria' => 'Mempelai pria'] as $who => $label)
                    <div class="row-item">
                        <p class="label" style="margin-bottom:10px">{{ $label }}</p>
                        <div class="form-grid">
                            <div class="field"><label>Nama panggilan</label><input class="input" name="data[mempelai][{{ $who }}][panggilan]" value="{{ $d("mempelai.$who.panggilan") }}" maxlength="40"></div>
                            <div class="field"><label>Nama lengkap</label><input class="input" name="data[mempelai][{{ $who }}][nama]" value="{{ $d("mempelai.$who.nama") }}" maxlength="120"></div>
                            @if($has('mempelai'))
                                <div class="field"><label>Anak ke- (contoh: Putri pertama)</label><input class="input" name="data[mempelai][{{ $who }}][anak_ke]" value="{{ $d("mempelai.$who.anak_ke") }}" maxlength="60"></div>
                                <div class="field"><label>Nama ayah</label><input class="input" name="data[mempelai][{{ $who }}][ayah]" value="{{ $d("mempelai.$who.ayah") }}" maxlength="120" placeholder="Bapak ..."></div>
                                <div class="field"><label>Nama ibu</label><input class="input" name="data[mempelai][{{ $who }}][ibu]" value="{{ $d("mempelai.$who.ibu") }}" maxlength="120" placeholder="Ibu ..."></div>
                                <div class="field"><label>Instagram (opsional)</label><input class="input" name="data[mempelai][{{ $who }}][instagram]" value="{{ $d("mempelai.$who.instagram") }}" maxlength="60" placeholder="@username"></div>
                            @endif
                            @if($has('mempelai') || ($couple && $couple['kind'] !== 'joint'))
                                <div class="field">
                                    <label>Foto</label>
                                    @if($foto = $order->d("mempelai.$who.foto"))
                                        <div class="thumbs"><div class="thumb"><img src="{{ Fmt::img($foto) }}" alt=""><label><input type="checkbox" name="remove_photo_{{ $who }}" value="1"> hapus</label></div></div>
                                    @endif
                                    <input type="file" name="photo_{{ $who }}" accept="image/*">
                                    @if($couple && $couple['kind'] !== 'joint')
                                        @include('partials.data-fokus', ['who' => $who])
                                    @endif
                                </div>
                            @endif
                        </div>
                    </div>
                @endforeach
            </div>
        </div>

        @if($has('ayat'))
            <div class="sec-block">
                <h3>Ayat / kutipan</h3>
                <div class="form-grid">
                    <div class="field"><label>Teks Arab (opsional)</label><textarea class="input" name="data[ayat][arab]" rows="2" dir="rtl" maxlength="1000">{{ $d('ayat.arab') }}</textarea></div>
                    <div class="field"><label>Arti / kutipan</label><textarea class="input" name="data[ayat][arti]" rows="3" maxlength="1000">{{ $d('ayat.arti') }}</textarea></div>
                    <div class="field"><label>Sumber</label><input class="input" name="data[ayat][sumber]" value="{{ $d('ayat.sumber') }}" maxlength="80"></div>
                </div>
            </div>
        @endif

        <div class="sec-block">
            <h3>Rangkaian acara & lokasi</h3>
            <div class="rows" data-rows="acara">
                @foreach($acara as $i => $ev)
                    @include('partials.data-row-acara', ['i' => $i, 'ev' => $ev])
                @endforeach
            </div>
            <template id="tpl-acara">@include('partials.data-row-acara', ['i' => '__I__', 'ev' => []])</template>
            <button type="button" class="btn btn-secondary btn-sm" data-add="acara" style="margin-top:10px">+ Tambah acara</button>
        </div>

        @if($has('story'))
            <div class="sec-block">
                <h3>Story</h3>
                <div class="rows" data-rows="story">
                    @foreach($story as $i => $st)
                        @include('partials.data-row-story', ['i' => $i, 'st' => $st])
                    @endforeach
                </div>
                <template id="tpl-story">@include('partials.data-row-story', ['i' => '__I__', 'st' => []])</template>
                <button type="button" class="btn btn-secondary btn-sm" data-add="story" style="margin-top:10px">+ Tambah cerita</button>
            </div>
        @endif

        @if($has('galeri'))
            <div class="sec-block">
                <h3>Galeri <span class="muted small">(maks {{ \App\Services\InvitationData::MAX_GALLERY }} foto)</span></h3>
                <div class="thumbs" style="margin-bottom:10px">
                    @foreach($order->d('galeri', []) as $g)
                        <div class="thumb"><img src="{{ Fmt::img($g) }}" alt=""><label><input type="checkbox" name="galeri_keep[]" value="{{ $g }}" checked> simpan</label></div>
                    @endforeach
                </div>
                <div class="dropzone"><input type="file" name="galeri_new[]" accept="image/*" multiple></div>
                <span class="hint small muted">Hilangkan centang "simpan" untuk menghapus foto.</span>
            </div>
        @endif

        @if($has('gift'))
            <div class="sec-block">
                <h3>Amplop digital & kado</h3>
                <div class="field" style="margin-bottom:12px"><label>Kalimat pengantar</label><textarea class="input" name="data[gift][pengantar]" rows="2" maxlength="400">{{ $d('gift.pengantar') }}</textarea></div>
                <div class="rows" data-rows="rekening">
                    @foreach($rek as $i => $r)
                        @include('partials.data-row-rekening', ['i' => $i, 'r' => $r])
                    @endforeach
                </div>
                <template id="tpl-rekening">@include('partials.data-row-rekening', ['i' => '__I__', 'r' => []])</template>
                <button type="button" class="btn btn-secondary btn-sm" data-add="rekening" style="margin:10px 0 12px">+ Tambah rekening / e-wallet</button>
                <p class="small muted" style="margin:0 0 6px"><strong>Alamat kirim kado (opsional)</strong></p>
                <div class="form-grid two">
                    <div class="field"><label>Nama penerima</label><input class="input" name="data[gift][kado_nama]" maxlength="120" value="{{ $d('gift.kado_nama') }}" placeholder="Kosongkan = nama mempelai wanita"></div>
                    <div class="field"><label>Nomor HP penerima</label><input class="input" name="data[gift][kado_hp]" maxlength="20" inputmode="tel" value="{{ $d('gift.kado_hp') }}" placeholder="Contoh: 6281234567890"></div>
                </div>
                <div class="field"><label>Alamat</label><textarea class="input" name="data[gift][alamat_kado]" rows="2" maxlength="300">{{ $d('gift.alamat_kado') }}</textarea></div>
            </div>
        @endif

        @if($has('rsvp'))
            <div class="sec-block">
                <h3>RSVP</h3>
                <div class="form-grid two">
                    <div class="field"><label>Batas konfirmasi</label><input class="input" type="date" name="data[rsvp][batas]" value="{{ $d('rsvp.batas') }}"></div>
                    @unless($order->hasFeature('rsvp_table'))
                        <div class="field"><label>Nomor WhatsApp penerima RSVP</label><input class="input" name="data[rsvp][wa]" value="{{ $d('rsvp.wa') }}" placeholder="{{ $order->customer_wa }}" maxlength="20"></div>
                    @endunless
                </div>
            </div>
        @endif

        <div class="sec-block">
            <h3>Terima kasih</h3>
            <div class="form-grid">
                <div class="field"><label>Pesan penutup</label><textarea class="input" name="data[terimakasih][pesan]" rows="3" maxlength="600">{{ $d('terimakasih.pesan') }}</textarea></div>
                <div class="field"><label>Salam penutup</label><input class="input" name="data[terimakasih][penutup]" value="{{ $d('terimakasih.penutup') }}" maxlength="80"></div>
            </div>
        </div>

        @if($order->hasFeature('backsong'))
            <div class="sec-block">
                <h3>Backsong</h3>
                <div class="field">
                    <label>Link lagu YouTube</label>
                    <input class="input @error('data.musik.youtube') is-invalid @enderror" name="data[musik][youtube]" value="{{ $d('musik.youtube') }}" placeholder="https://youtu.be/..." maxlength="300">
                    @error('data.musik.youtube')<span class="err">{{ $message }}</span>@enderror
                    <span class="hint">Lagu diputar langsung dari YouTube saat tamu membuka undangan.</span>
                </div>
            </div>
        @endif
    </div>

    <div class="card toolbar" style="position:sticky;bottom:12px;justify-content:space-between;box-shadow:var(--shadow)">
        <a href="{{ $back }}" class="btn btn-ghost">Kembali</a>
        <div class="toolbar">
            <button class="btn btn-secondary" type="submit" name="next" value="save">Simpan</button>
            @if(! $isAdmin && $order->status === 'pengisian_data')
                <button class="btn btn-primary" type="submit" name="next" value="submit">Kirim data, siap dikerjakan</button>
            @endif
        </div>
    </div>
</form>

@push('scripts')
<script>
(function () {
  var f = document.getElementById('dataForm');
  f.addEventListener('click', function (e) {
    var add = e.target.closest('[data-add]');
    if (add) {
      var key = add.dataset.add, box = f.querySelector('[data-rows="' + key + '"]');
      var idx = Date.now();
      box.insertAdjacentHTML('beforeend', document.getElementById('tpl-' + key).innerHTML.replace(/__I__/g, idx));
    }
    var rm = e.target.closest('[data-remove]');
    if (rm) rm.closest('.row-item').remove();
  });
})();
</script>
@endpush
