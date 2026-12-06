@extends('layouts.admin')
@section('title', 'Ulasan')
@section('content')
<div class="main-head"><h1>Ulasan</h1></div>
<p class="muted small">Ulasan yang ditampilkan muncul di halaman depan. Diskon tidak tergantung jumlah bintang.</p>
<div class="table-wrap"><table class="table">
    <thead><tr><th>Nama</th><th>Nilai</th><th>Ulasan</th><th>Pesanan</th><th></th></tr></thead>
    <tbody>
    @forelse($reviews as $r)
        <tr>
            <td>{{ $r->name }}</td><td class="stars" style="color:#F59E0B;white-space:nowrap">{{ str_repeat('★', $r->rating) }}</td>
            <td style="max-width:420px">{{ $r->body }}</td>
            <td><a href="{{ route('admin.orders.show', $r->order_id) }}">{{ $r->order?->code }}</a></td>
            <td class="toolbar">
                <form method="post" action="{{ route('admin.reviews.toggle', $r) }}">@csrf<button class="btn btn-sm {{ $r->is_published ? 'btn-secondary' : 'btn-ghost' }}">{{ $r->is_published ? 'Ditampilkan' : 'Tampilkan' }}</button></form>
                <form method="post" action="{{ route('admin.reviews.destroy', $r) }}" onsubmit="return confirm('Hapus ulasan?')">@csrf<button class="btn btn-ghost btn-sm">Hapus</button></form>
            </td>
        </tr>
    @empty
        <tr><td colspan="5" class="empty">Belum ada ulasan.</td></tr>
    @endforelse
    </tbody>
</table></div>
<div style="margin-top:16px">{{ $reviews->links('admin._pager') }}</div>
@endsection
