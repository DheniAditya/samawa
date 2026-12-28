<?php

namespace App\Http\Controllers\Admin;

use App\Http\Controllers\ClientController;
use App\Http\Controllers\Controller;
use App\Http\Controllers\SiteController;
use App\Http\Controllers\WebOrderController;
use App\Models\Order;
use App\Models\OrderRevision;
use App\Models\Package;
use App\Models\Template;
use App\Models\Wish;
use App\Services\InvitationData;
use Illuminate\Http\Request;
use Illuminate\Validation\Rule;

class OrderController extends Controller
{
    private function list(Request $request, array $statuses, string $view, string $title)
    {
        Order::expireDue();
        $q = Order::with('template', 'package')->whereIn('status', $statuses);
        if ($s = $request->query('status')) {
            $q->where('status', $s);
        }
        if (in_array($request->query('jasa'), ['undangan', 'sekolah', 'perusahaan'], true)) {
            $q->where('service', $request->query('jasa'));
        }
        if ($term = trim((string) $request->query('q'))) {
            $q->where(fn ($w) => $w->where('code', 'like', "%$term%")->orWhere('customer_name', 'like', "%$term%")->orWhere('org_name', 'like', "%$term%")->orWhere('slug', 'like', "%$term%")->orWhere('customer_wa', 'like', "%$term%"));
        }

        return view('admin.orders.index', [
            'orders' => $q->latest('updated_at')->paginate(25)->withQueryString(),
            'statuses' => $statuses,
            'title' => $title,
            'view' => $view,
        ]);
    }

    public function index(Request $r)
    {
        return $this->list($r, ['konsultasi', 'menunggu_dp', 'pengisian_data', 'pengerjaan', 'preview', 'revisi', 'menunggu_pelunasan'], 'running', 'Order berjalan');
    }

    public function active(Request $r)
    {
        return $this->list($r, Order::ACTIVE, 'active', 'Sedang tayang');
    }

    public function history(Request $r)
    {
        return $this->list($r, Order::HISTORY, 'history', 'History');
    }

    public function show(Order $order)
    {
        $order->load('template', 'package', 'revisions', 'review', 'rsvps');

        return view($order->isWeb() ? 'admin.orders.web' : 'admin.orders.show', [
            'order' => $order,
            'wishes' => $order->wishes()->limit(100)->get(),
            'packages' => Package::orderBy('sort')->get(),
            'templates' => Template::orderBy('name')->get(),
        ]);
    }

    /** Rincian pesanan website sekolah / perusahaan. */
    private function updateWeb(Request $request, Order $order)
    {
        $cfg = $order->jasa();
        $v = $request->validate([
            'org_name' => 'required|string|max:120',
            'customer_name' => 'required|string|max:80',
            'customer_wa' => 'required|string|max:20',
            'customer_email' => 'nullable|email',
            'desain' => ['nullable', Rule::in(array_keys($cfg['desain']))],
            'paket' => ['nullable', Rule::in(array_keys($cfg['paket']))],
            'halaman' => 'array',
            'halaman.*' => Rule::in($cfg['halaman']),
            'price' => 'required|integer|min:0',
            'extra_fee' => 'required|integer|min:0',
            'dp_amount' => 'required|integer|min:0',
            'site_url' => 'nullable|url:http,https|max:300',
            'admin_notes' => 'nullable|string|max:3000',
            'active_until' => 'nullable|date',
        ], ['site_url.url' => 'Link website harus diawali https://']);
        $order->fill(collect($v)->except('desain', 'paket', 'halaman')->all());
        $order->data = array_merge($order->data ?? [], [
            'desain' => $v['desain'] ?? null,
            'paket' => $v['paket'] ?? null,
            // Admin boleh memberi halaman di luar kuota paket sesuai kesepakatan
            'halaman' => array_values(array_intersect($cfg['halaman'], $v['halaman'] ?? [])),
        ]);
        $order->save();

        return back()->with('ok', 'Pesanan diperbarui.');
    }

    public function update(Request $request, Order $order)
    {
        if ($order->isWeb()) {
            return $this->updateWeb($request, $order);
        }
        $v = $request->validate([
            'customer_name' => 'required|string|max:80',
            'customer_wa' => 'required|string|max:20',
            'customer_email' => 'nullable|email',
            'template_id' => 'nullable|exists:templates,id',
            'package_id' => 'required|exists:packages,id',
            'price' => 'required|integer|min:0',
            'extra_fee' => 'required|integer|min:0',
            'dp_amount' => 'required|integer|min:0',
            'sections' => 'array',
            'video_url' => 'nullable|url|max:300',
            'admin_notes' => 'nullable|string|max:3000',
            'active_until' => 'nullable|date',
        ]);
        $package = Package::findOrFail($v['package_id']);
        $order->fill($v);
        $order->discount_asset = $request->boolean('discount_asset');
        $order->sections = SiteController::normalizeSections($package, $v['sections'] ?? []);
        $order->setRelation('package', $package);
        $order->save();

        return back()->with('ok', 'Pesanan diperbarui.');
    }

    public function action(Request $request, Order $order)
    {
        $act = $request->input('act');
        $msg = match ($act) {
            'quote' => $this->quote($order),
            'verify_dp' => $this->verifyDp($order, (int) $request->input('dp_received', 0)),
            'start' => tap('Status: sedang dikerjakan.', fn () => $order->update(['status' => 'pengerjaan'])),
            'preview' => $this->preview($order),
            'verify_full' => $this->verifyFull($order),
            'publish' => $this->publish($order),
            'extend' => $this->extend($order, (int) $request->input('days', 30)),
            'finish' => tap('Pesanan dipindah ke history.', fn () => $order->update(['status' => 'selesai'])),
            'cancel' => tap('Pesanan dibatalkan.', fn () => $order->update(['status' => 'batal'])),
            'reopen' => tap('Pesanan dibuka kembali.', fn () => $order->update(['status' => $order->full_paid_at ? 'aktif' : ($order->dp_paid_at ? 'pengerjaan' : 'menunggu_dp')])),
            default => null,
        };

        return back()->with($msg && ! str_starts_with($msg, '!') ? 'ok' : 'err', ltrim((string) ($msg ?? 'Aksi tidak dikenal.'), '!'));
    }

    private function preview(Order $order): string
    {
        if ($order->isWeb() && ! $order->site_url) {
            return '!Isi Link website di Rincian pesanan dulu, supaya klien bisa membuka previewnya.';
        }
        $order->update(['status' => 'preview']);

        return 'Preview ditandai siap. Kabari klien lewat WhatsApp.';
    }

    private function quote(Order $order): string
    {
        if (! $order->price) {
            return '!Isi harga penawaran dulu di Rincian Pesanan.';
        }
        $order->dp_amount = $order->dp_amount ?: Order::computeDp($order->total());
        $order->status = 'menunggu_dp';
        $order->save();

        return 'Penawaran dikirim ke halaman klien. Status: menunggu DP.';
    }

    private function verifyDp(Order $order, int $received = 0): string
    {
        // DP minimal; bila klien membayar lebih, catat nominal yang diterima (sisa pelunasan ikut menyesuaikan).
        if ($received > 0) {
            if ($received < $order->dp_amount) {
                return '!DP yang diterima kurang dari DP minimal '.Order::rupiah($order->dp_amount).'.';
            }
            $order->dp_amount = min($received, $order->total());
        }
        $order->update(['dp_paid_at' => now(), 'status' => in_array($order->status, ['konsultasi', 'menunggu_dp'], true) ? 'pengisian_data' : $order->status]);

        return 'DP terverifikasi. Klien sekarang bisa mengisi data.';
    }

    private function verifyFull(Order $order): string
    {
        $order->dp_paid_at ??= now();
        $order->full_paid_at = now();
        if ($order->isWeb() && ! $order->site_url) {
            $order->save();

            return '!Pelunasan dicatat, tapi Link website belum diisi. Isi di Rincian pesanan lalu tayangkan.';
        }
        if (! $order->isWeb() && ! $order->template_id) {
            $order->save();

            return '!Pelunasan dicatat, tapi pesanan belum punya desain. Pilih desain lalu tayangkan.';
        }
        $order->load('package');
        $order->publish();
        $order->save();

        return 'Pelunasan terverifikasi. '.($order->isWeb() ? 'Website' : 'Undangan').' tayang di '.$order->publicUrl();
    }

    private function publish(Order $order): string
    {
        if ($order->isWeb() && ! $order->site_url) {
            return '!Isi Link website dulu.';
        }
        if (! $order->isWeb() && ! $order->template_id) {
            return '!Pilih desain dulu.';
        }
        $order->load('package');
        $order->publish();
        $order->save();

        return ($order->isWeb() ? 'Website' : 'Undangan').' tayang di '.$order->publicUrl();
    }

    private function extend(Order $order, int $days): string
    {
        $base = $order->active_until && $order->active_until->isFuture() ? $order->active_until : now();
        $order->active_until = $base->copy()->addDays(max(1, $days));
        if ($order->status === 'selesai') {
            $order->status = 'aktif';
        }
        $order->save();

        return 'Masa tayang diperpanjang sampai '.$order->active_until->locale('id')->translatedFormat('j F Y').'.';
    }

    /** Hapus pesanan permanen beserta unggahan, RSVP, ucapan, dan ulasannya. */
    public function destroy(Order $order)
    {
        $dir = public_path('uploads/orders/'.$order->code);
        if ($order->code && is_dir($dir)) {
            \Illuminate\Support\Facades\File::deleteDirectory($dir);
        }
        $code = $order->code;
        $back = match (true) {
            $order->status === 'aktif' => route('admin.orders.active'),
            in_array($order->status, Order::HISTORY, true) => route('admin.orders.history'),
            $order->type === 'custom' && $order->status === 'konsultasi' => route('admin.orders.custom'),
            default => route('admin.orders.index'),
        };
        $order->delete();

        return redirect(request('back') && str_starts_with(request('back'), url('/admin')) ? request('back') : $back)->with('ok', "Pesanan $code dihapus permanen.");
    }

    public function custom(Request $r)
    {
        Order::expireDue();
        $q = Order::with('template', 'package')->where('type', 'custom');
        if ($s = $r->query('status')) {
            $q->where('status', $s);
        }

        return view('admin.orders.index', [
            'orders' => $q->orderByRaw("CASE WHEN status = 'konsultasi' THEN 0 ELSE 1 END")->latest('updated_at')->paginate(25)->withQueryString(),
            'statuses' => array_keys(config('shafwah.statuses')),
            'title' => 'Full Custom',
            'view' => 'custom',
        ]);
    }

    public function dataEdit(Order $order)
    {
        if ($order->isWeb()) {
            return view('admin.orders.web-data', ['order' => $order]);
        }

        return view('admin.orders.data', ['order' => $order, 'action' => route('admin.orders.data.update', $order), 'back' => route('admin.orders.show', $order), 'isAdmin' => true]);
    }

    public function dataUpdate(Request $request, Order $order, InvitationData $svc)
    {
        if ($order->isWeb()) {
            WebOrderController::simpanMateri($order, $request);
        } else {
            $svc->save($order, $request);
        }

        return back()->with('ok', 'Data tersimpan.');
    }

    public function revisionDone(Request $request, OrderRevision $revision)
    {
        $revision->update(['status' => 'done', 'admin_reply' => $request->input('admin_reply')]);
        $order = $revision->order;
        if ($order->status === 'revisi' && ! $order->revisions()->where('status', 'open')->exists()) {
            $order->update(['status' => 'preview']);
        }

        return back()->with('ok', 'Revisi ditandai selesai.');
    }

    public function wishDelete(Wish $wish)
    {
        $wish->delete();

        return back()->with('ok', 'Ucapan dihapus.');
    }

    public function rsvpCsv(Order $order)
    {
        return ClientController::csv($order);
    }
}
