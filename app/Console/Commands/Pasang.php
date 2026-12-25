<?php

namespace App\Console\Commands;

use Illuminate\Console\Command;
use Illuminate\Support\Facades\Artisan;
use Illuminate\Support\Facades\DB;
use Throwable;

/**
 * Pasang / perbarui situs di hosting tanpa SSH: dijalankan lewat Cron Job cPanel setiap menit,
 * lalu cron-nya dihapus setelah log menampilkan "SELESAI". Aman terpanggil berulang: setelah berhasil,
 * perintah ini tidak melakukan apa-apa sampai ada migrasi / data desain baru.
 */
class Pasang extends Command
{
    protected $signature = 'shafwah:pasang {--ulang : Jalankan lagi walau versi ini sudah terpasang}';

    protected $description = 'Siapkan kunci aplikasi, tabel, dan isi awal di hosting (untuk Cron Job tanpa SSH)';

    public function handle(): int
    {
        $kunci = fopen(storage_path('framework/pasang.lock'), 'c');
        if (! flock($kunci, LOCK_EX | LOCK_NB)) {
            return self::SUCCESS; // masih dikerjakan cron menit sebelumnya
        }
        $tanda = storage_path('app/pasang.txt');
        $versi = $this->versi();
        if (! $this->option('ulang') && is_file($tanda) && trim((string) file_get_contents($tanda)) === $versi) {
            $this->line('Sudah terpasang. Cron pemasangan ini boleh dihapus.');

            return self::SUCCESS;
        }

        $this->line('['.now()->format('d/m/Y H:i:s').'] Mulai pemasangan, PHP '.PHP_VERSION);
        $sandi = (string) env('ADMIN_PASSWORD', '');
        if (app()->isProduction() && ($sandi === '' || str_starts_with($sandi, 'GANTI') || in_array($sandi, ['shafwah123', 'samawa123'], true))) {
            return $this->gagal('ADMIN_PASSWORD di file .env belum diganti.');
        }
        if (app()->isProduction() && ! filter_var((string) env('ADMIN_EMAIL', ''), FILTER_VALIDATE_EMAIL)) {
            return $this->gagal('ADMIN_EMAIL di file .env belum diisi alamat email yang benar.');
        }
        if (app()->isProduction() && str_contains((string) config('app.url'), 'GANTI')) {
            return $this->gagal('APP_URL di file .env belum diganti.');
        }
        try {
            DB::connection()->getPdo();
        } catch (Throwable $e) {
            return $this->gagal('Database tidak bisa dibuka. Cek DB_DATABASE, DB_USERNAME, dan DB_PASSWORD di .env. ('.$e->getMessage().')');
        }

        try {
            if (! config('app.key')) {
                Artisan::call('key:generate', ['--force' => true], $this->output);
            }
            Artisan::call('migrate', ['--force' => true], $this->output);
            Artisan::call('db:seed', ['--force' => true], $this->output);
            if (! is_dir(public_path('uploads'))) {
                mkdir(public_path('uploads'), 0755, true);
            }
            Artisan::call('view:clear');
        } catch (Throwable $e) {
            return $this->gagal($e->getMessage());
        }
        file_put_contents($tanda, $versi);
        $this->line('SELESAI. '.DB::table('templates')->count().' desain terpasang. Hapus cron pemasangan ini sekarang.');

        return self::SUCCESS;
    }

    private function gagal(string $pesan): int
    {
        $this->error('GAGAL: '.$pesan);

        return self::FAILURE;
    }

    private function versi(): string
    {
        return md5(implode('|', array_map('basename', glob(database_path('migrations/*.php')) ?: []))
            .md5_file(database_path('seeders/data/templates.json')).md5_file(database_path('seeders/PackageSeeder.php')));
    }
}
