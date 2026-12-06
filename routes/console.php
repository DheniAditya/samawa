<?php

use App\Models\Order;
use Illuminate\Support\Facades\Artisan;
use Illuminate\Support\Facades\Schedule;

Artisan::command('samawa:expire', function () {
    $n = Order::expireDue();
    $this->info("$n undangan diselesaikan karena masa tayang habis.");
})->purpose('Pindahkan undangan yang masa tayangnya habis ke history');

Schedule::command('samawa:expire')->hourly();
