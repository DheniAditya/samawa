@if($paginator->hasPages())
<div class="toolbar">
    @if($paginator->onFirstPage())<span class="btn btn-ghost btn-sm" style="opacity:.5">@include('partials.icon-back') Sebelumnya</span>@else<a class="btn btn-ghost btn-sm" href="{{ $paginator->previousPageUrl() }}">@include('partials.icon-back') Sebelumnya</a>@endif
    <span class="small muted">Halaman {{ $paginator->currentPage() }} dari {{ $paginator->lastPage() }}</span>
    @if($paginator->hasMorePages())<a class="btn btn-ghost btn-sm" href="{{ $paginator->nextPageUrl() }}">Berikutnya @include('partials.icon-next')</a>@else<span class="btn btn-ghost btn-sm" style="opacity:.5">Berikutnya @include('partials.icon-next')</span>@endif
</div>
@endif
