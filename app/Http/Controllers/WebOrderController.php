<?php

namespace App\Http\Controllers;

use App\Models\Order;
use App\Support\Uploads;
use Illuminate\Http\Request;
use Illuminate\Validation\Rule;

/** Pemesanan website sekolah & perusahaan lewat website. Isi paket, desain, dan halaman ada di config/jasa.php. */
class WebOrderController extends Controller
{
    /** Form pesan desain siap pakai: /website-sekolah/pesan?desain=Bold Navy and Gold&paket=Gold */
    public function create(Request $request, string $jasa)
    {
        $cfg = config('jasa.'.$jasa);
        $pilih = fn (string $k, array $ada) => in_array($request->query($k), $ada, true) ? $request->query($k) : $ada[0];

        return view('public.order-web', [
            'kode' => $jasa,
            'jasa' => $cfg,
            'custom' => false,
            'desain' => $pilih('desain', array_keys($cfg['desain'])),
            'paket' => $pilih('paket', array_keys($cfg['paket'])),
            'halaman' => [],
        ]);
    }

    public function store(Request $request, string $jasa)
    {
        $cfg = config('jasa.'.$jasa);
        $v = $request->validate($this->kontak() + [
            'desain' => ['required', Rule::in(array_keys($cfg['desain']))],
            'paket' => ['required', Rule::in(array_keys($cfg['paket']))],
            'halaman' => 'required|array',
            'halaman.*' => Rule::in($cfg['halaman']),
        ], $this->pesan($cfg));

        $harga = Order::angka($cfg['paket'][$v['paket']]['harga']);
        $order = Order::create([
            'service' => $jasa,
            'type' => 'template',
            'status' => 'menunggu_dp',
            'org_name' => $v['org_name'],
            'customer_name' => $v['customer_name'],
            'customer_wa' => $v['customer_wa'],
            'customer_email' => $v['customer_email'] ?? null,
            'data' => ['paket' => $v['paket'], 'desain' => $v['desain'], 'halaman' => self::halaman($jasa, $v['paket'], $v['halaman'])],
            'price' => $harga,
            'extra_fee' => empty($cfg['terpisah']) ? 0 : Order::angka($cfg['paket'][$v['paket']]['tahunan']), // domain + hosting tahun pertama
            'dp_amount' => Order::computeDp($harga),
        ]);

        return redirect()->route('client.show', $order->token)
            ->with('ok', 'Pesanan '.$order->code.' berhasil dibuat. Simpan tautan halaman ini, karena ini halaman pribadi Anda untuk mengurus pesanan.');
    }

    /** Form Full Custom: /website-sekolah/custom?halaman[]=Beranda */
    public function customCreate(Request $request, string $jasa)
    {
        $cfg = config('jasa.'.$jasa);
        $dipilih = array_values(array_intersect($cfg['halaman'], array_filter((array) $request->query('halaman', []), 'is_string')));

        return view('public.order-web', [
            'kode' => $jasa,
            'jasa' => $cfg,
            'custom' => true,
            'desain' => null,
            'paket' => null,
            'halaman' => $dipilih ?: array_slice($cfg['halaman'], 0, $cfg['tercentang']),
        ]);
    }

    public function customStore(Request $request, string $jasa)
    {
        $cfg = config('jasa.'.$jasa);
        $v = $request->validate($this->kontak() + [
            'custom_brief' => 'required|string|max:3000',
            'halaman' => 'required|array',
            'halaman.*' => Rule::in($cfg['halaman']),
            'refs' => 'nullable|array|max:5',
            'refs.*' => 'image|max:5120',
        ], $this->pesan($cfg));

        $order = Order::create([
            'service' => $jasa,
            'type' => 'custom',
            'status' => 'konsultasi',
            'org_name' => $v['org_name'],
            'customer_name' => $v['customer_name'],
            'customer_wa' => $v['customer_wa'],
            'customer_email' => $v['customer_email'] ?? null,
            'custom_brief' => $v['custom_brief'],
            'data' => ['paket' => null, 'desain' => null, 'halaman' => self::halaman($jasa, null, $v['halaman'])],
        ]);
        $refs = [];
        foreach ((array) $request->file('refs', []) as $f) {
            $refs[] = Uploads::image($f, 'orders/'.$order->code.'/referensi', 1800);
        }
        $order->update(['custom_refs' => $refs]);

        return redirect()->route('client.show', $order->token)
            ->with('ok', 'Permintaan Full Custom terkirim. Simpan tautan halaman ini. Kami akan menghubungi Anda lewat WhatsApp dengan penawaran harga.');
    }

    /** Halaman sesuai paket: yang khusus paket lain dibuang, lalu dibatasi kuota. Tanpa paket (Full Custom) = bebas. */
    public static function halaman(string $jasa, ?string $paket, array $dipilih): array
    {
        $cfg = config('jasa.'.$jasa);
        $boleh = array_values(array_intersect($cfg['halaman'], $dipilih));
        if (! $paket) {
            return $boleh;
        }
        $boleh = array_values(array_filter($boleh, fn ($h) => ! isset($cfg['khusus'][$h]) || in_array($paket, $cfg['khusus'][$h], true)));

        return array_slice($boleh, 0, $cfg['paket'][$paket]['halaman'] ?? null);
    }

    /** Simpan materi website (dipakai klien & admin). */
    public static function simpanMateri(Order $order, Request $request): void
    {
        $v = $request->validate([
            'domain' => 'nullable|string|max:120',
            'telepon' => 'nullable|string|max:60',
            'email' => 'nullable|string|max:120',
            'alamat' => 'nullable|string|max:500',
            'medsos' => 'nullable|string|max:500',
            'profil' => 'nullable|string|max:8000',
            'drive' => 'nullable|url:http,https|max:300',
            'catatan' => 'nullable|string|max:3000',
            'logo' => 'nullable|image|max:5120',
            'foto' => 'nullable|array|max:10',
            'foto.*' => 'image|max:8192',
            'hapus_foto' => 'nullable|array',
            'hapus_foto.*' => 'string',
        ], ['drive.url' => 'Link folder harus diawali https://', 'foto.max' => 'Maksimal 10 foto sekali kirim.']);

        $data = $order->data ?? [];
        $lama = $data['materi'] ?? [];
        $materi = collect($v)->except('logo', 'foto', 'hapus_foto')->all();
        $materi['logo'] = $lama['logo'] ?? null;
        $materi['foto'] = $lama['foto'] ?? [];
        $dir = 'orders/'.$order->code.'/materi';

        foreach (array_intersect($materi['foto'], $v['hapus_foto'] ?? []) as $hapus) {
            Uploads::delete($hapus);
            $materi['foto'] = array_values(array_diff($materi['foto'], [$hapus]));
        }
        if ($request->hasFile('logo')) {
            Uploads::delete($materi['logo']);
            $materi['logo'] = Uploads::file($request->file('logo'), $dir); // file asli, supaya latar transparan tidak hilang
        }
        foreach ((array) $request->file('foto', []) as $f) {
            if (count($materi['foto']) < 30) {
                $materi['foto'][] = Uploads::image($f, $dir, 2000);
            }
        }
        $data['materi'] = $materi;
        $order->update(['data' => $data]);
    }

    private function kontak(): array
    {
        return [
            'org_name' => 'required|string|max:120',
            'customer_name' => 'required|string|max:80',
            'customer_wa' => ['required', 'string', 'max:20', 'regex:/^[0-9+\s-]{8,20}$/'],
            'customer_email' => 'nullable|email|max:120',
        ];
    }

    private function pesan(array $cfg): array
    {
        return [
            'org_name.required' => 'Nama '.$cfg['sebutan'].' belum diisi.',
            'customer_wa.regex' => 'Nomor WhatsApp tidak valid.',
            'halaman.required' => 'Pilih minimal satu halaman.',
            'refs.max' => 'Maksimal 5 gambar referensi.',
        ];
    }
}
