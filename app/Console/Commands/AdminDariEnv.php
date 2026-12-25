<?php

namespace App\Console\Commands;

use App\Models\User;
use Illuminate\Console\Command;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Str;

/** Jalan darurat bila email tidak bisa dipakai: samakan email & kata sandi admin dengan ADMIN_EMAIL / ADMIN_PASSWORD di .env. */
class AdminDariEnv extends Command
{
    protected $signature = 'shafwah:admin';

    protected $description = 'Setel ulang email dan kata sandi admin sesuai file .env';

    public function handle(): int
    {
        $email = (string) env('ADMIN_EMAIL', '');
        $sandi = (string) env('ADMIN_PASSWORD', '');
        if (! filter_var($email, FILTER_VALIDATE_EMAIL) || strlen($sandi) < 10 || str_starts_with($sandi, 'GANTI')) {
            $this->error('GAGAL: isi ADMIN_EMAIL dan ADMIN_PASSWORD (minimal 10 karakter) di .env dulu.');

            return self::FAILURE;
        }
        $u = User::where('email', $email)->first() ?? User::where('is_admin', true)->oldest('id')->first() ?? new User(['name' => 'Admin Shafwah']);
        $u->forceFill(['email' => $email, 'password' => $sandi, 'is_admin' => true, 'remember_token' => Str::random(60)])->save();
        DB::table('sessions')->where('user_id', $u->id)->delete();
        $this->line('SELESAI. Admin: '.$email);

        return self::SUCCESS;
    }
}
