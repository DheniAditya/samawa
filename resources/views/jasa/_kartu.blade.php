@foreach($jasa['desain'] as $nama => $kata)
@php $berkas = asset($folder.'/desain/'.\Illuminate\Support\Str::slug($nama)); @endphp
<button class="kartu" type="button" data-nama="{{ $nama }}" data-gambar="{{ $berkas }}.webp" data-kata="{{ mb_strtolower($nama.' '.$kata) }}">
<img src="{{ $berkas }}-kecil.webp" width="560" height="700" loading="lazy" alt="">
<span>{{ $nama }}</span></button>
@endforeach
