<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    public function up(): void
    {
        Schema::table('templates', function (Blueprint $table) {
            $table->string('cover_m_path')->nullable()->after('corners'); // artwork cover versi HP
            $table->string('bg_m_path')->nullable()->after('cover_m_path');
            $table->string('orn_m_path')->nullable()->after('bg_m_path');
        });
    }

    public function down(): void
    {
        Schema::table('templates', fn (Blueprint $t) => $t->dropColumn(['cover_m_path', 'bg_m_path', 'orn_m_path']));
    }
};
