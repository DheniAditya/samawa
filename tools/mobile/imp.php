<?php
namespace {
function config($k, $d = null) { static $c; $c ??= require '/home/claude/samawa/config/shafwah.php'; $k = preg_replace('/^shafwah\./', '', $k); return $c[$k] ?? $d; }
function env($k, $d = null) { return $d; }
}
namespace App\Services { function collect($a){ return new class($a){ function __construct(public $a){} function mapWithKeys($f){ $o=[]; foreach($this->a as $x){ $o+= $f($x);} return new self($o);} function all(){return $this->a;} }; } function config($k,$d=null){ return \config($k,$d);} }
namespace { require '/home/claude/samawa/app/Services/SvgImporter.php';
[$_, $src, $slug, $h] = $argv;
$imp = new App\Services\SvgImporter('/home/claude/mob/out');
$r = $imp->import($src, $slug, ['cover_height' => (int) $h, 'suffix' => '-m', 'original_name' => 'x.svg']);
echo json_encode($r['detected']), "\n"; }
