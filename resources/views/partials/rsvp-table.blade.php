<div class="table-wrap">
    <table class="table">
        <thead><tr><th>Nama</th><th>Kehadiran</th><th>Tamu</th><th>Pesan</th><th>Waktu</th></tr></thead>
        <tbody>
        @forelse($rsvps as $r)
            <tr><td>{{ $r->name }}</td><td><span class="badge {{ $r->attendance === 'hadir' ? 'green' : 'grey' }}">{{ $r->attendance === 'hadir' ? 'Hadir' : 'Berhalangan' }}</span></td><td>{{ $r->guests }}</td><td>{{ $r->message }}</td><td class="small muted">{{ $r->created_at->format('d/m H:i') }}</td></tr>
        @empty
            <tr><td colspan="5" class="empty">Belum ada konfirmasi kehadiran.</td></tr>
        @endforelse
        </tbody>
    </table>
</div>
