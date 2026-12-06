<?php

namespace App\Http\Controllers\Admin;

use App\Http\Controllers\Controller;
use App\Models\Order;

class DashboardController extends Controller
{
    public function index()
    {
        Order::expireDue();
        $running = Order::whereNotIn('status', [...Order::ACTIVE, ...Order::HISTORY]);

        return view('admin.dashboard', [
            'stats' => [
                'Perlu tindakan' => (clone $running)->where(fn ($q) => $q
                    ->where(fn ($q) => $q->where('status', 'menunggu_dp')->whereNotNull('dp_proof'))
                    ->orWhere(fn ($q) => $q->where('status', 'menunggu_pelunasan')->whereNotNull('full_proof'))
                    ->orWhereIn('status', ['konsultasi', 'pengerjaan', 'revisi']))->count(),
                'Order berjalan' => (clone $running)->count(),
                'Sedang tayang' => Order::where('status', 'aktif')->count(),
                'Pendapatan bulan ini' => Order::rupiah((int) Order::whereNotNull('full_paid_at')->where('full_paid_at', '>=', now()->startOfMonth())->get()->sum(fn ($o) => $o->total())),
            ],
            'todo' => (clone $running)->with('template', 'package')->latest('updated_at')->limit(10)->get(),
            'customs' => Order::where('type', 'custom')->where('status', 'konsultasi')->latest()->limit(5)->get(),
            'ending' => Order::where('status', 'aktif')->where('active_until', '<', now()->addDays(7))->orderBy('active_until')->limit(5)->get(),
        ]);
    }
}
