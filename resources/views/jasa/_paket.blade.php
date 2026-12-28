@foreach($jasa['paket'] as $nama => $p)
<label><input type="radio" name="paket" value="{{ $nama }}" @checked($loop->first)><span>{{ $nama }}</span><b>{{ $p['harga'] }}</b></label>
@endforeach
