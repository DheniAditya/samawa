<?php

namespace Database\Seeders;

use App\Models\Package;
use Illuminate\Database\Seeder;

class PackageSeeder extends Seeder
{
    public function run(): void
    {
        $base = ['backsong' => true, 'pdf' => true, 'rsvp' => false, 'rsvp_table' => false, 'animation' => false, 'video' => false];

        $rows = [
            ['code' => 'bronze', 'name' => 'Bronze', 'price' => 100000, 'section_quota' => 8, 'revision_quota' => 3, 'active_days' => 30,
                'features' => $base],
            ['code' => 'silver', 'name' => 'Silver', 'price' => 150000, 'section_quota' => 10, 'revision_quota' => 6, 'active_days' => 60,
                'features' => [...$base, 'rsvp' => true]],
            ['code' => 'gold', 'name' => 'Gold', 'price' => 200000, 'section_quota' => null, 'revision_quota' => 10, 'active_days' => 90,
                'features' => [...$base, 'rsvp' => true]],
            ['code' => 'platinum', 'name' => 'Platinum', 'price' => 300000, 'section_quota' => null, 'revision_quota' => 10, 'active_days' => 90,
                'features' => [...$base, 'rsvp' => true, 'rsvp_table' => true, 'animation' => true]],
            ['code' => 'ruby', 'name' => 'Ruby', 'price' => 400000, 'section_quota' => null, 'revision_quota' => 10, 'active_days' => 90,
                'features' => [...$base, 'rsvp' => true, 'rsvp_table' => true, 'animation' => true, 'video' => true]],
        ];

        foreach ($rows as $i => $r) {
            Package::updateOrCreate(['code' => $r['code']], $r + ['sort' => $i + 1]);
        }
    }
}
