{{-- Navbar halaman depan, Cara Order, dan Bantuan --}}
@foreach(['cara-order' => 'Cara Order', 'bantuan' => 'Bantuan'] as $rute => $label)
<a href="{{ route($rute) }}" @if(request()->routeIs($rute)) class="active" aria-current="page" @endif>{{ $label }}</a>
@endforeach
