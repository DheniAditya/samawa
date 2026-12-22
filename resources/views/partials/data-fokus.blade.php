{{-- Geser & perbesar foto di cover (desain berlatar foto mempelai) --}}
<details class="fokus" style="margin-top:8px">
    <summary class="small">Atur posisi foto di cover</summary>
    @foreach(['x' => ['Kiri – kanan', 0, 100, 50], 'y' => ['Atas – bawah', 0, 100, $who === 'bersama' ? 50 : 20], 'z' => ['Perbesar', 100, 200, 100]] as $ax => [$lb, $mn, $mx, $df])
        <label class="small" style="display:grid;grid-template-columns:96px 1fr;gap:10px;align-items:center;margin-top:6px">{{ $lb }}<input type="range" name="data[cover][fokus][{{ $who }}][{{ $ax }}]" min="{{ $mn }}" max="{{ $mx }}" value="{{ $d("cover.fokus.$who.$ax", $df) }}"></label>
    @endforeach
    <span class="hint">Simpan, lalu lihat hasilnya di Preview.</span>
</details>
