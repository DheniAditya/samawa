<?php

use App\Http\Controllers\Admin;
use App\Http\Controllers\ClientController;
use App\Http\Controllers\DemoController;
use App\Http\Controllers\InviteController;
use App\Http\Controllers\JasaController;
use App\Http\Controllers\SiteController;
use App\Http\Controllers\WebOrderController;
use Illuminate\Support\Facades\Route;

// ---------- Publik ----------
Route::get('/', [JasaController::class, 'portal'])->name('home');                 // pilihan semua jasa
Route::get('/invitation', [SiteController::class, 'home'])->name('undangan');      // jasa undangan digital
Route::get('/website-sekolah', [JasaController::class, 'sekolah'])->name('jasa.sekolah');
Route::get('/website-perusahaan', [JasaController::class, 'perusahaan'])->name('jasa.perusahaan');
Route::get('/cara-order', [JasaController::class, 'caraOrder'])->name('cara-order');
Route::get('/bantuan', [JasaController::class, 'bantuan'])->name('bantuan');
Route::redirect('/buatwebsekolah', '/website-sekolah');        // alamat lama
Route::redirect('/buatwebperusahaan', '/website-perusahaan');  // alamat lama
Route::get('/desain/{template}/demo', [InviteController::class, 'demo'])->name('template.demo');
Route::get('/pesan/{template}', [SiteController::class, 'orderCreate'])->name('order.create');
Route::post('/pesan/{template}', [SiteController::class, 'orderStore'])->middleware('throttle:10,1')->name('order.store');
Route::get('/custom', [SiteController::class, 'customCreate'])->name('custom.create');
Route::post('/custom', [SiteController::class, 'customStore'])->middleware('throttle:5,1')->name('custom.store');

// Pesan website sekolah & perusahaan
Route::prefix('website-{jasa}')->where(['jasa' => 'sekolah|perusahaan'])->name('web.')->group(function () {
    Route::get('/desain/{desain}/{halaman?}', [DemoController::class, 'show'])->name('demo');
    Route::get('/pesan', [WebOrderController::class, 'create'])->name('order');
    Route::post('/pesan', [WebOrderController::class, 'store'])->middleware('throttle:10,1')->name('order.store');
    Route::get('/custom', [WebOrderController::class, 'customCreate'])->name('custom');
    Route::post('/custom', [WebOrderController::class, 'customStore'])->middleware('throttle:5,1')->name('custom.store');
});

// ---------- Klien (tautan rahasia) ----------
Route::prefix('order/{token}')->name('client.')->group(function () {
    Route::get('/', [ClientController::class, 'show'])->name('show');
    Route::post('/bayar', [ClientController::class, 'payment'])->name('payment');
    Route::get('/data', [ClientController::class, 'dataEdit'])->name('data');
    Route::post('/data', [ClientController::class, 'dataUpdate'])->name('data.update');
    Route::post('/revisi', [ClientController::class, 'revision'])->name('revision');
    Route::post('/setuju', [ClientController::class, 'approve'])->name('approve');
    Route::post('/ulasan', [ClientController::class, 'review'])->name('review');
    Route::post('/aset', [ClientController::class, 'asset'])->name('asset');
    Route::get('/rsvp.csv', [ClientController::class, 'rsvpCsv'])->name('rsvp');
});

// ---------- Admin ----------
Route::prefix('admin')->name('admin.')->group(function () {
    Route::middleware('guest')->group(function () {
        Route::get('/login', [Admin\AuthController::class, 'show'])->name('login');
        Route::post('/login', [Admin\AuthController::class, 'login'])->middleware('throttle:6,1');
        Route::get('/lupa-sandi', [Admin\PasswordController::class, 'request'])->name('password.request');
        Route::post('/lupa-sandi', [Admin\PasswordController::class, 'email'])->middleware('throttle:5,10')->name('password.email');
        Route::get('/sandi-baru/{token}', [Admin\PasswordController::class, 'edit'])->name('password.reset');
        Route::post('/sandi-baru', [Admin\PasswordController::class, 'update'])->middleware('throttle:6,1')->name('password.update');
    });
    Route::middleware(['auth', 'admin'])->group(function () {
        Route::post('/logout', [Admin\AuthController::class, 'logout'])->name('logout');
        Route::get('/', [Admin\DashboardController::class, 'index'])->name('dashboard');

        Route::get('/templates', [Admin\TemplateController::class, 'index'])->name('templates.index');
        Route::get('/templates/baru', [Admin\TemplateController::class, 'create'])->name('templates.create');
        Route::post('/templates', [Admin\TemplateController::class, 'store'])->name('templates.store');
        Route::get('/templates/{template}', [Admin\TemplateController::class, 'edit'])->name('templates.edit');
        Route::post('/templates/{template}', [Admin\TemplateController::class, 'update'])->name('templates.update');
        Route::post('/templates/{template}/buat', [Admin\TemplateController::class, 'createOrder'])->name('templates.order');
        Route::post('/templates/{template}/hapus', [Admin\TemplateController::class, 'destroy'])->name('templates.destroy');

        Route::get('/orders', [Admin\OrderController::class, 'index'])->name('orders.index');
        Route::get('/tayang', [Admin\OrderController::class, 'active'])->name('orders.active');
        Route::get('/history', [Admin\OrderController::class, 'history'])->name('orders.history');
        Route::get('/full-custom', [Admin\OrderController::class, 'custom'])->name('orders.custom');
        Route::post('/orders/{order}/hapus', [Admin\OrderController::class, 'destroy'])->name('orders.destroy');
        Route::get('/pengaturan/full-custom', [Admin\SettingController::class, 'custom'])->name('settings.custom');
        Route::post('/pengaturan/full-custom', [Admin\SettingController::class, 'customUpdate'])->name('settings.custom.update');
        Route::get('/orders/{order}', [Admin\OrderController::class, 'show'])->name('orders.show');
        Route::post('/orders/{order}', [Admin\OrderController::class, 'update'])->name('orders.update');
        Route::post('/orders/{order}/aksi', [Admin\OrderController::class, 'action'])->name('orders.action');
        Route::get('/orders/{order}/data', [Admin\OrderController::class, 'dataEdit'])->name('orders.data');
        Route::post('/orders/{order}/data', [Admin\OrderController::class, 'dataUpdate'])->name('orders.data.update');
        Route::get('/orders/{order}/rsvp.csv', [Admin\OrderController::class, 'rsvpCsv'])->name('orders.rsvp');
        Route::post('/revisi/{revision}/selesai', [Admin\OrderController::class, 'revisionDone'])->name('revisions.done');
        Route::post('/ucapan/{wish}/hapus', [Admin\OrderController::class, 'wishDelete'])->name('wishes.delete');

        Route::get('/paket', [Admin\PackageController::class, 'index'])->name('packages.index');
        Route::post('/paket/{package}', [Admin\PackageController::class, 'update'])->name('packages.update');

        Route::get('/ulasan', [Admin\ReviewController::class, 'index'])->name('reviews.index');
        Route::post('/ulasan/{review}/toggle', [Admin\ReviewController::class, 'toggle'])->name('reviews.toggle');
        Route::post('/ulasan/{review}/hapus', [Admin\ReviewController::class, 'destroy'])->name('reviews.destroy');
    });
});

// ---------- Undangan (paling akhir) ----------
Route::get('/p/{token}', [InviteController::class, 'preview'])->name('invite.preview');
Route::get('/p/{token}/cetak', [InviteController::class, 'print'])->name('invite.print');
Route::post('/{slug}/rsvp', [InviteController::class, 'rsvp'])->middleware('throttle:20,1')->name('invite.rsvp');
Route::post('/{slug}/ucapan', [InviteController::class, 'wish'])->middleware('throttle:20,1')->name('invite.wish');
Route::get('/{slug}', [InviteController::class, 'show'])->where('slug', '[a-z0-9]+(?:-[a-z0-9]+)*')->name('invite.show');
