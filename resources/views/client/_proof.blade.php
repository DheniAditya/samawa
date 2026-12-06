<form method="post" action="{{ route('client.payment', $order->token) }}" enctype="multipart/form-data" class="form-grid" style="margin-top:14px">
    @csrf
    <input type="hidden" name="type" value="{{ $type }}">
    @if($current)
        <div class="alert alert-info" style="margin:0">Bukti transfer sudah diunggah dan sedang diverifikasi. <a href="{{ asset($current) }}" target="_blank">Lihat bukti</a>. Unggah ulang jika keliru.</div>
    @endif
    <div class="field">
        <label>Bukti transfer {{ $type === 'dp' ? 'DP' : 'pelunasan' }}</label>
        <div class="dropzone"><input type="file" name="proof" accept="image/*" required></div>
    </div>
    <button class="btn btn-primary" type="submit">Kirim Bukti Transfer</button>
</form>
