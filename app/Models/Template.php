<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;
use Illuminate\Support\Facades\DB;

class Template extends Model
{
    protected $guarded = [];

    protected $casts = ['theme' => 'array', 'detected' => 'array', 'tags' => 'array', 'corners' => 'array', 'is_active' => 'boolean'];

    public function getRouteKeyName(): string
    {
        return 'slug';
    }

    public function orders()
    {
        return $this->hasMany(Order::class);
    }

    /** Rapikan nomor urut katalog jadi 1, 2, 3, … tanpa ganda. Bila ada nomor kembar, yang terakhir diubah didahulukan. */
    public static function renumber(): void
    {
        $rows = static::query()->orderBy('sort')->orderByDesc('updated_at')->orderBy('id')->get(['id', 'sort']);
        foreach ($rows as $i => $t) {
            if ((int) $t->sort !== $i + 1) {
                static::whereKey($t->id)->toBase()->update(['sort' => $i + 1]);
            }
        }
    }

    /** Pindahkan desain ke nomor urut tertentu; desain yang tertimpa dan sesudahnya bergeser. Mengembalikan nomor akhirnya. */
    public function moveTo(int $position): int
    {
        return DB::transaction(function () use ($position) {
            static::renumber();
            $ids = static::query()->whereKeyNot($this->id)->orderBy('sort')->pluck('id')->all();
            $position = max(1, min($position, count($ids) + 1));
            array_splice($ids, $position - 1, 0, [$this->id]);
            foreach ($ids as $i => $id) {
                static::whereKey($id)->where('sort', '!=', $i + 1)->toBase()->update(['sort' => $i + 1]);
            }
            $this->sort = $position;
            $this->syncOriginalAttribute('sort');

            return $position;
        });
    }

    public function hasLiveOrnaments(): bool
    {
        return (bool) $this->orn_path;
    }

    public function tagList(): array
    {
        return array_values(array_filter((array) $this->tags));
    }

    /** Teks "#floral #islami" -> ['floral', 'islami'] */
    public static function parseTags(?string $text): array
    {
        preg_match_all('/#?([\p{L}\p{N}][\p{L}\p{N}_-]*)/u', mb_strtolower((string) $text), $m);

        return array_values(array_unique(array_slice($m[1], 0, 12)));
    }

    public function asset(?string $path): ?string
    {
        return $path ? asset($path) : null;
    }

    public function t(string $key, $default = null)
    {
        return data_get($this->theme, $key, $default);
    }

    /** Pengaturan cover berlatar foto mempelai (lihat App\Support\CoupleCover), null untuk desain biasa. */
    public function couple(): ?array
    {
        $c = $this->t('cover.couple');

        return is_array($c) && ! empty($c['kind']) ? $c : null;
    }

    /** Pilihan gaya isi section (Admin → Edit tema). */
    public const SEC_OPTIONS = [
        'band' => ['art' => 'Artwork cover', 'photo' => 'Foto cover + panel kaca', 'pattern' => 'Pola + panel', 'duo' => 'Foto mempelai', 'none' => 'Tanpa'],
        'head' => ['classic' => 'Klasik', 'script' => 'Tulisan tangan', 'framed' => 'Berbingkai garis', 'stacked' => 'Garis kiri-kanan', 'badge' => 'Label pil'],
        'divider' => ['diamond' => 'Belah ketupat', 'leaf' => 'Daun', 'flower' => 'Bunga', 'rings' => 'Cincin', 'heart' => 'Hati', 'star' => 'Bintang', 'sun' => 'Matahari/daisy', 'wave' => 'Ombak', 'cloud' => 'Awan', 'parang' => 'Parang', 'line' => 'Garis saja'],
        'edge' => ['none' => 'Lurus', 'wave' => 'Gelombang', 'scallop' => 'Kerang', 'arch' => 'Lengkung', 'cloud' => 'Awan', 'zigzag' => 'Zigzag', 'torn' => 'Kertas sobek', 'hill' => 'Bukit'],
        'bg' => ['plain' => 'Polos', 'paper' => 'Kertas', 'wash' => 'Sapuan warna', 'dots' => 'Titik', 'lines' => 'Garis buku', 'soft' => 'Pola samar'],
    ];

    /** Gaya isi section, diturunkan dari cover (theme.sec) + nilai bawaan. */
    public function sec(): array
    {
        $s = array_merge([
            'band' => 'art', 'bands' => ['ayat', 'terimakasih'], 'head' => 'classic', 'divider' => 'diamond',
            'edge' => 'none', 'bg' => 'plain', 'alt_dark' => false, 'panel' => 'rect',
        ], $this->theme['sec'] ?? []);
        if ($s['band'] === 'pattern' && empty($s['img'])) {
            $s['band'] = 'art';
        }
        if ($s['band'] === 'duo' && ! $this->couple()) {
            $s['band'] = 'art';
        }
        if ($s['band'] !== 'pattern') {
            $s['img'] = $this->cover_path;
            $s['img_m'] = $this->cover_m_path ?: $this->cover_path;
            if ($s['bg'] === 'soft') {
                $s['bg'] = 'plain';
            }
        } else {
            $s['img_m'] = $s['img_m'] ?? $s['img'];
        }
        // desain berfoto asli: foto cover menjadi latar semua section
        $s['photo_all'] = ! empty($s['photo_all']) && $s['band'] === 'photo';
        if ($s['photo_all']) {
            $s['bands'] = array_values(array_diff(array_keys(config('shafwah.sections')), ['cover']));
        }
        if ($s['band'] === 'none' || ! $s['img']) {
            $s['band'] = 'none';
            $s['bands'] = [];
        }

        return $s;
    }

    /** Font Google yang perlu dimuat. */
    public function fontFamilies(): array
    {
        return array_values(array_unique(array_filter([
            $this->t('fonts.heading'), $this->t('fonts.body'), $this->t('fonts.script'), 'Amiri',
        ])));
    }

    public function googleFontsUrl(): string
    {
        $q = collect($this->fontFamilies())
            ->map(fn ($f) => 'family='.str_replace(' ', '+', $f).':ital,wght@0,400;0,500;0,600;0,700;1,400')
            ->implode('&');

        return 'https://fonts.googleapis.com/css2?'.$q.'&display=swap';
    }

    /** Set foto contoh (demo) yang senada dengan warna tema. Bisa dipaksa lewat theme.photo_set. */
    public const PHOTO_SETS = [
        'blue' => ['w-daisy-lilac', 'm-sea-glasses', 'w-mum-mint', 'm-blazer-city'],
        'green' => ['w-aodai-green', 'm-grey-garden', 'w-crown-sage', 'm-tux-garden'],
        'sage' => ['w-mum-mint', 'm-tux-garden', 'w-lily-field', 'm-blazer-city'],
        'warm' => ['w-daisy-warm', 'm-grey-garden', 'w-daisy-sun', 'm-tux-garden'],
        'pink' => ['w-pink-bouquet', 'm-tux-garden', 'w-daisy-lilac', 'm-blazer-city'],
        'neutral' => ['w-lily-field', 'm-blazer-city', 'w-crown-sage', 'm-tux-garden'],
    ];

    public function photoSet(): string
    {
        $set = $this->t('photo_set');
        if ($set && isset(self::PHOTO_SETS[$set])) {
            return $set;
        }
        $hex = ltrim((string) ($this->t('colors.primary') ?: '#888888'), '#');
        if (strlen($hex) !== 6) {
            return 'neutral';
        }
        [$r, $g, $b] = array_map(fn ($i) => hexdec(substr($hex, $i, 2)) / 255, [0, 2, 4]);
        $max = max($r, $g, $b);
        $min = min($r, $g, $b);
        $d = $max - $min;
        $l = ($max + $min) / 2;
        $sat = $d == 0 ? 0 : $d / (1 - abs(2 * $l - 1));
        if ($sat < 0.15 || $d < 0.06) {
            return 'neutral';
        }
        $h = match (true) {
            $max == $r => 60 * fmod((($g - $b) / $d), 6),
            $max == $g => 60 * ((($b - $r) / $d) + 2),
            default => 60 * ((($r - $g) / $d) + 4),
        };
        $h = $h < 0 ? $h + 360 : $h;

        return match (true) {
            $h < 18 || $h >= 330 => 'pink',
            $h < 58 => 'warm',
            $h < 150 => 'green',
            $h < 195 => 'sage',
            $h < 262 => 'blue',
            default => 'pink',
        };
    }

    /** ['wanita' => path, 'pria' => path, 'galeri' => [6 path]] */
    public function demoPhotos(): array
    {
        if ($d = $this->t('demo')) {
            return ['wanita' => $d['wanita'], 'pria' => $d['pria'], 'galeri' => $d['galeri']];
        }
        [$w, $m, $w2, $m2] = self::PHOTO_SETS[$this->photoSet()];
        $p = fn ($n) => "img/demo/{$n}.jpg";

        return [
            'wanita' => $p($w),
            'pria' => $p($m),
            'galeri' => [$p($w), $p($m), 'img/demo/g1.jpg', $p($w2), 'img/demo/g6.jpg', $p($m2)],
        ];
    }
}
