@use('App\Models\Order')
<div class="table-wrap">
    <table class="table">
        <thead><tr><th>Kode</th><th>Klien</th><th>Desain / paket</th><th>Status</th><th>Total</th><th>Diperbarui</th><th></th></tr></thead>
        <tbody>
        @forelse($orders as $order)
            <tr>
                <td><a href="{{ route('admin.orders.show', $order) }}"><b>{{ $order->code }}</b></a><br><span class="tag">{{ $order->serviceLabel() }}{{ $order->type === 'custom' ? ' custom' : '' }}</span></td>
                <td>{{ $order->customer_name }}<br><span class="small muted">{{ $order->title() !== $order->customer_name ? $order->title() : $order->customer_wa }}</span></td>
                <td>{{ $order->designName() ?? '—' }}<br><span class="small muted">{{ $order->packageName() }}</span></td>
                <td>@include('admin._status')@if($order->status === 'aktif' && $order->active_until)<br><span class="small muted">s.d. {{ $order->active_until->format('d/m/Y') }}</span>@endif</td>
                <td>{{ $order->price ? Order::rupiah($order->total()) : '—' }}</td>
                <td class="small muted">{{ $order->updated_at->locale('id')->diffForHumans() }}</td>
                <td>
                    <form method="post" action="{{ route('admin.orders.destroy', $order) }}" onsubmit="return confirm('Hapus pesanan {{ $order->code }} permanen? Foto, RSVP, ucapan, dan ulasannya ikut terhapus{{ $order->status === 'aktif' ? ', dan link undangannya langsung mati' : '' }}.')">
                        @csrf<input type="hidden" name="back" value="{{ url()->full() }}"><button class="btn btn-ghost btn-sm" title="Hapus">Hapus</button>
                    </form>
                </td>
            </tr>
        @empty
            <tr><td colspan="7" class="empty">Belum ada pesanan di sini.</td></tr>
        @endforelse
        </tbody>
    </table>
</div>
