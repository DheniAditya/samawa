<div class="card">
    <h3>Ajukan revisi</h3>
    <form method="post" action="{{ route('client.revision', $order->token) }}" class="form-grid">
        @csrf
        <div class="checks">
            <label class="check"><input type="radio" name="kind" value="desain" checked {{ $order->revisionsLeft() < 1 ? 'disabled' : '' }}> Revisi desain <span class="tag" style="margin-left:auto">sisa {{ $order->revisionsLeft() }}</span></label>
            <label class="check"><input type="radio" name="kind" value="copywriting" {{ $order->copyRevisionsLeft() < 1 ? 'disabled' : '' }}> Ganti kalimat / ayat <span class="tag" style="margin-left:auto">sisa {{ $order->copyRevisionsLeft() }}</span></label>
        </div>
        <div class="field">
            <label>Apa yang perlu diubah?</label>
            <textarea class="input" name="body" rows="4" required maxlength="2000" placeholder="Tulis semua perubahan sekaligus. Satu kali kirim dihitung satu revisi."></textarea>
            <span class="hint">Perubahan data (nama, tanggal, foto) bisa kamu lakukan sendiri lewat tombol Ubah Data tanpa memotong kuota.</span>
        </div>
        <button class="btn btn-secondary" type="submit">Kirim Revisi</button>
    </form>
</div>
