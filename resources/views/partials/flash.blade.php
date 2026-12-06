@if(session('ok'))<div class="alert alert-success">{{ session('ok') }}</div>@endif
@if(session('err'))<div class="alert alert-error">{{ session('err') }}</div>@endif
@if($errors->any())
    <div class="alert alert-error">Ada isian yang perlu diperbaiki:<ul style="margin:6px 0 0 18px;padding:0">@foreach($errors->all() as $e)<li>{{ $e }}</li>@endforeach</ul></div>
@endif
