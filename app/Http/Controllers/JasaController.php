<?php

namespace App\Http\Controllers;

use App\Models\Package;
use App\Models\Template;
use App\Support\Fmt;

/** Halaman depan shafwah.id dan halaman jasa website. Isinya diatur di config/jasa.php. */
class JasaController extends Controller
{
    /** shafwah.id: pilihan semua jasa. */
    public function portal()
    {
        $aktif = Template::where('is_active', true)->orderBy('sort')->orderBy('id');

        return view('public.portal', [
            'contoh' => (clone $aktif)->where('slug', 'white-peony')->first() ?? $aktif->first(),
            'hargaUndangan' => Package::where('is_active', true)->orderBy('sort')->first()?->priceLabel(),
            'sekolah' => config('jasa.sekolah'),
            'perusahaan' => config('jasa.perusahaan'),
        ]);
    }

    public function caraOrder()
    {
        return view('public.cara-order', $this->ringkasan());
    }

    public function bantuan()
    {
        return view('public.bantuan', $this->ringkasan());
    }

    /** Harga dan paket terkini untuk halaman Cara Order dan Bantuan. */
    private function ringkasan(): array
    {
        return [
            'paketUndangan' => Package::where('is_active', true)->orderBy('sort')->get(),
            'sekolah' => config('jasa.sekolah'),
            'perusahaan' => config('jasa.perusahaan'),
            'dp' => config('shafwah.dp_percent'),
            'wa' => Fmt::waLink(config('shafwah.admin_wa'), 'Halo admin Shafwah, saya butuh bantuan.'),
        ];
    }

    public function sekolah()
    {
        return $this->jasa('sekolah');
    }

    public function perusahaan()
    {
        return $this->jasa('perusahaan');
    }

    private function jasa(string $kode)
    {
        $nomor = config('shafwah.admin_wa');

        return view('jasa.'.$kode, [
            'jasa' => config('jasa.'.$kode),
            'wa' => Fmt::waLink($nomor),
            'tautan' => fn (string $pesan) => Fmt::waLink($nomor, $pesan),
        ]);
    }
}
