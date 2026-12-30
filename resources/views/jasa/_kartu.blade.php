@foreach($jasa['desain'] as $nama => $kata)
@php $slug = \Illuminate\Support\Str::slug($nama); $berkas = asset($folder.'/desain/'.$slug); @endphp
<button class="kartu" type="button" data-nama="{{ $nama }}" data-gambar="{{ $berkas }}.webp?v=2" data-demo="{{ route('web.demo', [basename($folder), $slug]) }}" data-kata="{{ mb_strtolower($nama.' '.$kata) }}">
<img src="{{ $berkas }}-kecil.webp?v=2" width="560" height="700" loading="lazy" alt="">
<span>{{ $nama }}</span></button>
@endforeach
