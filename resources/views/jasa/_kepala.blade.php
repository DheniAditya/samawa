<title>{{ $judul }} | {{ $jasa['nama'] }}</title>
<meta name="description" content="{{ $deskripsi }}">
<link rel="canonical" href="{{ url()->current() }}">
<meta name="theme-color" content="{{ $warna }}">
<meta property="og:type" content="website">
<meta property="og:locale" content="id_ID">
<meta property="og:site_name" content="{{ $jasa['nama'] }}">
<meta property="og:url" content="{{ url()->current() }}">
<meta property="og:title" content="{{ $judul }}">
<meta property="og:description" content="{{ $deskripsi }}">
<meta property="og:image" content="{{ asset($folder.'/bagikan.jpg').'?v=4' }}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{{ asset($folder.'/ikon.svg') }}?v=2" type="image/svg+xml">
<link rel="apple-touch-icon" href="{{ asset($folder.'/ikon-180.png') }}?v=2">
<link rel="stylesheet" href="{{ asset($folder.'/style.css') }}?v=7">
