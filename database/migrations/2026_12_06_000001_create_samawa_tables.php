<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    public function up(): void
    {
        Schema::table('users', function (Blueprint $table) {
            $table->boolean('is_admin')->default(false)->after('password');
        });

        Schema::create('packages', function (Blueprint $table) {
            $table->id();
            $table->string('code')->unique();
            $table->string('name');
            $table->unsignedInteger('price');
            $table->unsignedTinyInteger('section_quota')->nullable(); // null = semua section
            $table->unsignedTinyInteger('revision_quota');
            $table->unsignedSmallInteger('active_days');
            $table->json('features'); // backsong, pdf, rsvp, rsvp_table, animation, video
            $table->string('summary')->nullable();
            $table->unsignedTinyInteger('sort')->default(0);
            $table->boolean('is_active')->default(true);
            $table->timestamps();
        });

        Schema::create('templates', function (Blueprint $table) {
            $table->id();
            $table->string('name');
            $table->string('slug')->unique();
            $table->string('category')->default('Floral');
            $table->text('description')->nullable();
            $table->string('source_path')->nullable();   // file asli yang diunggah
            $table->string('cover_path')->nullable();    // artwork cover tanpa teks (jpg/svg)
            $table->string('thumb_path')->nullable();
            $table->string('tile_path')->nullable();     // tekstur latar (opsional)
            $table->json('theme');
            $table->json('detected')->nullable();        // palet & font hasil deteksi
            $table->unsignedInteger('sort')->default(0);
            $table->boolean('is_active')->default(true);
            $table->timestamps();
        });

        Schema::create('orders', function (Blueprint $table) {
            $table->id();
            $table->string('code')->unique();
            $table->string('token', 64)->unique();
            $table->string('type')->default('template'); // template | custom
            $table->foreignId('template_id')->nullable()->constrained()->nullOnDelete();
            $table->foreignId('package_id')->nullable()->constrained()->nullOnDelete();
            $table->string('status')->default('menunggu_dp');
            $table->string('customer_name');
            $table->string('customer_wa');
            $table->string('customer_email')->nullable();
            $table->json('sections')->nullable();
            $table->json('data')->nullable();
            $table->string('slug')->nullable()->unique();
            $table->unsignedInteger('price')->default(0);
            $table->unsignedInteger('dp_amount')->default(0);
            $table->boolean('discount_review')->default(false);
            $table->boolean('discount_asset')->default(false);
            $table->unsignedInteger('extra_fee')->default(0); // biaya tambahan (custom/fitur)
            $table->text('custom_brief')->nullable();
            $table->json('custom_refs')->nullable();
            $table->string('dp_proof')->nullable();
            $table->string('full_proof')->nullable();
            $table->timestamp('dp_paid_at')->nullable();
            $table->timestamp('full_paid_at')->nullable();
            $table->unsignedTinyInteger('revisions_used')->default(0);
            $table->unsignedTinyInteger('copy_revisions_used')->default(0);
            $table->string('video_url')->nullable();
            $table->timestamp('published_at')->nullable();
            $table->timestamp('active_until')->nullable();
            $table->text('admin_notes')->nullable();
            $table->timestamps();
        });

        Schema::create('order_revisions', function (Blueprint $table) {
            $table->id();
            $table->foreignId('order_id')->constrained()->cascadeOnDelete();
            $table->string('kind'); // desain | copywriting
            $table->text('body');
            $table->string('status')->default('open'); // open | done
            $table->text('admin_reply')->nullable();
            $table->timestamps();
        });

        Schema::create('rsvps', function (Blueprint $table) {
            $table->id();
            $table->foreignId('order_id')->constrained()->cascadeOnDelete();
            $table->string('name');
            $table->string('attendance'); // hadir | tidak
            $table->unsignedTinyInteger('guests')->default(1);
            $table->text('message')->nullable();
            $table->timestamps();
        });

        Schema::create('wishes', function (Blueprint $table) {
            $table->id();
            $table->foreignId('order_id')->constrained()->cascadeOnDelete();
            $table->string('name');
            $table->text('message');
            $table->timestamps();
        });

        Schema::create('reviews', function (Blueprint $table) {
            $table->id();
            $table->foreignId('order_id')->unique()->constrained()->cascadeOnDelete();
            $table->string('name');
            $table->unsignedTinyInteger('rating');
            $table->text('body');
            $table->boolean('is_published')->default(false);
            $table->timestamps();
        });
    }

    public function down(): void
    {
        Schema::dropIfExists('reviews');
        Schema::dropIfExists('wishes');
        Schema::dropIfExists('rsvps');
        Schema::dropIfExists('order_revisions');
        Schema::dropIfExists('orders');
        Schema::dropIfExists('templates');
        Schema::dropIfExists('packages');
        Schema::table('users', fn (Blueprint $t) => $t->dropColumn('is_admin'));
    }
};
