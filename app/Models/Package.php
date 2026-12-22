<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

class Package extends Model
{
    protected $guarded = [];

    protected $casts = ['features' => 'array', 'is_active' => 'boolean'];

    public function has(string $feature): bool
    {
        return (bool) ($this->features[$feature] ?? false);
    }

    /** Section yang boleh dipilih di paket ini (sesuai fitur). */
    public function availableSections(): array
    {
        return collect(config('shafwah.sections'))
            ->filter(fn ($s) => empty($s['feature']) || $this->has($s['feature']))
            ->all();
    }

    /** Kuota efektif: null = semua section yang tersedia. */
    public function effectiveQuota(): int
    {
        $all = count($this->availableSections());

        return $this->section_quota ? min($this->section_quota, $all) : $all;
    }

    public function priceLabel(): string
    {
        return 'Rp'.number_format($this->price / 1000, 0, ',', '.').'rb';
    }

    public function featureList(): array
    {
        $f = [];
        $f[] = $this->section_quota && $this->section_quota < count(config('shafwah.sections'))
            ? $this->section_quota.' section pilihan' : 'Semua section';
        if ($this->has('backsong')) $f[] = 'Backsong + tombol play';
        if ($this->has('pdf')) $f[] = 'Versi PDF/JPG/PNG untuk keperluan cetak';
        if ($this->has('rsvp')) $f[] = $this->has('rsvp_table') ? 'RSVP + tabel rekap' : 'RSVP masuk ke WhatsApp';
        if ($this->has('animation')) $f[] = 'Ornamen animasi hidup';
        if ($this->has('video')) $f[] = 'Versi video';
        $f[] = $this->revision_quota.'x free revisi';
        $f[] = 'Tayang '.self::durationLabel($this->active_days);

        return $f;
    }

    public static function durationLabel(int $days): string
    {
        return $days % 30 === 0 ? ($days / 30).' bulan' : $days.' hari';
    }
}
