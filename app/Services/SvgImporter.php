<?php

namespace App\Services;

use DOMDocument;
use DOMXPath;
use RuntimeException;

/**
 * Mengubah file desain (SVG/PNG/JPG) menjadi aset template:
 *  - cover : artwork bagian atas desain tanpa teks (teks diganti data undangan)
 *  - thumb : potongan potret untuk katalog
 *  - detected : palet warna & font yang dipakai desain (titik awal tema)
 *
 * Konvensi layer (opsional, untuk desain baru dari Figma):
 *  - id="txt_*"  : teks contoh, selalu dibuang
 *  - id="orn_*"  : ornamen yang dianimasikan di paket Platinum ke atas
 *  - id="sec_cover" : batas area cover (tingginya dipakai sebagai tinggi cover)
 */
class SvgImporter
{
    public function __construct(private string $publicRoot = '') {}

    public function import(string $sourceFile, string $slug, array $opt = []): array
    {
        $dir = 'templates/'.$slug;
        $abs = $this->root().'/'.$dir;
        @mkdir($abs, 0775, true);

        $ext = strtolower(pathinfo($opt['original_name'] ?? $sourceFile, PATHINFO_EXTENSION));
        if (in_array($ext, ['jpg', 'jpeg', 'png', 'webp'], true)) {
            return $this->importRaster($sourceFile, $dir, $opt);
        }
        if ($ext !== 'svg') {
            throw new RuntimeException('Format belum didukung. Gunakan SVG (disarankan), JPG, atau PNG.');
        }

        $svg = file_get_contents($sourceFile);
        $detected = $this->detect($svg);

        $doc = new DOMDocument;
        $doc->preserveWhiteSpace = true;
        if (! @$doc->loadXML($svg, LIBXML_PARSEHUGE | LIBXML_NONET)) {
            throw new RuntimeException('File SVG tidak bisa dibaca.');
        }
        $root = $doc->documentElement;
        [$w, $h] = $this->size($root);
        $detected['width'] = $w;
        $detected['height'] = $h;

        $xp = new DOMXPath($doc);
        $xp->registerNamespace('s', 'http://www.w3.org/2000/svg');

        // Tinggi cover: opsi > layer sec_cover > 900
        $coverH = (int) ($opt['cover_height'] ?? 0);
        if (! $coverH) {
            $sec = $xp->query('//*[@id="sec_cover"]')->item(0);
            $coverH = $sec && $sec->hasAttribute('height') ? (int) $sec->getAttribute('height') : 900;
        }
        $coverH = min($coverH, (int) $h);
        $detected['cover_height'] = $coverH;
        $detected['ornaments'] = $xp->query('//*[starts-with(@id,"orn_")]')->length;

        // Buang semua teks contoh
        foreach (iterator_to_array($xp->query('//s:text | //*[local-name()="text"] | //*[starts-with(@id,"txt_")]')) as $n) {
            $n->parentNode?->removeChild($n);
        }
        // Buang tombol contoh (persegi kecil/pil) dan garis aksen pendek di samping teks
        foreach (iterator_to_array($xp->query('//*[local-name()="rect"]')) as $r) {
            $rw = (float) $r->getAttribute('width');
            $rh = (float) $r->getAttribute('height');
            $isButton = $rh >= 24 && $rh <= 80 && $rw >= 60 && $rw <= 400;
            $isRule = $rh > 0 && $rh <= 2.5 && $rw <= 140;
            if ($isButton || $isRule) {
                $r->parentNode?->removeChild($r);
            }
        }
        foreach ((array) ($opt['remove_ids'] ?? []) as $id) {
            foreach (iterator_to_array($xp->query('//*[@id="'.$id.'"]')) as $n) {
                $n->parentNode?->removeChild($n);
            }
        }
        foreach ((array) ($opt['remove_xpath'] ?? []) as $q) {
            foreach (iterator_to_array($xp->query($q)) as $n) {
                $n->parentNode?->removeChild($n);
            }
        }

        // Artwork penuh tanpa teks (untuk tekstur latar)
        $full = $doc->saveXML();

        // Potong ke area cover
        $root->setAttribute('viewBox', "0 0 $w $coverH");
        $root->setAttribute('width', (string) $w);
        $root->setAttribute('height', (string) $coverH);
        $root->setAttribute('preserveAspectRatio', 'xMidYMid slice');
        file_put_contents("$abs/cover.svg", $doc->saveXML());

        $result = ['detected' => $detected, 'cover_path' => "$dir/cover.svg", 'thumb_path' => "$dir/cover.svg", 'tile_path' => null];

        // Raster bila rsvg-convert tersedia (server lokal/VPS). Di shared hosting tetap pakai SVG.
        if ($this->canRasterize()) {
            $png = "$abs/cover.png";
            if ($this->rsvg("$abs/cover.svg", $png, 1440) && is_file($png)) {
                $this->toJpeg($png, "$abs/cover.jpg", 1440, 82);
                $this->thumb("$abs/cover.jpg", "$abs/thumb.jpg", (float) ($opt['focus_x'] ?? 50));
                $result['detected']['center_color'] = $this->centerColor("$abs/cover.jpg");
                @unlink($png);
                $result['cover_path'] = "$dir/cover.jpg";
                $result['thumb_path'] = "$dir/thumb.jpg";
            }
            if (! empty($opt['tile'])) {
                [$tx, $ty, $tw, $th] = $opt['tile'];
                $tmp = "$abs/full.svg";
                file_put_contents($tmp, $full);
                $fullPng = "$abs/full.png";
                if ($this->rsvg($tmp, $fullPng, (int) $w)) {
                    $this->crop($fullPng, "$abs/tile.jpg", $tx, $ty, $tw, $th);
                    $result['tile_path'] = "$dir/tile.jpg";
                }
                @unlink($tmp);
                @unlink($fullPng);
            }
        }

        return $result;
    }

    private function importRaster(string $file, string $dir, array $opt): array
    {
        $abs = $this->root().'/'.$dir;
        $this->toJpeg($file, "$abs/cover.jpg", 1440, 85);
        $this->thumb("$abs/cover.jpg", "$abs/thumb.jpg", (float) ($opt['focus_x'] ?? 50));
        [$w, $h] = getimagesize("$abs/cover.jpg");

        return [
            'detected' => ['palette' => [], 'fonts' => [], 'width' => $w, 'height' => $h, 'cover_height' => $h, 'ornaments' => 0, 'center_color' => $this->centerColor("$abs/cover.jpg")],
            'cover_path' => "$dir/cover.jpg",
            'thumb_path' => "$dir/thumb.jpg",
            'tile_path' => null,
        ];
    }

    /** Palet warna (urut kemunculan terbanyak) dan font dari isi SVG. */
    public function detect(string $svg): array
    {
        $noData = preg_replace('/data:[a-z]+\/[a-z0-9.+-]+;base64,[A-Za-z0-9+\/=]+/i', '', $svg);
        preg_match_all('/(?:fill|stroke|stop-color|color)\s*[:=]\s*["\']?\s*(#[0-9a-fA-F]{6}|#[0-9a-fA-F]{3})\b/', $noData, $m);
        $counts = [];
        foreach ($m[1] as $c) {
            $c = strtoupper($c);
            if (strlen($c) === 4) {
                $c = '#'.$c[1].$c[1].$c[2].$c[2].$c[3].$c[3];
            }
            $counts[$c] = ($counts[$c] ?? 0) + 1;
        }
        arsort($counts);

        preg_match_all('/font-family\s*[:=]\s*(?:"([^"]*)"|([^;}>"]+))/', $noData, $f, PREG_SET_ORDER);
        $fonts = [];
        foreach ($f as $match) {
            $fam = ($match[1] ?? '') !== '' ? $match[1] : ($match[2] ?? '');
            foreach (explode(',', $fam) as $one) {
                $one = trim(str_replace(['&quot;', '"', "'"], '', $one));
                if ($one && ! in_array(strtolower($one), ['serif', 'sans-serif', 'cursive', 'monospace', 'arial', 'georgia'], true)) {
                    $fonts[$one] = true;
                }
            }
        }
        $subs = config('samawa.font_substitutes', []);

        return [
            'palette' => array_slice(array_keys($counts), 0, 10),
            'fonts' => array_keys($fonts),
            'font_map' => collect(array_keys($fonts))->mapWithKeys(fn ($x) => [$x => $subs[$x] ?? $x])->all(),
        ];
    }

    private function size(\DOMElement $root): array
    {
        if ($vb = $root->getAttribute('viewBox')) {
            $p = preg_split('/[\s,]+/', trim($vb));
            if (count($p) === 4) {
                return [(float) $p[2], (float) $p[3]];
            }
        }

        return [(float) ($root->getAttribute('width') ?: 1440), (float) ($root->getAttribute('height') ?: 900)];
    }

    private function root(): string
    {
        return $this->publicRoot ?: public_path();
    }

    private function canRasterize(): bool
    {
        if (! function_exists('exec') || in_array('exec', array_map('trim', explode(',', (string) ini_get('disable_functions'))), true)) {
            return false;
        }
        @exec('command -v rsvg-convert', $out, $code);

        return $code === 0 && ! empty($out);
    }

    private function rsvg(string $in, string $out, int $width): bool
    {
        @exec('rsvg-convert -w '.(int) $width.' '.escapeshellarg($in).' -o '.escapeshellarg($out).' 2>&1', $o, $code);

        return $code === 0;
    }

    private function load(string $file)
    {
        $info = getimagesize($file);

        return match ($info[2] ?? 0) {
            IMAGETYPE_PNG => imagecreatefrompng($file),
            IMAGETYPE_WEBP => imagecreatefromwebp($file),
            default => imagecreatefromjpeg($file),
        };
    }

    private function toJpeg(string $in, string $out, int $maxW, int $q): void
    {
        $src = $this->load($in);
        $w = imagesx($src);
        $h = imagesy($src);
        $nw = min($w, $maxW);
        $nh = (int) round($h * $nw / $w);
        $dst = imagecreatetruecolor($nw, $nh);
        imagefill($dst, 0, 0, imagecolorallocate($dst, 255, 255, 255));
        imagecopyresampled($dst, $src, 0, 0, 0, 0, $nw, $nh, $w, $h);
        imagejpeg($dst, $out, $q);
    }

    /** Potongan potret 9:16 untuk kartu katalog. */
    private function thumb(string $in, string $out, float $focusX): void
    {
        $src = $this->load($in);
        $w = imagesx($src);
        $h = imagesy($src);
        $cw = min($w, (int) round($h * 9 / 16));
        $cx = (int) max(0, min($w - $cw, $w * $focusX / 100 - $cw / 2));
        $dst = imagecreatetruecolor(450, 800);
        imagecopyresampled($dst, $src, 0, 0, $cx, 0, 450, 800, $cw, $h);
        imagejpeg($dst, $out, 82);
    }

    /** Warna rata-rata di tengah cover (area teks), untuk lapisan lembut di belakang nama. */
    public function centerColor(string $file): string
    {
        $src = $this->load($file);
        $w = imagesx($src);
        $h = imagesy($src);
        $px = imagecreatetruecolor(1, 1);
        imagecopyresampled($px, $src, 0, 0, (int) ($w * 0.42), (int) ($h * 0.35), 1, 1, (int) ($w * 0.16), (int) ($h * 0.3));
        $c = imagecolorat($px, 0, 0);

        return sprintf('#%02X%02X%02X', ($c >> 16) & 255, ($c >> 8) & 255, $c & 255);
    }

    private function crop(string $in, string $out, int $x, int $y, int $w, int $h): void
    {
        $src = $this->load($in);
        // Potong lalu cerminkan 2x2 supaya tekstur menyambung tanpa sambungan saat diulang
        $dst = imagecreatetruecolor($w * 2, $h * 2);
        imagecopy($dst, $src, 0, 0, $x, $y, $w, $h);
        for ($i = 0; $i < $w; $i++) {
            imagecopy($dst, $dst, $w * 2 - 1 - $i, 0, $i, 0, 1, $h);
        }
        for ($j = 0; $j < $h; $j++) {
            imagecopy($dst, $dst, 0, $h * 2 - 1 - $j, 0, $j, $w * 2, 1);
        }
        imagejpeg($dst, $out, 80);
    }
}
