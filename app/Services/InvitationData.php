<?php

namespace App\Services;

use App\Models\Order;
use App\Support\Fmt;
use App\Support\Uploads;
use Illuminate\Http\Request;
use Illuminate\Support\Str;
use Illuminate\Validation\Rule;
use Illuminate\Validation\ValidationException;

/** Menyimpan isian data undangan dari editor (dipakai klien dan admin). */
class InvitationData
{
    public const MAX_GALLERY = 12;

    public function save(Order $order, Request $request): void
    {
        $request->validate([
            'data' => 'array',
            'data.mempelai.wanita.nama' => 'nullable|string|max:120',
            'data.mempelai.pria.nama' => 'nullable|string|max:120',
            'data.acara.*.tanggal' => 'nullable|date',
            'data.acara.*.kota' => 'nullable|string|max:60',
            'data.musik.youtube' => 'nullable|string|max:300',
            'slug' => ['nullable', 'regex:/^[a-z0-9]+(?:-[a-z0-9]+)*$/', 'max:60',
                Rule::unique('orders', 'slug')->ignore($order->id), Rule::notIn(Order::reservedSlugs())],
            'photo_wanita' => 'nullable|image|max:8192',
            'photo_pria' => 'nullable|image|max:8192',
            'photo_cover' => 'nullable|image|max:8192',
            'data.cover.fokus.*.x' => 'nullable|integer|min:0|max:100',
            'data.cover.fokus.*.y' => 'nullable|integer|min:0|max:100',
            'data.cover.fokus.*.z' => 'nullable|integer|min:100|max:200',
            'galeri_new' => 'nullable|array',
            'galeri_new.*' => 'image|max:8192',
            'galeri_keep' => 'nullable|array',
        ], [
            'slug.regex' => 'Link undangan hanya boleh huruf kecil, angka, dan tanda strip.',
            'slug.unique' => 'Link undangan sudah dipakai, coba yang lain.',
            'slug.not_in' => 'Link undangan itu tidak bisa dipakai.',
            'galeri_new.*.image' => 'File galeri harus berupa gambar.',
        ]);

        $old = $order->data ?? [];
        $in = $this->clean($request->input('data', []));

        if (($yt = $in['musik']['youtube'] ?? null) && ! Fmt::youtubeId($yt)) {
            throw ValidationException::withMessages(['data.musik.youtube' => 'Link YouTube tidak dikenali. Salin link dari tombol Bagikan di YouTube.']);
        }

        // Baris berulang: buang yang kosong, urutkan ulang indeks
        foreach (['acara', 'story'] as $k) {
            $in[$k] = array_values(array_filter($in[$k] ?? [], fn ($r) => is_array($r) && array_filter($r)));
        }
        $in['gift']['rekening'] = array_values(array_filter($in['gift']['rekening'] ?? [], fn ($r) => is_array($r) && array_filter($r)));

        // Foto mempelai
        $dir = 'orders/'.$order->code;
        // desain berlatar foto mempelai menampilkan foto selayar penuh, jadi disimpan lebih besar
        $size = $order->template?->couple() ? 1600 : 1000;
        foreach (['wanita', 'pria'] as $who) {
            $in['mempelai'][$who]['foto'] = $old['mempelai'][$who]['foto'] ?? null;
            if ($request->boolean("remove_photo_$who")) {
                Uploads::delete($in['mempelai'][$who]['foto']);
                $in['mempelai'][$who]['foto'] = null;
            }
            if ($f = $request->file("photo_$who")) {
                Uploads::delete($in['mempelai'][$who]['foto']);
                $in['mempelai'][$who]['foto'] = Uploads::image($f, $dir, $size);
            }
        }

        // Foto berdua untuk cover (desain dengan satu foto)
        $in['cover']['foto'] = $old['cover']['foto'] ?? null;
        if ($request->boolean('remove_photo_cover')) {
            Uploads::delete($in['cover']['foto']);
            $in['cover']['foto'] = null;
        }
        if ($f = $request->file('photo_cover')) {
            Uploads::delete($in['cover']['foto']);
            $in['cover']['foto'] = Uploads::image($f, $dir, 2000);
        }

        // Galeri
        $current = $old['galeri'] ?? [];
        $keep = array_values(array_intersect($current, (array) $request->input('galeri_keep', [])));
        foreach (array_diff($current, $keep) as $gone) {
            Uploads::delete($gone);
        }
        foreach ((array) $request->file('galeri_new', []) as $f) {
            if (count($keep) >= self::MAX_GALLERY) {
                break;
            }
            $keep[] = Uploads::image($f, $dir.'/galeri', 1600);
        }
        $in['galeri'] = $keep;

        $order->data = array_replace_recursive($old, $in);
        // array_replace_recursive menggabungkan list; tulis ulang list secara utuh
        $data = $order->data;
        foreach (['acara', 'story', 'galeri'] as $k) {
            $data[$k] = $in[$k];
        }
        $data['gift']['rekening'] = $in['gift']['rekening'];
        $order->data = $data;

        if ($request->filled('slug')) {
            $order->slug = Str::lower($request->input('slug'));
        }
        $order->save();
    }

    private function clean(array $a): array
    {
        foreach ($a as $k => $v) {
            $a[$k] = is_array($v) ? $this->clean($v) : (is_string($v) ? trim($v) : $v);
        }

        return $a;
    }
}
