@use('App\Support\Fmt')
<section class="sec sec-galeri {{ $alt ? 'alt' : '' }}{{ !empty($band) ? ' band' : '' }}" id="galeri">
    <div class="wrap">
        @include('invite.sections._head', ['eyebrow' => 'Galeri', 'title' => 'Momen Bahagia'])
        <div class="gallery">
            @forelse($order->d('galeri', []) as $img)
                <a href="{{ Fmt::img($img) }}" class="g-item reveal" data-lightbox><img src="{{ Fmt::img($img) }}" alt="Foto galeri" loading="lazy"></a>
            @empty
                <p class="muted-sm">Foto galeri belum diunggah.</p>
            @endforelse
        </div>
    </div>
</section>
@once
<div class="lightbox" id="lightbox" hidden><button type="button" aria-label="Tutup">&times;</button><img alt=""></div>
@endonce
