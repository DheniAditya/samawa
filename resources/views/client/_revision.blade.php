<div class="card">
    <div class="toolbar" style="justify-content:space-between"><h3 style="margin:0">Ajukan revisi</h3><span class="tag">sisa {{ $order->revisionsLeft() }} dari {{ $order->revisionQuota() }}</span></div>
    @if($order->revisionsLeft() < 1)
        <p class="muted small" style="margin:10px 0 0">Kuota revisi sudah habis. Hubungi admin bila masih ada yang perlu diubah.</p>
    @else
        <form method="post" action="{{ route('client.revision', $order->token) }}" class="form-grid" style="margin-top:12px">
            @csrf
            <div class="field">
                <label>Apa yang perlu diubah?</label>
                <textarea class="input" name="body" rows="4" required maxlength="2000" placeholder="Tulis semua perubahan sekaligus. Satu kali kirim dihitung satu revisi."></textarea>
                <span class="hint">Perubahan data (nama, tanggal, foto) bisa kamu lakukan sendiri lewat tombol Ubah Data tanpa memotong kuota.</span>
            </div>
            <button class="btn btn-secondary" type="submit">Kirim Revisi</button>
        </form>
    @endif
</div>
