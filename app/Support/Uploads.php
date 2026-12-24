<?php

namespace App\Support;

use Illuminate\Http\UploadedFile;
use Illuminate\Support\Str;

/**
 * Simpan unggahan langsung di public/uploads supaya tidak perlu storage:link
 * (lebih aman untuk shared hosting). Foto diperkecil agar undangan ringan di HP.
 */
class Uploads
{
    public static function image(UploadedFile $file, string $dir, int $max = 1600): string
    {
        $rel = 'uploads/'.trim($dir, '/');
        $abs = public_path($rel);
        @mkdir($abs, 0775, true);
        $name = Str::random(16).'.jpg';

        $src = @imagecreatefromstring(file_get_contents($file->getRealPath()));
        if (! $src) {
            $name = Str::random(16).'.'.self::ext($file);
            $file->move($abs, $name);

            return "$rel/$name";
        }
        $src = self::orient($src, $file->getRealPath());
        $w = imagesx($src);
        $h = imagesy($src);
        $scale = min(1, $max / max($w, $h));
        $nw = (int) round($w * $scale);
        $nh = (int) round($h * $scale);
        $dst = imagecreatetruecolor($nw, $nh);
        imagefill($dst, 0, 0, imagecolorallocate($dst, 255, 255, 255));
        imagecopyresampled($dst, $src, 0, 0, 0, 0, $nw, $nh, $w, $h);
        imagejpeg($dst, "$abs/$name", 82);

        return "$rel/$name";
    }

    public static function file(UploadedFile $file, string $dir): string
    {
        $rel = 'uploads/'.trim($dir, '/');
        @mkdir(public_path($rel), 0775, true);
        $ext = self::ext($file);
        $name = Str::random(16).'.'.$ext;
        $file->move(public_path($rel), $name);

        return "$rel/$name";
    }

    /** Ekstensi dari isi file, bukan dari nama kiriman pengguna, supaya file .php tidak pernah tersimpan di folder publik. */
    private static function ext(UploadedFile $file): string
    {
        $ext = strtolower((string) $file->guessExtension());

        return in_array($ext, ['jpg', 'jpeg', 'png', 'webp', 'gif', 'bmp', 'avif', 'pdf'], true) ? $ext : 'bin';
    }

    public static function delete(?string $path): void
    {
        if ($path && str_starts_with($path, 'uploads/') && is_file(public_path($path))) {
            @unlink(public_path($path));
        }
    }

    private static function orient($img, string $path)
    {
        if (! function_exists('exif_read_data')) {
            return $img;
        }
        $exif = @exif_read_data($path);
        $o = $exif['Orientation'] ?? 1;

        return match ($o) {
            3 => imagerotate($img, 180, 0),
            6 => imagerotate($img, -90, 0),
            8 => imagerotate($img, 90, 0),
            default => $img,
        };
    }
}
