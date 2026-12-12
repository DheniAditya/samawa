<?php

namespace App\Http\Controllers\Admin;

use App\Http\Controllers\Controller;
use App\Models\Package;
use Illuminate\Http\Request;

class PackageController extends Controller
{
    public const FEATURES = ['backsong' => 'Backsong', 'pdf' => 'Versi PDF/JPG/PNG untuk keperluan cetak', 'rsvp' => 'RSVP', 'rsvp_table' => 'Tabel rekap RSVP', 'animation' => 'Animasi ornamen', 'video' => 'Versi video'];

    public function index()
    {
        return view('admin.packages', ['packages' => Package::orderBy('sort')->get()]);
    }

    public function update(Request $request, Package $package)
    {
        $v = $request->validate([
            'name' => 'required|string|max:40',
            'price' => 'required|integer|min:0',
            'section_quota' => 'nullable|integer|min:2|max:11',
            'revision_quota' => 'required|integer|min:0|max:50',
            'active_days' => 'required|integer|min:1|max:730',
            'features' => 'array',
        ]);
        $features = [];
        foreach (array_keys(self::FEATURES) as $f) {
            $features[$f] = in_array($f, $v['features'] ?? [], true);
        }
        $package->update([...$v, 'features' => $features, 'is_active' => $request->boolean('is_active')]);

        return back()->with('ok', 'Paket '.$package->name.' disimpan. Harga baru berlaku untuk pesanan berikutnya.');
    }
}
