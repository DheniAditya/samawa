<div class="row-item">
    <button type="button" class="btn btn-ghost btn-sm remove" data-remove>Hapus</button>
    <div class="form-grid two">
        <div class="field"><label>Bank / e-wallet</label><input class="input" name="data[gift][rekening][{{ $i }}][bank]" value="{{ $r['bank'] ?? '' }}" placeholder="BSI / BCA / DANA" maxlength="40"></div>
        <div class="field"><label>Nomor</label><input class="input" name="data[gift][rekening][{{ $i }}][nomor]" value="{{ $r['nomor'] ?? '' }}" maxlength="40" inputmode="numeric"></div>
        <div class="field" style="grid-column:1/-1"><label>Atas nama</label><input class="input" name="data[gift][rekening][{{ $i }}][nama]" value="{{ $r['nama'] ?? '' }}" maxlength="80"></div>
    </div>
</div>
