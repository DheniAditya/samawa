<?php

namespace App\Http\Controllers\Admin;

use App\Http\Controllers\Controller;
use App\Http\Controllers\SiteController;
use App\Models\Order;
use App\Models\Package;
use App\Models\Template;
use App\Services\SvgImporter;
use Illuminate\Http\Request;
use Illuminate\Support\Str;

class TemplateController extends Controller
{
    public const CARDS = ['rounded' => 'Membulat', 'pill' => 'Lengkung atas-bawah (pill)', 'square' => 'Kotak', 'double' => 'Bingkai ganda', 'outline' => 'Garis tepi', 'cloud' => 'Awan / tangan'];
    public const PHOTOS = ['circle' => 'Lingkaran', 'pill' => 'Lengkung atas-bawah (pill)', 'rounded' => 'Membulat', 'square' => 'Kotak'];
    public const FONTS = ['Cormorant Garamond', 'Playfair Display', 'Gelasio', 'EB Garamond', 'IM Fell English', 'Lora', 'Quicksand', 'Montserrat', 'Poppins', 'Jost', 'Great Vibes', 'Pinyon Script', 'Allura', 'Sacramento', 'Parisienne', 'Caveat', 'Dancing Script'];

    public function index()
    {
        return view('admin.templates.index', [
            'templates' => Template::withCount(['orders as active_count' => fn ($q) => $q->where('status', 'aktif')])->orderBy('sort')->orderBy('id')->get(),
            'packages' => Package::orderBy('sort')->get(),
        ]);
    }

    public function create()
    {
        return view('admin.templates.create');
    }

    public function store(Request $request, SvgImporter $importer)
    {
        $v = $request->validate([
            'name' => 'required|string|max:80',
            'category' => 'required|string|max:40',
            'description' => 'nullable|string|max:300',
            'tags' => 'nullable|string|max:300',
            'file' => 'required|file|max:20480|mimes:svg,jpg,jpeg,png,webp',
            'file_m' => 'nullable|file|max:20480|mimes:svg,jpg,jpeg,png,webp',
            'cover_height' => 'nullable|integer|min:300|max:3000',
            'cover_height_m' => 'nullable|integer|min:300|max:3000',
            'focus_x' => 'nullable|integer|min:0|max:100',
        ], ['file.mimes' => 'Gunakan file SVG (disarankan), JPG, atau PNG. PDF belum didukung.', 'file_m.mimes' => 'File versi HP: gunakan SVG, JPG, atau PNG.']);

        $slug = Str::slug($v['name']);
        $base = $slug;
        $i = 2;
        while (Template::where('slug', $slug)->exists()) {
            $slug = $base.'-'.$i++;
        }

        $file = $request->file('file');
        try {
            $r = $importer->import($file->getRealPath(), $slug, [
                'original_name' => $file->getClientOriginalName(),
                'cover_height' => $v['cover_height'] ?? null,
                'focus_x' => $v['focus_x'] ?? 50,
            ]);
        } catch (\RuntimeException $e) {
            return back()->withInput()->with('err', $e->getMessage());
        }
        $mob = [];
        if ($fm = $request->file('file_m')) {
            try {
                $mob = $importer->import($fm->getRealPath(), $slug, ['original_name' => $fm->getClientOriginalName(), 'cover_height' => $v['cover_height_m'] ?? 900, 'suffix' => '-m']);
            } catch (\RuntimeException $e) {
                return back()->withInput()->with('err', 'File versi HP: '.$e->getMessage());
            }
        }
        // simpan file asli untuk arsip
        @mkdir(public_path("templates/$slug"), 0775, true);
        $file->move(public_path("templates/$slug"), 'source.'.strtolower($file->getClientOriginalExtension()));

        $t = Template::create([
            'name' => $v['name'],
            'slug' => $slug,
            'category' => $v['category'],
            'description' => $v['description'] ?? null,
            'source_path' => "templates/$slug/source.".strtolower($file->getClientOriginalExtension()),
            'cover_path' => $r['cover_path'],
            'thumb_path' => $mob['thumb_path'] ?? $r['thumb_path'],
            'tile_path' => $r['tile_path'],
            'cover_m_path' => $mob['cover_path'] ?? null,
            'bg_m_path' => $mob['bg_path'] ?? null,
            'orn_m_path' => $mob['orn_path'] ?? null,
            'bg_path' => $r['bg_path'] ?? null,
            'orn_path' => $r['orn_path'] ?? null,
            'tags' => Template::parseTags($v['tags'] ?? ''),
            'detected' => $r['detected'],
            'theme' => $this->themeFromDetected($r['detected'], (int) ($v['focus_x'] ?? 50)),
            'sort' => (int) Template::max('sort') + 1,
        ]);

        return redirect()->route('admin.templates.edit', $t)->with('ok', 'Desain diunggah. Warna dan font sudah ditebak dari file, silakan rapikan temanya lalu cek demo.');
    }

    /** Tebakan tema awal dari palet & font desain. */
    private function themeFromDetected(array $det, int $focusX): array
    {
        $pal = $det['palette'] ?? [];
        $lum = function ($hex) {
            [$r, $g, $b] = sscanf($hex, '#%02x%02x%02x');

            return 0.2126 * $r + 0.7152 * $g + 0.0722 * $b;
        };
        $sat = function ($hex) {
            [$r, $g, $b] = sscanf($hex, '#%02x%02x%02x');

            return max($r, $g, $b) - min($r, $g, $b);
        };
        $light = array_values(array_filter($pal, fn ($c) => $lum($c) > 200));
        $dark = array_values(array_filter($pal, fn ($c) => $lum($c) < 90));
        $vivid = $pal;
        usort($vivid, fn ($a, $b) => $sat($b) <=> $sat($a));
        $fonts = array_values($det['font_map'] ?? []);
        $known = array_values(array_intersect($fonts, self::FONTS));
        $script = array_values(array_intersect($known, ['Great Vibes', 'Pinyon Script', 'Allura', 'Sacramento', 'Parisienne', 'Caveat', 'Dancing Script']));
        $plain = array_values(array_diff($known, $script));

        return [
            'dark' => false,
            'colors' => [
                'bg' => $light[0] ?? '#FFFFFF', 'alt' => $light[1] ?? '#F7F5F0', 'surface' => '#FFFFFF',
                'text' => $dark[0] ?? '#2B2B2B', 'muted' => '#6B6B6B',
                'primary' => $dark[1] ?? ($dark[0] ?? '#333333'), 'on_primary' => '#FFFFFF',
                'accent' => $vivid[0] ?? '#B39B72', 'line' => $light[2] ?? '#DDDDDD',
            ],
            'fonts' => ['heading' => $plain[0] ?? 'Cormorant Garamond', 'script' => $script[0] ?? 'Great Vibes', 'body' => $plain[1] ?? 'Montserrat'],
            'title' => 'heading', 'title_italic' => false, 'card' => 'rounded', 'photo' => 'circle',
            'cover' => ['layout' => 'center', 'focus_x' => $focusX, 'text_y' => 50, 'overlay' => 'none', 'text_color' => $dark[0] ?? '#2B2B2B', 'backdrop' => $det['center_color'] ?? ''],
        ];
    }

    public function edit(Template $template)
    {
        return view('admin.templates.edit', ['t' => $template]);
    }

    public function update(Request $request, Template $template, SvgImporter $importer)
    {
        $hex = 'regex:/^#[0-9A-Fa-f]{6}$/';
        $v = $request->validate([
            'name' => 'required|string|max:80',
            'category' => 'required|string|max:40',
            'description' => 'nullable|string|max:300',
            'tags' => 'nullable|string|max:300',
            'sort' => 'nullable|integer|min:1',
            'theme.colors.*' => ['required', $hex],
            'theme.fonts.heading' => 'required|string|max:60',
            'theme.fonts.script' => 'required|string|max:60',
            'theme.fonts.body' => 'required|string|max:60',
            'theme.title' => 'required|in:heading,script',
            'theme.card' => 'required|in:'.implode(',', array_keys(self::CARDS)),
            'theme.photo' => 'required|in:'.implode(',', array_keys(self::PHOTOS)),
            'theme.photo_set' => 'nullable|in:'.implode(',', array_keys(Template::PHOTO_SETS)),
            'theme.cover.layout' => 'required|in:center,left',
            'theme.cover.focus_x' => 'required|integer|min:0|max:100',
            'theme.cover.text_y' => 'required|integer|min:20|max:85',
            'theme.cover.overlay' => 'required|in:none,light,dark',
            'theme.cover.text_color' => ['required', $hex],
            'theme.cover.backdrop' => ['nullable', $hex],
            'theme.cover.couple.bg' => ['nullable', $hex],
            'theme.cover.couple.btn' => ['nullable', $hex],
            'theme.cover.couple.btn_fg' => ['nullable', $hex],
            'theme.tile_on' => 'nullable|in:none,alt,all',
            'theme.sec.band' => 'nullable|in:'.implode(',', array_keys(Template::SEC_OPTIONS['band'])),
            'theme.sec.bg' => 'nullable|in:'.implode(',', array_keys(Template::SEC_OPTIONS['bg'])),
            'theme.sec.head' => 'nullable|in:'.implode(',', array_keys(Template::SEC_OPTIONS['head'])),
            'theme.sec.divider' => 'nullable|in:'.implode(',', array_keys(Template::SEC_OPTIONS['divider'])),
            'theme.sec.edge' => 'nullable|in:'.implode(',', array_keys(Template::SEC_OPTIONS['edge'])),
            'theme.sec.accent_dark' => ['nullable', $hex],
            'theme.sec.bands' => 'nullable|array',
            'theme.sec.bands.*' => 'in:'.implode(',', array_keys(config('shafwah.sections'))),
            'cover_file' => 'nullable|file|max:20480|mimes:svg,jpg,jpeg,png,webp',
            'cover_height' => 'nullable|integer|min:300|max:3000',
            'cover_file_m' => 'nullable|file|max:20480|mimes:svg,jpg,jpeg,png,webp',
            'cover_height_m' => 'nullable|integer|min:300|max:3000',
            'theme.cover.m_text_y' => 'nullable|integer|min:15|max:85',
        ]);
        $theme = $v['theme'];
        $theme['dark'] = $request->boolean('theme.dark');
        $theme['cover']['focus_x'] = (int) $theme['cover']['focus_x'];
        $theme['cover']['text_y'] = (int) $theme['cover']['text_y'];
        if (isset($theme['cover']['m_text_y']) && $theme['cover']['m_text_y'] !== null && $theme['cover']['m_text_y'] !== '') {
            $theme['cover']['m_text_y'] = (int) $theme['cover']['m_text_y'];
        } else {
            unset($theme['cover']['m_text_y']);
        }
        $theme['cover']['shade'] = $request->boolean('use_shade');
        foreach (['thumb_text_y', 'm_pos', 'light'] as $keep) {
            if (isset($template->theme['cover'][$keep])) {
                $theme['cover'][$keep] = $template->theme['cover'][$keep];
            }
        }
        // desain berlatar foto mempelai: hanya warnanya yang bisa diubah dari form, tata letaknya dipertahankan
        $couple = array_filter($theme['cover']['couple'] ?? []);
        unset($theme['cover']['couple']);
        if ($old = $template->couple()) {
            $theme['cover']['couple'] = array_merge($old, array_map('strtoupper', $couple));
            foreach (['demo', 'people'] as $keep) {
                if ($template->t($keep)) {
                    $theme[$keep] = $template->t($keep);
                }
            }
        }
        $theme['cover']['backdrop'] = $request->boolean('use_backdrop') ? strtoupper((string) ($theme['cover']['backdrop'] ?? '')) : '';
        $theme['colors'] = array_map('strtoupper', $theme['colors']);
        $theme['title_italic'] = $request->boolean('theme.title_italic');
        if (empty($theme['photo_set'])) {
            unset($theme['photo_set']);
        }
        // gaya isi section: simpan pilihan form, pertahankan data aset (pola, panel) yang tidak ada di form
        $sec = array_merge($template->theme['sec'] ?? [], array_filter($v['theme']['sec'] ?? [], fn ($x) => $x !== null));
        $sec['bands'] = array_values($v['theme']['sec']['bands'] ?? []);
        $sec['alt_dark'] = $request->boolean('theme.sec.alt_dark');
        $sec['photo_all'] = $request->boolean('theme.sec.photo_all');
        if (! empty($sec['accent_dark'])) {
            $sec['accent_dark'] = strtoupper($sec['accent_dark']);
        }
        $theme['sec'] = $sec;

        $data = [
            'name' => $v['name'], 'category' => $v['category'], 'description' => $v['description'] ?? null,
            'theme' => $theme, 'is_active' => $request->boolean('is_active'),
            'tags' => Template::parseTags($v['tags'] ?? ''),
        ];
        if ($f = $request->file('cover_file')) {
            try {
                $r = $importer->import($f->getRealPath(), $template->slug, [
                    'original_name' => $f->getClientOriginalName(),
                    'cover_height' => $v['cover_height'] ?? null,
                    'focus_x' => $theme['cover']['focus_x'],
                ]);
            } catch (\RuntimeException $e) {
                return back()->with('err', $e->getMessage());
            }
            $data += ['cover_path' => $r['cover_path'], 'thumb_path' => $r['thumb_path'], 'detected' => $r['detected'],
                'bg_path' => $r['bg_path'] ?? null, 'orn_path' => $r['orn_path'] ?? null, 'corners' => null];
        }
        if ($fm = $request->file('cover_file_m')) {
            try {
                $mob = $importer->import($fm->getRealPath(), $template->slug, ['original_name' => $fm->getClientOriginalName(), 'cover_height' => $v['cover_height_m'] ?? 900, 'suffix' => '-m']);
            } catch (\RuntimeException $e) {
                return back()->with('err', 'File versi HP: '.$e->getMessage());
            }
            $data += ['cover_m_path' => $mob['cover_path'], 'bg_m_path' => $mob['bg_path'] ?? null, 'orn_m_path' => $mob['orn_path'] ?? null, 'thumb_path' => $mob['thumb_path']];
        }
        $template->update($data);

        // Nomor urut: desain yang tertimpa digeser, jadi tidak ada nomor ganda
        if (! empty($v['sort']) && (int) $v['sort'] !== (int) $template->sort) {
            $no = $template->moveTo((int) $v['sort']);

            return back()->with('ok', "Template disimpan. Sekarang di urutan $no, desain lain otomatis bergeser.");
        }

        return back()->with('ok', 'Template disimpan.');
    }

    /** Hapus template. Ditolak bila masih dipakai pesanan (sarankan nonaktifkan). */
    public function destroy(Template $template)
    {
        $used = $template->orders()->count();
        if ($used) {
            return back()->with('err', "Template {$template->name} masih dipakai $used pesanan, jadi tidak bisa dihapus. Nonaktifkan saja agar tidak tampil di katalog.");
        }
        $dir = public_path('templates/'.$template->slug);
        if (is_dir($dir) && str_starts_with(realpath($dir), realpath(public_path('templates')))) {
            \Illuminate\Support\Facades\File::deleteDirectory($dir);
        }
        $name = $template->name;
        $template->delete();
        Template::renumber();

        return redirect()->route('admin.templates.index')->with('ok', "Template $name dihapus.");
    }

    /** "Buat": admin membuat undangan untuk pesanan yang masuk lewat chat. */
    public function createOrder(Request $request, Template $template)
    {
        $v = $request->validate([
            'package' => 'required|exists:packages,code',
            'customer_name' => 'required|string|max:80',
            'customer_wa' => 'required|string|max:20',
            'dp_paid' => 'nullable|boolean',
        ]);
        $package = Package::where('code', $v['package'])->firstOrFail();
        $dpPaid = $request->boolean('dp_paid');
        $order = Order::create([
            'type' => 'template',
            'template_id' => $template->id,
            'package_id' => $package->id,
            'status' => $dpPaid ? 'pengisian_data' : 'menunggu_dp',
            'customer_name' => $v['customer_name'],
            'customer_wa' => $v['customer_wa'],
            'sections' => SiteController::normalizeSections($package, array_keys($package->availableSections())),
            'data' => Order::starterData(),
            'price' => $package->price,
            'dp_amount' => Order::computeDp($package->price),
            'dp_paid_at' => $dpPaid ? now() : null,
        ]);

        return redirect()->route('admin.orders.data', $order)->with('ok', 'Pesanan '.$order->code.' dibuat. Isi data undangannya di bawah.');
    }
}
