<?php

namespace App\Support;

use Carbon\Carbon;

class Fmt
{
    public static function date(?string $ymd, string $format = 'l, j F Y'): string
    {
        if (! $ymd) {
            return '';
        }
        try {
            return Carbon::parse($ymd)->locale('id')->translatedFormat($format);
        } catch (\Throwable) {
            return $ymd;
        }
    }

    public static function time(?string $start, ?string $end): string
    {
        $s = $start ? str_replace(':', '.', $start) : '';
        $e = $end ? str_replace(':', '.', $end) : 'selesai';

        return $s ? "Pukul $s – $e WIB" : '';
    }

    /** ID video dari berbagai bentuk link YouTube. */
    public static function youtubeId(?string $url): ?string
    {
        if (! $url) {
            return null;
        }
        if (preg_match('~(?:youtu\.be/|youtube\.com/(?:watch\?(?:.*&)?v=|embed/|shorts/|live/|v/))([A-Za-z0-9_-]{11})~', $url, $m)) {
            return $m[1];
        }

        return preg_match('~^[A-Za-z0-9_-]{11}$~', $url) ? $url : null;
    }

    public static function gcal(array $ev, string $title): string
    {
        $date = str_replace('-', '', $ev['tanggal'] ?? '');
        $s = $date.'T'.str_replace(':', '', $ev['mulai'] ?? '08:00').'00';
        $e = $date.'T'.str_replace(':', '', ($ev['selesai'] ?? '') ?: ($ev['mulai'] ?? '10:00')).'00';

        return 'https://calendar.google.com/calendar/render?'.http_build_query([
            'action' => 'TEMPLATE',
            'text' => ($ev['nama'] ?? 'Acara').' – '.$title,
            'dates' => "$s/$e",
            'ctz' => 'Asia/Jakarta',
            'location' => trim(($ev['tempat'] ?? '').', '.($ev['alamat'] ?? ''), ', '),
        ]);
    }

    public static function mapsEmbed(array $ev): string
    {
        $q = trim(($ev['tempat'] ?? '').' '.($ev['alamat'] ?? ''));

        return 'https://maps.google.com/maps?q='.urlencode($q).'&output=embed';
    }

    public static function mapsLink(array $ev): string
    {
        return ($ev['maps'] ?? '') ?: 'https://www.google.com/maps/search/?api=1&query='.urlencode(trim(($ev['tempat'] ?? '').' '.($ev['alamat'] ?? '')));
    }

    public static function img(?string $path): ?string
    {
        if (! $path) {
            return null;
        }

        return str_starts_with($path, 'http') ? $path : asset($path);
    }

    public static function initials(string $name): string
    {
        return mb_strtoupper(mb_substr(trim($name), 0, 1));
    }

    public static function waLink(string $number, string $text = ''): string
    {
        $n = preg_replace('/\D/', '', $number);
        if (str_starts_with($n, '0')) {
            $n = '62'.substr($n, 1);
        }

        return 'https://wa.me/'.$n.($text !== '' ? '?text='.rawurlencode($text) : '');
    }
}
