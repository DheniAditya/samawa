@use('App\Models\Order')
<div class="table-wrap">
    <table class="table">
        <thead><tr><th>Kode</th><th>Klien</th><th>Desain / paket</th><th>Status</th><th>Total</th><th>Diperbarui</th></tr></thead>
        <tbody>
        @forelse($orders as $order)
            <tr>
                <td><a href="{{ route('admin.orders.show', $order) }}"><b>{{ $order->code }}</b></a>@if($order->type === 'custom')<br><span class="tag">custom</span>@endif</td>
                <td>{{ $order->customer_name }}<br><span class="small muted">{{ $order->d('mempelai.wanita.panggilan') ? $order->coupleTitle() : $order->customer_wa }}</span></td>
                <td>{{ $order->template?->name ?? '—' }}<br><span class="small muted">{{ $order->package?->name }}</span></td>
                <td>@include('admin._status')@if($order->status === 'aktif' && $order->active_until)<br><span class="small muted">s.d. {{ $order->active_until->format('d/m/Y') }}</span>@endif</td>
                <td>{{ $order->price ? Order::rupiah($order->total()) : '—' }}</td>
                <td class="small muted">{{ $order->updated_at->locale('id')->diffForHumans() }}</td>
            </tr>
        @empty
            <tr><td colspan="6" class="empty">Belum ada pesanan di sini.</td></tr>
        @endforelse
        </tbody>
    </table>
</div>
