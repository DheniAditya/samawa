<?php

use App\Models\Template;
use Illuminate\Database\Migrations\Migration;

/** Bereskan nomor urut katalog yang ganda akibat edit di admin. */
return new class extends Migration
{
    public function up(): void
    {
        Template::renumber();
    }

    public function down(): void
    {
        //
    }
};
