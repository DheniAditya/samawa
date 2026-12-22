<?php

use App\Models\Order;
use Illuminate\Support\Facades\Artisan;
use Illuminate\Support\Facades\Schedule;

Artisan::command('shafwah:expire', function () {
    $n = Order::expireDue();
    $this->info("$n undangan diselesaikan karena masa tayang habis.");
})->purpose('Pindahkan undangan yang masa tayangnya habis ke history');

Schedule::command('shafwah:expire')->hourly();
