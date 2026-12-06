<?php

namespace App\Http\Controllers;

use App\Models\Order;
use App\Models\Review;
use App\Services\InvitationData;
use App\Support\Uploads;
use Illuminate\Http\Request;

/** Halaman pribadi klien lewat tautan rahasia /order/{token} */
class ClientController extends Controller
{
    private function order(string $token): Order
    {
        return Order::with('template', 'package', 'revisions', 'review')->where('token', $token)->firstOrFail();
    }

    public function show(string $token)
    {
        $order = $this->order($token);

        return response()->view('client.show', ['order' => $order])->header('X-Robots-Tag', 'noindex');
    }

    public function payment(Request $request, string $token)
    {
        $order = $this->order($token);
        $request->validate(['type' => 'required|in:dp,full', 'proof' => 'required|image|max:8192'], ['proof.required' => 'Pilih foto/screenshot bukti transfer.']);
        $type = $request->input('type');

        if ($type === 'dp' && $order->status !== 'menunggu_dp') {
            return back()->with('err', 'DP tidak sedang ditunggu untuk pesanan ini.');
        }
        if ($type === 'full' && ! in_array($order->status, ['preview', 'revisi', 'menunggu_pelunasan'], true)) {
            return back()->with('err', 'Pelunasan dibuka setelah preview siap.');
        }
        $col = $type === 'dp' ? 'dp_proof' : 'full_proof';
        Uploads::delete($order->$col);
        $order->$col = Uploads::image($request->file('proof'), 'orders/'.$order->code.'/bayar', 1600);
        $order->save();

        return back()->with('ok', 'Bukti transfer terkirim. Kami verifikasi secepatnya.');
    }

    public function dataEdit(string $token)
    {
        $order = $this->order($token);
        abort_unless($order->canEditData(), 403, 'Data bisa diisi setelah DP terverifikasi.');

        return view('client.data', ['order' => $order, 'action' => route('client.data.update', $token), 'back' => route('client.show', $token)]);
    }

    public function dataUpdate(Request $request, string $token, InvitationData $svc)
    {
        $order = $this->order($token);
        abort_unless($order->canEditData(), 403);
        $svc->save($order, $request);

        if ($request->input('next') === 'submit' && $order->status === 'pengisian_data') {
            $order->update(['status' => 'pengerjaan']);

            return redirect()->route('client.show', $token)->with('ok', 'Data terkirim. Kami siapkan undanganmu dan kabari saat preview siap.');
        }

        return back()->with('ok', 'Data tersimpan.');
    }

    public function revision(Request $request, string $token)
    {
        $order = $this->order($token);
        abort_unless(in_array($order->status, ['preview', 'revisi', 'menunggu_pelunasan', 'aktif'], true), 403);
        $v = $request->validate(['kind' => 'required|in:desain,copywriting', 'body' => 'required|string|max:2000']);

        if ($v['kind'] === 'desain') {
            if ($order->revisionsLeft() < 1) {
                return back()->with('err', 'Kuota revisi gratis sudah habis. Hubungi admin untuk revisi berbayar.');
            }
            $order->revisions_used++;
        } else {
            if ($order->copyRevisionsLeft() < 1) {
                return back()->with('err', 'Batas ganti kalimat/ayat sudah habis. Ajukan sebagai revisi desain.');
            }
            $order->copy_revisions_used++;
        }
        $order->revisions()->create(['kind' => $v['kind'], 'body' => $v['body']]);
        if ($order->status !== 'aktif') {
            $order->status = 'revisi';
        }
        $order->save();

        return back()->with('ok', 'Permintaan revisi terkirim.');
    }

    public function approve(string $token)
    {
        $order = $this->order($token);
        abort_unless($order->status === 'preview', 403);
        $order->update(['status' => 'menunggu_pelunasan']);

        return back()->with('ok', 'Terima kasih! Silakan lakukan pelunasan agar undangan bisa tayang.');
    }

    public function review(Request $request, string $token)
    {
        $order = $this->order($token);
        abort_if($order->review, 403, 'Ulasan sudah dikirim.');
        abort_unless(in_array($order->status, ['preview', 'revisi', 'menunggu_pelunasan', 'aktif', 'selesai'], true), 403);
        $v = $request->validate(['rating' => 'required|integer|min:1|max:5', 'body' => 'required|string|max:2000', 'name' => 'required|string|max:80']);
        $min = config('samawa.review_min_sentences');
        if (Review::sentenceCount($v['body']) < $min) {
            return back()->withInput()->with('err', "Ulasan minimal $min kalimat agar mendapat diskon.");
        }
        $order->review()->create($v);
        if (! $order->full_paid_at) {
            $order->update(['discount_review' => true]);
        }

        return back()->with('ok', $order->discount_review ? 'Terima kasih atas ulasannya! Diskon '.config('samawa.discount_review').'% sudah dipotong dari pelunasan.' : 'Terima kasih atas ulasannya!');
    }

    public function rsvpCsv(string $token)
    {
        $order = $this->order($token);
        abort_unless($order->hasFeature('rsvp_table'), 403);

        return self::csv($order);
    }

    public static function csv(Order $order)
    {
        $rows = $order->rsvps()->oldest()->get();
        $name = 'rsvp-'.($order->slug ?: $order->code).'.csv';

        return response()->streamDownload(function () use ($rows) {
            $out = fopen('php://output', 'w');
            fwrite($out, "\xEF\xBB\xBF");
            fputcsv($out, ['Waktu', 'Nama', 'Kehadiran', 'Jumlah Tamu', 'Pesan']);
            foreach ($rows as $r) {
                fputcsv($out, [$r->created_at->format('Y-m-d H:i'), $r->name, $r->attendance === 'hadir' ? 'Hadir' : 'Berhalangan', $r->guests, $r->message]);
            }
            fclose($out);
        }, $name, ['Content-Type' => 'text/csv; charset=UTF-8']);
    }
}
