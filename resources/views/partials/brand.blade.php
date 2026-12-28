{{-- $merek: nama jasa, mis. "Shafwah Invitation". Tanpa $merek yang tampil merek induk shafwah.id. --}}
@php [$depan, $belakang] = array_pad(explode(' ', $merek ?? '', 2), 2, ''); @endphp
<a class="brand" href="{{ url('/') }}" aria-label="{{ $belakang ? $merek : 'shafwah.id' }}">
    @if($belakang)
    <img class="brand-layanan" src="{{ asset('img/brand/layanan-'.Str::slug($belakang).'-dark.svg') }}?v=1" alt="" width="214" height="45">
    @else
    <img class="brand-mark" src="{{ asset('img/brand/mark-white.svg') }}?v=1" alt="" width="34" height="36">
    <span class="brand-word">shafwah<span class="tld">.id</span></span>
    @endif
</a>
