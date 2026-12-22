<?php

namespace App\Support;

use App\Models\Order;
use App\Models\Template;

/**
 * Cover berlatar foto mempelai (theme.cover.couple). Foto diambil dari unggahan klien,
 * jadi cover tiap undangan memakai foto pasangannya sendiri. Foto contoh hanya untuk demo & katalog.
 *
 * Jenis (kind): joint = satu foto berdua, pill = wanita penuh + pria di kapsul,
 * split = dua foto bertemu di tengah, slant = dua foto dipisah garis miring, stamp = pria di perangko.
 */
class CoupleCover
{
    public const KINDS = ['joint' => 'Satu foto berdua', 'pill' => 'Foto penuh + kapsul', 'split' => 'Dua foto bertemu di tengah', 'slant' => 'Dua foto, garis miring', 'stamp' => 'Foto penuh + perangko'];

    /** @return array{kind:string,first:string,photos:array,cfg:array}|null */
    public static function make(Template $t, ?Order $order = null, bool $demo = true): ?array
    {
        $cfg = $t->couple();
        if (! $cfg) {
            return null;
        }
        $photos = [];
        foreach (['w' => 'wanita', 'm' => 'pria', 'j' => 'bersama'] as $k => $who) {
            $photos[$k] = $demo ? self::sample($t, $cfg, $k, $who) : self::client($order, $k, $who);
        }
        $first = $cfg['first'] ?? 'w';
        if ($cfg['kind'] === 'split' && ! $demo && $order?->d('mempelai.urutan') === 'pria') {
            $first = 'm'; // nama pria disebut dulu, jadi fotonya juga di depan
        }

        return ['kind' => $cfg['kind'], 'first' => $first, 'photos' => $photos, 'cfg' => $cfg];
    }

    private static function sample(Template $t, array $cfg, string $k, string $who): array
    {
        $demo = $t->t('demo', []);
        $src = $demo['cover_'.$who] ?? $demo[$who] ?? null;
        $p = $cfg['pos'][$k] ?? [];

        return self::photo($src, $p['p'] ?? '50% 30%', $p['l'] ?? null, (float) ($p['z'] ?? 1), $p['o'] ?? null);
    }

    private static function client(?Order $order, string $k, string $who): array
    {
        $src = $k === 'j'
            ? ($order?->d('cover.foto') ?? data_get($order?->data ?? [], 'galeri.0'))
            : $order?->d("mempelai.$who.foto");
        $f = (array) $order?->d("cover.fokus.$who", []);
        $pos = self::clamp($f['x'] ?? null, 0, 100, 50).'% '.self::clamp($f['y'] ?? null, 0, 100, $k === 'j' ? 50 : 20).'%';

        return self::photo($src, $pos, null, self::clamp($f['z'] ?? null, 100, 200, 100) / 100, $pos);
    }

    private static function photo(?string $src, string $pos, ?string $posL, float $zoom, ?string $origin): array
    {
        return [
            'src' => Fmt::img($src),
            'pos' => $pos,
            'style' => "--p:$pos;--pl:".($posL ?: $pos).";--z:$zoom;--o:".($origin ?: $pos),
        ];
    }

    private static function clamp($v, int $min, int $max, int $default): int
    {
        return is_numeric($v) ? (int) max($min, min($max, $v)) : $default;
    }

    /** Variabel CSS warna & ukuran. Nama panjang otomatis mengecil supaya tetap satu baris. */
    public static function vars(array $cc, Template $t, string $names): string
    {
        $c = $cc['cfg'];
        $k = round(max(0.42, min(1, 15 / max(1, mb_strlen($names)))), 3);
        $v = [
            'cc-bg' => $c['bg'], 'cc-strip' => $c['strip'] ?? $c['bg'], 'cc-fg' => $t->t('cover.text_color', '#ffffff'),
            'cc-btn' => $c['btn'], 'cc-btn-fg' => $c['btn_fg'], 'cc-r' => ($c['radius'] ?? 999).'px',
            'cc-fs' => $c['fs'] ?? 50, 'cc-fl' => $c['fs_l'] ?? 96, 'cc-k' => $k, 'cc-top' => $c['top'] ?? 0,
        ];

        return collect($v)->map(fn ($x, $n) => "--$n:$x")->implode(';');
    }
}
