<?php

namespace App\Http\Controllers\Admin;

use App\Http\Controllers\Controller;
use App\Models\Setting;
use Illuminate\Http\Request;

class SettingController extends Controller
{
    public function custom()
    {
        return view('admin.custom-pricing', ['p' => Setting::customPricing()]);
    }

    public function customUpdate(Request $request)
    {
        $v = $request->validate([
            'base' => 'required|integer|min:0',
            'per_revision' => 'required|integer|min:0',
            'free_revisions' => 'required|integer|min:0|max:30',
            'features' => 'array',
            'features.*.name' => 'nullable|string|max:60',
            'features.*.price' => 'nullable|integer|min:0',
        ]);
        $features = collect($v['features'] ?? [])
            ->filter(fn ($f) => trim((string) ($f['name'] ?? '')) !== '')
            ->map(fn ($f) => ['name' => trim($f['name']), 'price' => (int) ($f['price'] ?? 0)])
            ->values()->all();
        Setting::put('custom_pricing', ['base' => (int) $v['base'], 'per_revision' => (int) $v['per_revision'], 'free_revisions' => (int) $v['free_revisions'], 'features' => $features]);

        return back()->with('ok', $v['base'] > 0 ? 'Harga Full Custom disimpan. Kalkulator tampil di halaman depan.' : 'Disimpan. Kalkulator disembunyikan karena harga dasar masih 0.');
    }
}
