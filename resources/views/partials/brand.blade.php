{{-- $merek: nama jasa, mis. "Shafwah Invitation". Tanpa $merek yang tampil merek induk shafwah.id. --}}
@php [$depan, $belakang] = array_pad(explode(' ', $merek ?? '', 2), 2, ''); @endphp
<a class="brand" href="{{ url('/') }}" aria-label="{{ $belakang ? $merek : 'shafwah.id' }}">
    <img class="brand-mark" src="{{ asset('img/brand/mark-white.svg') }}?v=1" alt="" width="34" height="36">
    @if($belakang)
    <span class="brand-word">{{ $depan }} <span class="layanan">{{ $belakang }}</span></span>
    @else
    <span class="brand-word">shafwah<span class="tld">.id</span></span>
    @endif
</a>
