{{-- $kode: sekolah | perusahaan --}}
@foreach(['katalog' => 'Katalog', 'cara-pesan' => 'Cara Pesan', 'paket' => 'Paket', 'full-custom' => 'Full Custom'] as $id => $label)
<a href="{{ route('jasa.'.$kode) }}#{{ $id }}">{{ $label }}</a>
@endforeach
