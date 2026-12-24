<?php

use Illuminate\Foundation\Application;
use Illuminate\Http\Request;

define('LARAVEL_START', microtime(true));

// Di laptop, aplikasi ada satu tingkat di atas folder ini. Di shared hosting, isi folder public ditaruh di
// public_html dan aplikasinya di folder "shafwah" di luar public_html (supaya .env tidak bisa dibuka orang).
$base = dirname(__DIR__);
foreach ([$base, $base.'/shafwah', dirname($base).'/shafwah'] as $dir) {
    if (is_file($dir.'/vendor/autoload.php') && is_file($dir.'/bootstrap/app.php')) {
        $base = $dir;
        break;
    }
}

// Determine if the application is in maintenance mode...
if (file_exists($maintenance = $base.'/storage/framework/maintenance.php')) {
    require $maintenance;
}

// Register the Composer autoloader...
require $base.'/vendor/autoload.php';

// Bootstrap Laravel and handle the request...
/** @var Application $app */
$app = require_once $base.'/bootstrap/app.php';
$app->usePublicPath(__DIR__);

$app->handleRequest(Request::capture());
