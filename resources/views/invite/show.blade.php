@use('App\Support\Fmt')
@php
    /** @var \App\Models\Order $order */
    $t = $template;
    $c = $t->theme['colors'] ?? [];
    $f = $t->theme['fonts'] ?? [];
    $cover = $t->theme['cover'] ?? [];
    $print = $mode === 'print';
    $anim = $order->hasFeature('animation') && ! $print;
    $tileOn = $t->theme['tile_on'] ?? null;
    $titleFont = ($t->theme['title'] ?? 'heading') === 'script' ? 'var(--f-script)' : 'var(--f-head)';
    $ytId = $order->hasFeature('backsong') ? Fmt::youtubeId($order->d('musik.youtube') ?: ($mode === 'demo' ? config('shafwah.default_music') : '')) : null;
    $sections = $order->sectionKeys();
    $sec = $t->sec();
    $bands = $print ? [] : $sec['bands'];
    $title = $order->coupleTitle();
    $cc = \App\Support\CoupleCover::make($t, $order, $mode === 'demo');
    $people = $cc ? ($t->theme['people'] ?? []) : [];
    $first = $order->firstEvent();
@endphp
<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<link rel="icon" href="{{ asset('favicon.svg') }}?v=3" type="image/svg+xml"><link rel="alternate icon" href="{{ asset('favicon.ico') }}?v=3"><link rel="apple-touch-icon" href="{{ asset('apple-touch-icon.png') }}?v=3">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<title>The Wedding of {{ $title }}</title>
<meta property="og:title" content="Undangan Pernikahan {{ $title }}">
<meta property="og:description" content="{{ $first ? Fmt::date($first['tanggal'] ?? null) : 'Undangan pernikahan digital' }}{{ $guest ? ' · Kepada '.$guest : '' }}">
<meta property="og:image" content="{{ Fmt::img($order->d('mempelai.wanita.foto')) ?? asset($t->thumb_path) }}">
<meta property="og:type" content="website">
<meta name="theme-color" content="{{ $c['bg'] ?? '#ffffff' }}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{{ $t->googleFontsUrl() }}">
<link rel="stylesheet" href="{{ asset('css/invite.css') }}?v=12">
@if($cc)<link rel="stylesheet" href="{{ asset('css/couple.css') }}?v=1">@endif
<style>
:root{
  --bg:{{ $c['bg'] ?? '#fff' }}; --alt:{{ $c['alt'] ?? '#f7f7f7' }}; --surface:{{ $c['surface'] ?? '#fff' }};
  --text:{{ $c['text'] ?? '#222' }}; --muted:{{ $c['muted'] ?? '#666' }}; --primary:{{ $c['primary'] ?? '#333' }};
  --on-primary:{{ $c['on_primary'] ?? '#fff' }}; --accent:{{ $c['accent'] ?? '#999' }}; --line:{{ $c['line'] ?? '#ddd' }};
  --f-head:'{{ $f['heading'] ?? 'Cormorant Garamond' }}', Georgia, serif;
  --f-script:'{{ $f['script'] ?? 'Great Vibes' }}', cursive;
  --f-body:'{{ $f['body'] ?? 'Montserrat' }}', system-ui, sans-serif;
  --f-title:{!! $titleFont !!};
  --title-style:{{ ($t->theme['title_italic'] ?? false) ? 'italic' : 'normal' }};
  --cover-text:{{ $cover['text_color'] ?? ($c['text'] ?? '#222') }};
  --cover-x:{{ $cover['focus_x'] ?? 50 }}%;
  --cover-backdrop:{{ ($cover['backdrop'] ?? '') ?: 'transparent' }};
  --cover-dy:{{ (($cover["text_y"] ?? 50) - 50) }}vh;
  --cover-m-pos:{{ $cover['m_pos'] ?? 'top' }};
  --cover-dy-m:{{ (($cover["m_text_y"] ?? ($cover["text_y"] ?? 50)) - 50) }}vh;
  @if($t->tile_path) --tile:url('{{ asset($t->tile_path) }}'); @endif
  @php $mty = $cover['m_text_y'] ?? ($cover['text_y'] ?? 50); @endphp
  --band-top-m:max(96px, {{ max(0, $mty - 18) }}svh); --band-top:max(96px, {{ max(0, ($cover['text_y'] ?? 50) - 20) }}vh);
  --text0:var(--text); --muted0:var(--muted); --accent0:var(--accent); --line0:var(--line);
  --accent-d:{{ $sec['accent_dark'] ?? ($c['on_primary'] ?? '#fff') }};
  --panel-fill:{{ $sec['panel_fill'] ?? ($c['surface'] ?? '#fff') }}; --panel-stroke:{{ $sec['panel_stroke'] ?? ($c['accent'] ?? '#999') }};
  @if(!empty($sec['photo'])) --photo-img:url('{{ asset($sec['photo']) }}'); --photo-img-m:url('{{ asset($sec['photo_m'] ?? $sec['photo']) }}'); @endif
  @if($cc)
  @php $one = $cc['kind'] === 'joint'; $pa = $cc['photos'][$one ? 'j' : ($people['bg'][0] ?? 'w')]; $pb = $cc['photos'][$one ? 'j' : ($people['bg'][1] ?? 'm')]; @endphp
  --cc-bg:{{ $cc['cfg']['bg'] }}; --cc-r:{{ $cc['cfg']['radius'] ?? 999 }}px; --hs:{{ $people['hs'] ?? 44 }}px;
  --ph-a:{!! $pa['src'] ? "url('".e($pa['src'])."')" : 'none' !!}; --ph-b:{!! $pb['src'] ? "url('".e($pb['src'])."')" : 'none' !!};
  --ph-a-pos:{{ $mode === 'demo' ? ($people['bg_pos'][0] ?? $pa['pos']) : $pa['pos'] }}; --ph-b-pos:{{ $mode === 'demo' ? ($people['bg_pos'][1] ?? $pb['pos']) : $pb['pos'] }};
  --pw:{{ $mode === 'demo' ? ($people['pos'][0] ?? '50% 20%') : $cc['photos']['w']['pos'] }}; --pm:{{ $mode === 'demo' ? ($people['pos'][1] ?? '50% 20%') : $cc['photos']['m']['pos'] }};
  @endif
  @if($sec['img']) --band-img:url('{{ asset($sec['img']) }}'); --band-img-m:url('{{ asset($sec['img_m']) }}'); @endif
}
</style>
</head>
<body class="inv card-{{ $t->theme['card'] ?? 'rounded' }} photo-{{ $t->theme['photo'] ?? 'circle' }} {{ ($t->theme['dark'] ?? false) ? 'is-dark' : '' }} {{ $anim ? 'is-anim' : '' }} {{ ($anim && $t->orn_path) ? 'has-orn' : '' }} {{ $print ? 'is-print' : 'is-locked' }} tile-{{ $t->tile_path ? ($tileOn ?? 'none') : 'none' }} cover-{{ $cover['layout'] ?? 'center' }} {{ $t->cover_m_path ? 'has-mcover' : '' }} overlay-{{ $cover['overlay'] ?? 'none' }} {{ ($cover['shade'] ?? true) === false ? 'noshade' : '' }} band-{{ $sec['band'] }} panel-{{ $sec['panel'] }} sx-head-{{ $sec['head'] }} sx-div-{{ $sec['divider'] }} sx-edge-{{ $sec['edge'] }} sx-bg-{{ $sec['bg'] }} {{ $sec['alt_dark'] ? 'sx-altdark' : '' }} {{ ($sec['photo_all'] && ! $print) ? 'photo-all' : '' }} {{ ($cover['light'] ?? false) ? 'cover-light' : '' }}{{ $cc ? ' couple-inv cv-'.($people['layout'] ?? 'side').' cs-'.($people['shape'] ?? 'rect') : '' }}" data-div="{{ $sec['divider'] }}">

@if(in_array($mode, ['preview', 'demo'], true))
    <div class="inv-ribbon">{{ $mode === 'demo' ? 'Contoh desain '.$t->name.' · paket '.$order->package?->name : 'Preview · belum tayang' }}</div>
@endif

@php $corners = $t->corners ?: []; $k = 0; @endphp
<main id="top">
@foreach($sections as $key)
    @php $isBand = $key !== 'cover' && in_array($key, $bands, true); @endphp
    @include('invite.sections.'.$key, ['alt' => ! $isBand && $key !== 'cover' && $k++ % 2 === 1, 'band' => $isBand])
@endforeach
</main>
@if($corners)
    <template id="cornerTpl">
        @if(!empty($corners['l']))<img class="corner corner-l" src="{{ asset($corners['l']) }}" alt="" aria-hidden="true">@endif
        @if(!empty($corners['r']))<img class="corner corner-r" src="{{ asset($corners['r']) }}" alt="" aria-hidden="true">@endif
    </template>
@endif

@unless($print)
    @if($ytId)
        <button type="button" class="music-btn" id="musicBtn" aria-label="Putar/jeda musik" hidden>
            <svg viewBox="0 0 24 24" class="ic-play"><path d="M8 5v14l11-7z"/></svg>
            <svg viewBox="0 0 24 24" class="ic-pause"><path d="M6 5h4v14H6zM14 5h4v14h-4z"/></svg>
        </button>
    @endif
    @if($anim)<canvas id="petals" aria-hidden="true"></canvas>@endif
    <div class="toast" id="toast" role="status"></div>
    <div class="scroll-hint" id="scrollHint" aria-hidden="true">Geser ke bawah untuk melihat selengkapnya<span>&darr;</span></div>
@endunless

<script>
window.INV = {
  yt: @json($ytId),
  rsvpUrl: @json($mode === 'live' ? route('invite.rsvp', $order->slug) : null),
  wishUrl: @json($mode === 'live' ? route('invite.wish', $order->slug) : null),
  csrf: @json(csrf_token()),
  mode: @json($mode),
  eventAt: @json($first ? (($first['tanggal'] ?? '').'T'.(($first['mulai'] ?? '') ?: '08:00').':00+07:00') : null),
  anim: @json($anim),
  petal: @json($c['accent'] ?? '#ffffff'),
};
</script>
@unless($print)<script src="{{ asset('js/invite.js') }}?v=4" defer></script>@endunless
@if($print)<script>window.addEventListener('load',()=>setTimeout(()=>window.print(),600));</script>@endif
</body>
</html>
