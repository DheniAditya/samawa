<?php

namespace Database\Seeders;

use App\Models\Package;
use App\Models\Template;
use App\Models\User;
use Illuminate\Database\Seeder;

class DatabaseSeeder extends Seeder
{
    public function run(): void
    {
        // Akun admin lama (admin@samawa.com) ikut berganti email, bukan menjadi akun kedua
        $email = env('ADMIN_EMAIL', 'admin@shafwah.id');
        if (! User::where('email', $email)->exists()) {
            User::where('email', 'admin@samawa.com')->update(['email' => $email]);
        }
        User::updateOrCreate(
            ['email' => $email],
            ['name' => 'Admin Shafwah', 'password' => env('ADMIN_PASSWORD', 'shafwah123'), 'is_admin' => true],
        );

        $this->call(PackageSeeder::class);

        // Desain yang sudah ada mempertahankan nomor urut yang diatur di admin
        $existing = Template::pluck('id', 'slug');
        $swap = $pin = [];
        foreach (json_decode(file_get_contents(__DIR__.'/data/templates.json'), true) as $t) {
            if ($existing->has($t['slug'])) {
                unset($t['sort']);
            } elseif (! empty($t['replaces'])) {
                $swap[$t['slug']] = $t['replaces'];
            }
            if (! $existing->has($t['slug']) && ! empty($t['position'])) {
                $pin[$t['slug']] = (int) $t['position'];
            }
            unset($t['replaces'], $t['position']);
            Template::updateOrCreate(['slug' => $t['slug']], $t);
        }
        Template::renumber();

        // Desain baru dengan "replaces" menempati nomor desain lama; desain lama pindah ke nomor desain baru.
        // Hanya sekali saat desain baru pertama kali masuk, jadi urutan yang diubah di admin sesudahnya tetap aman.
        foreach ($swap as $new => $old) {
            $a = Template::where('slug', $new)->first();
            $b = Template::where('slug', $old)->first();
            if ($a && $b) {
                [$x, $y] = [$a->sort, $b->sort];
                $a->update(['sort' => $y]);
                $b->update(['sort' => $x]);
            }
        }
        // "position": nomor tetap untuk desain baru (mis. Pine Promise di nomor 2)
        foreach ($pin as $slug => $no) {
            $t = Template::where('slug', $slug)->first();
            if ($t && (int) $t->sort !== $no) {
                $t->moveTo($no);
            }
        }
    }
}
