@foreach($jasa['halaman'] as $i => $h)
<label><input type="checkbox" value="{{ $h }}" @checked($i < $jasa['tercentang'])>{{ $h }}</label>
@endforeach
