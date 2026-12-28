<?php

namespace App\Http\Controllers;

use App\Models\Order;
use App\Models\Package;
use App\Models\Review;
use App\Models\Template;
use App\Support\Uploads;
use Illuminate\Http\Request;

class SiteController extends Controller
{
    public function home()
    {
        $templates = Template::where('is_active', true)->orderBy('sort')->orderBy('id')->get();
        $isShowcase = fn ($t) => (bool) array_intersect($t->tagList(), ['fullcustom', 'custom']);

        return view('public.home', [
            'templates' => $templates->reject($isShowcase)->values(),
            'customShowcase' => $templates->filter($isShowcase)->values(),
            'popularTags' => $templates->flatMap(fn ($t) => $t->tagList())->countBy()->sortDesc()->keys()->take(10)->all(),
            'pricing' => \App\Models\Setting::customPricing(),
            'packages' => Package::where('is_active', true)->orderBy('sort')->get(),
            'categories' => config('shafwah.categories'),
            'reviews' => Review::where('is_published', true)->whereDoesntHave('order', fn ($q) => $q->where('service', '!=', 'undangan'))->latest()->limit(6)->get(),
        ]);
    }

    public function orderCreate(Request $request, Template $template)
    {
        abort_unless($template->is_active, 404);

        return view('public.order', [
            'template' => $template,
            'packages' => Package::where('is_active', true)->orderBy('sort')->get(),
            'selected' => $request->query('paket', 'gold'),
        ]);
    }

    public function orderStore(Request $request, Template $template)
    {
        abort_unless($template->is_active, 404);
        $v = $request->validate([
            'package' => 'required|exists:packages,code',
            'sections' => 'array',
            'sections.*' => 'in:'.implode(',', array_keys(config('shafwah.sections'))),
            'customer_name' => 'required|string|max:80',
            'customer_wa' => ['required', 'string', 'max:20', 'regex:/^[0-9+\s-]{8,20}$/'],
            'customer_email' => 'nullable|email|max:120',
        ], ['customer_wa.regex' => 'Nomor WhatsApp tidak valid.']);

        $package = Package::where('code', $v['package'])->firstOrFail();
        $sections = $this->normalizeSections($package, $v['sections'] ?? []);

        $order = Order::create([
            'type' => 'template',
            'template_id' => $template->id,
            'package_id' => $package->id,
            'status' => 'menunggu_dp',
            'customer_name' => $v['customer_name'],
            'customer_wa' => $v['customer_wa'],
            'customer_email' => $v['customer_email'] ?? null,
            'sections' => $sections,
            'data' => Order::starterData(),
            'price' => $package->price,
            'dp_amount' => Order::computeDp($package->price),
        ]);

        return redirect()->route('client.show', $order->token)
            ->with('ok', 'Pesanan '.$order->code.' berhasil dibuat. Simpan tautan halaman ini, karena ini halaman pribadimu untuk mengurus pesanan.');
    }

    /** Pastikan section sesuai fitur & kuota paket. */
    public static function normalizeSections(Package $package, array $chosen): array
    {
        $available = $package->availableSections();
        $required = array_keys(array_filter($available, fn ($s) => $s['required']));
        $optional = array_values(array_intersect(array_keys(array_filter($available, fn ($s) => ! $s['required'])), $chosen));
        $room = max(0, $package->effectiveQuota() - count($required));

        return array_values(array_merge($required, array_slice($optional, 0, $room)));
    }

    public function customCreate()
    {
        return view('public.custom', ['packages' => Package::where('is_active', true)->orderBy('sort')->get(), 'pricing' => \App\Models\Setting::customPricing()]);
    }

    public function customStore(Request $request)
    {
        $v = $request->validate([
            'customer_name' => 'required|string|max:80',
            'customer_wa' => ['required', 'string', 'max:20', 'regex:/^[0-9+\s-]{8,20}$/'],
            'customer_email' => 'nullable|email|max:120',
            'package' => 'required|exists:packages,code',
            'custom_brief' => 'required|string|max:3000',
            'refs' => 'nullable|array|max:5',
            'refs.*' => 'image|max:5120',
        ], ['customer_wa.regex' => 'Nomor WhatsApp tidak valid.', 'refs.max' => 'Maksimal 5 gambar referensi.']);

        $package = Package::where('code', $v['package'])->firstOrFail();
        $order = Order::create([
            'type' => 'custom',
            'package_id' => $package->id,
            'status' => 'konsultasi',
            'customer_name' => $v['customer_name'],
            'customer_wa' => $v['customer_wa'],
            'customer_email' => $v['customer_email'] ?? null,
            'custom_brief' => $v['custom_brief'],
            'sections' => array_keys($package->availableSections()),
            'data' => Order::starterData(),
        ]);
        $refs = [];
        foreach ((array) $request->file('refs', []) as $f) {
            $refs[] = Uploads::image($f, 'orders/'.$order->code.'/referensi', 1800);
        }
        $order->update(['custom_refs' => $refs]);

        return redirect()->route('client.show', $order->token)
            ->with('ok', 'Permintaan full custom terkirim. Kami akan menghubungimu lewat WhatsApp dengan penawaran harga.');
    }
}
