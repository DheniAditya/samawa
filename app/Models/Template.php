<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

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

    /** Pilihan gaya isi section (Admin → Edit tema). */
    public const SEC_OPTIONS = [
        'band' => ['art' => 'Artwork cover', 'photo' => 'Foto cover + panel kaca', 'pattern' => 'Pola + panel', 'none' => 'Tanpa'],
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
            $s['bands'] = array_values(array_diff(array_keys(config('samawa.sections')), ['cover']));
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
}
