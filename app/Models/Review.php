<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

class Review extends Model
{
    protected $guarded = [];

    protected $casts = ['is_published' => 'boolean'];

    public function order()
    {
        return $this->belongsTo(Order::class);
    }

    public static function sentenceCount(string $text): int
    {
        return count(array_filter(preg_split('/[.!?]+/u', $text), fn ($s) => mb_strlen(trim($s)) >= 3));
    }
}
