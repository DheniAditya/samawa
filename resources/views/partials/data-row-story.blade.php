<div class="row-item">
    <button type="button" class="btn btn-ghost btn-sm remove" data-remove>Hapus</button>
    <div class="form-grid two">
        <div class="field"><label>Waktu</label><input class="input" name="data[story][{{ $i }}][waktu]" value="{{ $st['waktu'] ?? '' }}" placeholder="2019" maxlength="40"></div>
        <div class="field"><label>Judul</label><input class="input" name="data[story][{{ $i }}][judul]" value="{{ $st['judul'] ?? '' }}" placeholder="Awal Bertemu" maxlength="60"></div>
        <div class="field" style="grid-column:1/-1"><label>Cerita</label><textarea class="input" name="data[story][{{ $i }}][isi]" rows="2" maxlength="500">{{ $st['isi'] ?? '' }}</textarea></div>
    </div>
</div>
