@php $c = ['aktif' => 'green', 'batal' => 'red', 'selesai' => 'grey', 'menunggu_dp' => 'amber', 'menunggu_pelunasan' => 'amber', 'konsultasi' => 'amber', 'revisi' => 'amber'][$order->status] ?? ''; @endphp
<span class="badge {{ $c }}">{{ $order->statusLabel() }}</span>
@if(($order->status === 'menunggu_dp' && $order->dp_proof) || ($order->status === 'menunggu_pelunasan' && $order->full_proof))<span class="badge red">bukti masuk</span>@endif
