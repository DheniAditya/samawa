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
        User::updateOrCreate(
            ['email' => env('ADMIN_EMAIL', 'admin@samawa.com')],
            ['name' => 'Admin Sakinah Invitation', 'password' => env('ADMIN_PASSWORD', 'samawa123'), 'is_admin' => true],
        );

        $this->call(PackageSeeder::class);

        // Desain yang sudah ada mempertahankan nomor urut yang diatur di admin
        $existing = Template::pluck('id', 'slug');
        foreach (json_decode(file_get_contents(__DIR__.'/data/templates.json'), true) as $t) {
            if ($existing->has($t['slug'])) {
                unset($t['sort']);
            }
            Template::updateOrCreate(['slug' => $t['slug']], $t);
        }
        Template::renumber();
    }
}
