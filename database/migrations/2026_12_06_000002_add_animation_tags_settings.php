<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    public function up(): void
    {
        Schema::table('templates', function (Blueprint $table) {
            $table->json('tags')->nullable()->after('category');
            $table->string('bg_path')->nullable()->after('cover_path');      // latar cover tanpa ornamen hidup
            $table->string('orn_path')->nullable()->after('bg_path');        // lapisan ornamen beranimasi (SVG)
            $table->json('corners')->nullable()->after('orn_path');          // hiasan sudut section {l, r}
        });

        Schema::create('settings', function (Blueprint $table) {
            $table->string('key')->primary();
            $table->json('value')->nullable();
            $table->timestamps();
        });
    }

    public function down(): void
    {
        Schema::dropIfExists('settings');
        Schema::table('templates', fn (Blueprint $t) => $t->dropColumn(['tags', 'bg_path', 'orn_path', 'corners']));
    }
};
