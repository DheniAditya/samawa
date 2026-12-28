{{-- Form data website sekolah/perusahaan, dipakai klien dan admin. $action, $kirim (tampilkan tombol Kirim data) --}}
@php
    $m = fn ($k) => old($k, $order->d('materi.'.$k));
    $s = $order->jasa()['sebutan'];
    $contohDomain = $order->service === 'sekolah' ? 'namasekolah.sch.id' : 'namaperusahaan.com';
@endphp
<form method="post" action="{{ $action }}" enctype="multipart/form-data">
    @csrf
    <div class="card">
        <h3>Alamat website dan kontak</h3>
        <div class="form-grid two">
            <div class="field" style="grid-column:1/-1"><label for="m-domain">Alamat website yang diinginkan</label><input class="input" id="m-domain" name="domain" value="{{ $m('domain') }}" maxlength="120" placeholder="{{ $contohDomain }}"></div>
            <div class="field"><label for="m-telepon">Telepon atau WhatsApp {{ $s }}</label><input class="input" id="m-telepon" name="telepon" value="{{ $m('telepon') }}" maxlength="60"></div>
            <div class="field"><label for="m-email">Email {{ $s }}</label><input class="input" id="m-email" name="email" value="{{ $m('email') }}" maxlength="120"></div>
            <div class="field" style="grid-column:1/-1"><label for="m-alamat">Alamat {{ $s }}</label><textarea class="input" id="m-alamat" name="alamat" rows="2" maxlength="500">{{ $m('alamat') }}</textarea></div>
            <div class="field" style="grid-column:1/-1"><label for="m-medsos">Media sosial</label><input class="input" id="m-medsos" name="medsos" value="{{ $m('medsos') }}" maxlength="500" placeholder="Instagram, Facebook, YouTube"></div>
        </div>
    </div>
    <div class="card">
        <h3>Isi website</h3>
        <div class="form-grid">
            <div class="field"><label for="m-profil">Profil {{ $s }}</label><textarea class="input" id="m-profil" name="profil" rows="8" maxlength="8000" placeholder="{{ $order->service === 'sekolah' ? 'Sejarah singkat, visi, misi, dan program sekolah' : 'Sejarah singkat, visi, misi, dan layanan perusahaan' }}">{{ $m('profil') }}</textarea></div>
            <div class="field"><label for="m-drive">Link folder Google Drive (opsional)</label><input class="input" id="m-drive" type="url" name="drive" value="{{ $m('drive') }}" maxlength="300" placeholder="https://drive.google.com/...">
                <span class="hint">Untuk data yang banyak, seperti {{ $order->service === 'sekolah' ? 'daftar guru' : 'daftar layanan dan portofolio' }} atau album foto. Atur aksesnya agar siapa pun yang punya link bisa melihat.</span></div>
            <div class="field"><label for="m-catatan">Catatan untuk admin (opsional)</label><textarea class="input" id="m-catatan" name="catatan" rows="3" maxlength="3000">{{ $m('catatan') }}</textarea></div>
        </div>
    </div>
    <div class="card">
        <h3>Logo dan foto</h3>
        <div class="form-grid">
            <div class="field"><label for="m-logo">Logo</label>
                @if($order->d('materi.logo'))<a href="{{ asset($order->d('materi.logo')) }}" target="_blank"><img src="{{ asset($order->d('materi.logo')) }}" alt="Logo saat ini" style="max-height:90px;max-width:220px;margin-bottom:10px"></a>@endif
                <div class="dropzone"><input id="m-logo" type="file" name="logo" accept="image/png,image/jpeg,image/webp"></div>
                <span class="hint">PNG, JPG, atau WebP, maksimal 5 MB.{{ $order->d('materi.logo') ? ' Unggah lagi untuk mengganti.' : '' }}</span></div>
            <div class="field"><label for="m-foto">Foto {{ $s }}</label>
                @if($order->d('materi.foto'))
                    <div class="checks" style="margin-bottom:10px">@foreach($order->d('materi.foto') as $foto)
                        <label class="check"><input type="checkbox" name="hapus_foto[]" value="{{ $foto }}"><img src="{{ asset($foto) }}" alt="Foto {{ $loop->iteration }}" style="width:84px;height:60px;object-fit:cover;border-radius:6px"> Hapus</label>
                    @endforeach</div>
                @endif
                <div class="dropzone"><input id="m-foto" type="file" name="foto[]" accept="image/*" multiple></div>
                <span class="hint">Maksimal 10 foto sekali kirim, masing-masing 8 MB.</span></div>
        </div>
    </div>
    <div class="toolbar" style="margin-top:20px">
        <button class="btn {{ $kirim ? 'btn-secondary' : 'btn-primary' }}" type="submit">Simpan</button>
        @if($kirim)<button class="btn btn-primary" type="submit" name="next" value="submit">Kirim data</button>@endif
    </div>
</form>
