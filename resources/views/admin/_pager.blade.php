@if($paginator->hasPages())
<div class="toolbar">
    @if($paginator->onFirstPage())<span class="btn btn-ghost btn-sm" style="opacity:.5">&larr; Sebelumnya</span>@else<a class="btn btn-ghost btn-sm" href="{{ $paginator->previousPageUrl() }}">&larr; Sebelumnya</a>@endif
    <span class="small muted">Halaman {{ $paginator->currentPage() }} dari {{ $paginator->lastPage() }}</span>
    @if($paginator->hasMorePages())<a class="btn btn-ghost btn-sm" href="{{ $paginator->nextPageUrl() }}">Berikutnya &rarr;</a>@else<span class="btn btn-ghost btn-sm" style="opacity:.5">Berikutnya &rarr;</span>@endif
</div>
@endif
