<?php

namespace App\Http\Controllers\Admin;

use App\Http\Controllers\Controller;
use App\Models\Review;

class ReviewController extends Controller
{
    public function index()
    {
        return view('admin.reviews', ['reviews' => Review::with('order')->latest()->paginate(30)]);
    }

    public function toggle(Review $review)
    {
        $review->update(['is_published' => ! $review->is_published]);

        return back()->with('ok', $review->is_published ? 'Ulasan ditampilkan di halaman depan.' : 'Ulasan disembunyikan.');
    }

    public function destroy(Review $review)
    {
        $review->delete();

        return back()->with('ok', 'Ulasan dihapus.');
    }
}
