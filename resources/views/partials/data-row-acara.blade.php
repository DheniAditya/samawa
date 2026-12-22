<div class="row-item">
    <button type="button" class="btn btn-ghost btn-sm remove" data-remove>Hapus</button>
    <div class="form-grid two">
        <div class="field"><label>Nama acara</label><input class="input" name="data[acara][{{ $i }}][nama]" value="{{ $ev['nama'] ?? '' }}" placeholder="Akad Nikah" maxlength="60"></div>
        <div class="field"><label>Tanggal</label><input class="input" type="date" name="data[acara][{{ $i }}][tanggal]" value="{{ $ev['tanggal'] ?? '' }}"></div>
        <div class="field"><label>Mulai</label><input class="input" type="time" name="data[acara][{{ $i }}][mulai]" value="{{ $ev['mulai'] ?? '' }}"></div>
        <div class="field"><label>Selesai (kosongkan = "selesai")</label><input class="input" type="time" name="data[acara][{{ $i }}][selesai]" value="{{ $ev['selesai'] ?? '' }}"></div>
        <div class="field"><label>Nama tempat</label><input class="input" name="data[acara][{{ $i }}][tempat]" value="{{ $ev['tempat'] ?? '' }}" placeholder="Gedung / masjid / rumah" maxlength="120"></div>
        <div class="field"><label>Kota / kabupaten</label><input class="input" name="data[acara][{{ $i }}][kota]" value="{{ $ev['kota'] ?? '' }}" placeholder="Surakarta" maxlength="60"><span class="hint">Kota acara akad tampil di cover undangan.</span></div>
        <div class="field" style="grid-column:1/-1"><label>Link Google Maps (opsional)</label><input class="input" name="data[acara][{{ $i }}][maps]" value="{{ $ev['maps'] ?? '' }}" placeholder="https://maps.app.goo.gl/..." maxlength="300"></div>
        <div class="field" style="grid-column:1/-1"><label>Alamat lengkap</label><textarea class="input" name="data[acara][{{ $i }}][alamat]" rows="2" maxlength="300">{{ $ev['alamat'] ?? '' }}</textarea></div>
    </div>
</div>
