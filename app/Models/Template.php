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
