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
    /** CSS animasi ornamen hidup (sama dengan pipeline desain bawaan). */
    public const ORN_CSS = <<<'CSS'
.orn{transform-box:fill-box;animation-fill-mode:both}
.orn-swing{transform-origin:50% 0;animation:o-in 1.6s ease-out both,o-swing 6s ease-in-out infinite alternate}
.orn-grow{transform-origin:50% 100%;animation:o-grow 1.8s cubic-bezier(.2,.7,.2,1) both,o-breathe 7s ease-in-out infinite alternate}
.orn-sway-l{transform-origin:0 100%;animation:o-in 1.6s ease-out both,o-sway 6.5s ease-in-out infinite alternate}
.orn-sway-r{transform-origin:100% 100%;animation:o-in 1.6s ease-out both,o-sway-r 6.5s ease-in-out infinite alternate}
.orn-breathe{transform-origin:50% 50%;animation:o-in 1.6s ease-out both,o-breathe 6s ease-in-out infinite alternate}
.orn-top{animation:none}
.orn-still{animation:o-in .8s ease-out both}
.orn-soft{transform-origin:50% 50%;animation:o-in .7s ease-out both,o-soft 8s ease-in-out infinite alternate}
.orn-float{transform-origin:50% 50%;animation:o-in 1.2s ease-out both,o-float 4.5s ease-in-out infinite alternate}
.orn-draw path,.orn-draw rect,.orn-draw line,.orn-draw polyline,.orn-draw circle,.orn-draw ellipse{stroke-dasharray:1;stroke-dashoffset:1;animation:o-draw 4s ease-in-out forwards}
@keyframes o-in{from{opacity:0}to{opacity:1}}
@keyframes o-grow{from{opacity:0;transform:scale(.6)}to{opacity:1;transform:scale(1)}}
@keyframes o-swing{from{transform:rotate(-2.2deg)}to{transform:rotate(2.2deg)}}
@keyframes o-sway{from{transform:rotate(-1.8deg)}to{transform:rotate(1.6deg)}}
@keyframes o-sway-r{from{transform:rotate(1.8deg)}to{transform:rotate(-1.6deg)}}
@keyframes o-breathe{from{transform:scale(1)}to{transform:scale(1.035)}}
@keyframes o-float{from{transform:translateY(0) rotate(0)}to{transform:translateY(-6px) rotate(4deg)}}
@keyframes o-soft{from{transform:scale(1)}to{transform:scale(1.012)}}
@keyframes o-draw{to{stroke-dashoffset:0}}
@media (prefers-reduced-motion:reduce){.orn,.orn *{animation:none!important;stroke-dasharray:none!important}}
CSS;

    public const ORN_TYPES = ['swing', 'sway-l', 'sway-r', 'grow', 'breathe', 'soft', 'float', 'draw', 'still'];

    public function __construct(private string $publicRoot = '') {}

    public function import(string $sourceFile, string $slug, array $opt = []): array
    {
        $sfx = (string) ($opt['suffix'] ?? ''); // '' = desktop, '-m' = versi HP
        $dir = 'templates/'.$slug;
        $abs = $this->root().'/'.$dir;
        @mkdir($abs, 0775, true);

        $ext = strtolower(pathinfo($opt['original_name'] ?? $sourceFile, PATHINFO_EXTENSION));
        if (in_array($ext, ['jpg', 'jpeg', 'png', 'webp'], true)) {
            return $this->importRaster($sourceFile, $dir, $opt, $sfx);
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

        // Lapisan ornamen hidup dari layer orn_* (opsional)
        $ornXml = $this->buildOrnamentLayers($doc, $w, $coverH, $abs, $dir, $sfx);

        // Potong ke area cover
        $root->setAttribute('viewBox', "0 0 $w $coverH");
        $root->setAttribute('width', (string) $w);
        $root->setAttribute('height', (string) $coverH);
        $root->setAttribute('preserveAspectRatio', 'xMidYMid slice');
        file_put_contents("$abs/cover$sfx.svg", $doc->saveXML());

        $result = ['detected' => $detected, 'cover_path' => "$dir/cover$sfx.svg", 'thumb_path' => "$dir/cover$sfx.svg", 'tile_path' => null,
            'bg_path' => $ornXml ? "$dir/bg$sfx.svg" : null, 'orn_path' => $ornXml ? "$dir/orn$sfx.svg" : null];
        if ($ornXml && $this->canRasterize() && $this->rsvg("$abs/bg$sfx.svg", "$abs/bg$sfx.png", 1440) && is_file("$abs/bg$sfx.png")) {
            $this->toJpeg("$abs/bg$sfx.png", "$abs/bg$sfx.jpg", 1440, 84);
            @unlink("$abs/bg$sfx.png");
            $result['bg_path'] = "$dir/bg$sfx.jpg";
        }

        // Raster bila rsvg-convert tersedia (server lokal/VPS). Di shared hosting tetap pakai SVG.
        if ($this->canRasterize()) {
            $png = "$abs/cover$sfx.png";
            if ($this->rsvg("$abs/cover$sfx.svg", $png, 1440) && is_file($png)) {
                $this->toJpeg($png, "$abs/cover$sfx.jpg", 1440, 82);
                $this->thumb("$abs/cover$sfx.jpg", "$abs/thumb$sfx.jpg", (float) ($opt['focus_x'] ?? 50));
                $result['detected']['center_color'] = $this->centerColor("$abs/cover$sfx.jpg");
                @unlink($png);
                $result['cover_path'] = "$dir/cover$sfx.jpg";
                $result['thumb_path'] = "$dir/thumb$sfx.jpg";
            }
            if (! empty($opt['tile'])) {
                [$tx, $ty, $tw, $th] = $opt['tile'];
                $tmp = "$abs/full$sfx.svg";
                file_put_contents($tmp, $full);
                $fullPng = "$abs/full$sfx.png";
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

    private function importRaster(string $file, string $dir, array $opt, string $sfx = ''): array
    {
        $abs = $this->root().'/'.$dir;
        $this->toJpeg($file, "$abs/cover$sfx.jpg", 1440, 85);
        $this->thumb("$abs/cover$sfx.jpg", "$abs/thumb$sfx.jpg", (float) ($opt['focus_x'] ?? 50));
        [$w, $h] = getimagesize("$abs/cover$sfx.jpg");

        return [
            'detected' => ['palette' => [], 'fonts' => [], 'width' => $w, 'height' => $h, 'cover_height' => $h, 'ornaments' => 0, 'center_color' => $this->centerColor("$abs/cover$sfx.jpg")],
            'cover_path' => "$dir/cover$sfx.jpg",
            'thumb_path' => "$dir/thumb$sfx.jpg",
            'tile_path' => null,
        ];
    }

    /**
     * Pisahkan elemen ber-id orn_* menjadi orn.svg (beranimasi) dan sisanya bg.svg.
     * Jenis gerak dari nama: orn_swing_bunga, orn_grow_kiri, orn_draw_cincin; tanpa jenis = soft.
     */
    private function buildOrnamentLayers(DOMDocument $doc, float $w, int $h, string $abs, string $dir, string $sfx = ''): ?string
    {
        $xp = new DOMXPath($doc);
        if (! $xp->query('//*[starts-with(@id,"orn_")]')->length) {
            return null;
        }
        $vb = "0 0 $w $h";

        // bg: buang ornamen
        $bg = $doc->cloneNode(true);
        $bx = new DOMXPath($bg);
        foreach (iterator_to_array($bx->query('//*[starts-with(@id,"orn_")]')) as $n) {
            $n->parentNode?->removeChild($n);
        }
        $bg->documentElement->setAttribute('viewBox', $vb);
        $bg->documentElement->setAttribute('height', (string) $h);
        file_put_contents("$abs/bg$sfx.svg", $bg->saveXML());

        // orn: sisakan ornamen beserta leluhurnya, buang foto
        $orn = $doc->cloneNode(true);
        $ox = new DOMXPath($orn);
        $nodes = iterator_to_array($ox->query('//*[starts-with(@id,"orn_")]'));
        $keep = new \SplObjectStorage;
        foreach ($nodes as $n) {
            for ($a = $n; $a && $a instanceof \DOMElement; $a = $a->parentNode) {
                $keep->attach($a);
            }
        }
        $isInside = function ($el) use ($nodes) {
            foreach ($nodes as $n) {
                for ($a = $el; $a; $a = $a->parentNode) {
                    if ($a === $n) {
                        return true;
                    }
                }
            }

            return false;
        };
        foreach (iterator_to_array($ox->query('//*')) as $el) {
            if (in_array($el->localName, ['svg', 'defs', 'style', 'linearGradient', 'radialGradient', 'stop', 'clipPath', 'mask', 'filter', 'pattern', 'symbol'], true)) {
                continue;
            }
            if ($el->parentNode && ! $keep->contains($el) && ! $isInside($el) && ! $this->insideDefs($el)) {
                $el->parentNode->removeChild($el);
            }
        }
        foreach (iterator_to_array($ox->query('//*[local-name()="image"]')) as $im) {
            $im->parentNode?->removeChild($im);
        }
        $i = 0;
        foreach ($nodes as $n) {
            preg_match('/^orn_([a-z]+(?:-[lr])?)/', $n->getAttribute('id'), $m);
            $type = in_array($m[1] ?? '', self::ORN_TYPES, true) ? $m[1] : 'soft';
            $g = $orn->createElementNS('http://www.w3.org/2000/svg', 'g');
            $cls = $type === 'draw' ? 'orn orn-still orn-draw' : 'orn orn-'.$type;
            $g->setAttribute('class', $cls);
            $delay = min($i++ * 0.3, 1.5);
            $g->setAttribute('style', sprintf('animation-delay:%.2fs,%.2fs', $delay, $delay + 1.8));
            $n->parentNode->insertBefore($g, $n);
            $g->appendChild($n);
            if ($type === 'draw') {
                foreach ((new DOMXPath($orn))->query('.//*[local-name()="path" or local-name()="line" or local-name()="polyline" or local-name()="circle" or local-name()="ellipse"]', $n) as $pth) {
                    $pth->setAttribute('pathLength', '1');
                }
            }
        }
        $style = $orn->createElementNS('http://www.w3.org/2000/svg', 'style', self::ORN_CSS);
        $orn->documentElement->insertBefore($style, $orn->documentElement->firstChild);
        $orn->documentElement->setAttribute('viewBox', $vb);
        $orn->documentElement->setAttribute('height', (string) $h);
        $xml = $orn->saveXML();
        file_put_contents("$abs/orn$sfx.svg", $xml);

        return $xml;
    }

    private function insideDefs(\DOMNode $el): bool
    {
        for ($a = $el->parentNode; $a; $a = $a->parentNode) {
            if ($a instanceof \DOMElement && $a->localName === 'defs') {
                return true;
            }
        }

        return false;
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
        $subs = config('shafwah.font_substitutes', []);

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
    public function thumb(string $in, string $out, float $focusX, float $posY = 0.35): void
    {
        $src = $this->load($in);
        $w = imagesx($src);
        $h = imagesy($src);
        if ($w / $h < 9 / 16) {
            // gambar potret (versi HP): potong tinggi ke 9:16, ambil bagian atas-tengah
            $ch = (int) round($w * 16 / 9);
            $cy = (int) max(0, min($h - $ch, ($h - $ch) * $posY));
            $dst = imagecreatetruecolor(450, 800);
            imagecopyresampled($dst, $src, 0, 0, 0, $cy, 450, 800, $w, $ch);
        } else {
            $cw = min($w, (int) round($h * 9 / 16));
            $cx = (int) max(0, min($w - $cw, $w * $focusX / 100 - $cw / 2));
            $dst = imagecreatetruecolor(450, 800);
            imagecopyresampled($dst, $src, 0, 0, $cx, 0, 450, 800, $cw, $h);
        }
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
