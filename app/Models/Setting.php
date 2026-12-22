<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;
use Illuminate\Support\Facades\Cache;

class Setting extends Model
{
    protected $primaryKey = 'key';
    public $incrementing = false;
    protected $keyType = 'string';
    protected $guarded = [];
    protected $casts = ['value' => 'array'];

    public static function get(string $key, $default = null)
    {
        $all = Cache::rememberForever('shafwah.settings', fn () => static::all()->pluck('value', 'key')->all());

        return $all[$key] ?? $default;
    }

    public static function put(string $key, $value): void
    {
        static::updateOrCreate(['key' => $key], ['value' => $value]);
        Cache::forget('shafwah.settings');
    }

    /** Harga kalkulator Full Custom. base = 0 berarti kalkulator disembunyikan. */
    public static function customPricing(): array
    {
        return array_replace([
            'base' => 0,
            'per_revision' => 0,
            'free_revisions' => 3,
            'features' => [],   // [{name, price}]
        ], (array) static::get('custom_pricing', []));
    }
}
