<?php

namespace App\Http\Controllers;

use App\Models\Order;
use App\Models\Package;
use App\Models\Template;
use Illuminate\Http\Request;

class InviteController extends Controller
{
    /** Undangan yang sudah tayang: /{slug} */
    public function show(Request $request, string $slug)
    {
        $order = Order::with('template', 'package')->where('slug', $slug)->firstOrFail();

        if (! $order->isLive()) {
            $ended = in_array($order->status, ['aktif', 'selesai'], true);

            return response()->view('invite.ended', ['order' => $order, 'ended' => $ended], $ended ? 410 : 404);
        }

        return $this->render($order, 'live', $request);
    }

    /** Preview untuk klien/admin sebelum tayang: /p/{token} */
    public function preview(Request $request, string $token)
    {
        $order = Order::with('template', 'package')->where('token', $token)->firstOrFail();
        abort_unless($order->template, 404, 'Desain belum dipilih.');

        return $this->render($order, 'preview', $request);
    }

    /** Versi cetak / PDF */
    public function print(Request $request, string $token)
    {
        $order = Order::with('template', 'package')->where('token', $token)->firstOrFail();
        abort_unless($order->template && $order->hasFeature('pdf'), 404);

        return $this->render($order, 'print', $request);
    }

    /** Contoh desain dengan data demo: /desain/{template}/demo?paket=gold */
    public function demo(Request $request, Template $template)
    {
        $package = Package::where('code', $request->query('paket', 'platinum'))->first() ?? Package::orderByDesc('price')->first();
        $order = new Order([
            'customer_name' => 'Demo',
            'customer_wa' => '',
            'data' => Order::demoData($template),
        ]);
        $order->setRelation('template', $template);
        $order->setRelation('package', $package);
        $order->sections = array_keys($package->availableSections());

        return $this->render($order, 'demo', $request);
    }

    private function render(Order $order, string $mode, Request $request)
    {
        return response()
            ->view('invite.show', [
                'order' => $order,
                'template' => $order->template,
                'mode' => $mode,
                'guest' => trim((string) $request->query('to', '')),
            ])
            ->header('X-Robots-Tag', 'noindex, nofollow');
    }

    public function rsvp(Request $request, string $slug)
    {
        $order = Order::where('slug', $slug)->firstOrFail();
        abort_unless($order->isLive() && $order->hasFeature('rsvp_table'), 403);
        $data = $request->validate([
            'name' => 'required|string|max:80',
            'attendance' => 'required|in:hadir,tidak',
            'guests' => 'required|integer|min:1|max:10',
            'message' => 'nullable|string|max:400',
        ]);
        $order->rsvps()->create($data);

        return response()->json(['ok' => true]);
    }

    public function wish(Request $request, string $slug)
    {
        $order = Order::where('slug', $slug)->firstOrFail();
        abort_unless($order->isLive(), 403);
        $data = $request->validate([
            'name' => 'required|string|max:80',
            'message' => 'required|string|max:600',
        ]);
        $w = $order->wishes()->create($data);

        return response()->json(['name' => $w->name, 'message' => $w->message]);
    }
}
