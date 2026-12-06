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
            ['name' => 'Admin Samawa', 'password' => env('ADMIN_PASSWORD', 'samawa123'), 'is_admin' => true],
        );

        $this->call(PackageSeeder::class);

        foreach (json_decode(file_get_contents(__DIR__.'/data/templates.json'), true) as $t) {
            Template::updateOrCreate(['slug' => $t['slug']], $t);
        }
    }
}
