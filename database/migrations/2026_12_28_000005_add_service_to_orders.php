<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

/** Pesanan website sekolah & perusahaan memakai tabel yang sama dengan undangan. */
return new class extends Migration
{
    public function up(): void
    {
        Schema::table('orders', function (Blueprint $table) {
            $table->string('service', 20)->default('undangan')->index(); // undangan | sekolah | perusahaan
            $table->string('org_name', 120)->nullable();                 // nama sekolah / perusahaan
            $table->string('site_url', 300)->nullable();                 // link preview, lalu alamat website final
        });
    }

    public function down(): void
    {
        Schema::table('orders', function (Blueprint $table) {
            $table->dropIndex(['service']);
            $table->dropColumn(['service', 'org_name', 'site_url']);
        });
    }
};
