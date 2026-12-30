<?php

namespace App\Http\Controllers;

use Illuminate\Support\Facades\File;

/** Demo lengkap desain website sekolah dan perusahaan. Halamannya dibuat oleh tools/jasa/demo.py. */
class DemoController extends Controller
{
    public function show(string $jasa, string $desain, string $halaman = 'beranda')
    {
        $folder = resource_path('jasa/demo');
        $info = File::json("$folder/info.json")[$jasa][$desain] ?? abort(404);
        abort_unless(isset($info['halaman'][$halaman]), 404);

        $alamat = route('web.demo', [$jasa, $desain]);

        return view('jasa.demo', [
            'jasa' => $jasa,
            'info' => $info,
            'halaman' => $halaman,
            'alamat' => $alamat,
            'isi' => strtr(File::get("$folder/$jasa/$desain/$halaman.html"), [
                '@U@' => $alamat,
                '@F@' => asset('jasa/foto'),
            ]),
        ]);
    }
}
