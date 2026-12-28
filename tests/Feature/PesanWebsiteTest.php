<?php

namespace Tests\Feature;

use App\Models\Order;
use App\Models\User;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Http\UploadedFile;
use Tests\TestCase;

class PesanWebsiteTest extends TestCase
{
    use RefreshDatabase;

    protected $seed = true;

    private array $kontak = ['org_name' => 'SMP Contoh', 'customer_name' => 'Budi', 'customer_wa' => '081234567890'];

    protected function tearDown(): void
    {
        foreach (Order::pluck('code') as $code) {
            \Illuminate\Support\Facades\File::deleteDirectory(public_path('uploads/orders/'.$code));
        }
        parent::tearDown();
    }

    private function pesan(string $jasa, array $isi): Order
    {
        $this->post("/website-$jasa/pesan", $isi + $this->kontak)->assertSessionHasNoErrors()->assertRedirect();

        return Order::latest('id')->first();
    }

    public function test_form_terbuka_dan_halaman_jasa_menautkannya(): void
    {
        foreach (['sekolah', 'perusahaan'] as $j) {
            $this->get("/website-$j")->assertSee(url("/website-$j/pesan"), false)->assertSee(url("/website-$j/custom"), false)->assertSee('Pesan via WhatsApp');
            $this->get("/website-$j/pesan?paket=Gold")->assertOk();
            $this->get("/website-$j/pesan?paket[]=x&desain=tidak-ada")->assertOk();
            $this->get("/website-$j/custom?halaman[]=Beranda&halaman[][]=x")->assertOk();
        }
        $this->get('/website-lain/pesan')->assertNotFound();
    }

    public function test_perusahaan_domain_hosting_ditagih_terpisah(): void
    {
        $this->get('/website-perusahaan')->assertSee('Rp500.000')->assertDontSee('Gratis domain');
        $o = $this->pesan('perusahaan', ['desain' => 'Clean Blue and White', 'paket' => 'Bronze', 'halaman' => ['Beranda']]);
        $this->assertSame([500000, 400000, 125000, 900000], [$o->price, $o->extra_fee, $o->dp_amount, $o->total()]);
        $this->get("/order/{$o->token}")->assertOk()->assertSee('Domain + hosting tahun pertama')->assertSee('400.000');
        $this->assertSame(0, (int) $this->pesan('sekolah', ['desain' => 'Bold Navy and Gold', 'paket' => 'Bronze', 'halaman' => ['Beranda']])->extra_fee);
    }

    public function test_alur_lengkap_sampai_tayang(): void
    {
        $o = $this->pesan('sekolah', ['desain' => 'Bold Navy and Gold', 'paket' => 'Bronze', 'halaman' => ['PSB', 'Beranda', 'Profil', 'Guru', 'Berita', 'Galeri', 'Kontak']]);
        $this->assertSame([750000, 188000, 'menunggu_dp'], [$o->price, $o->dp_amount, $o->status]);
        $this->assertSame(['Beranda', 'Profil', 'Guru', 'Berita', 'Galeri'], $o->d('halaman')); // PSB khusus Platinum, kuota 5

        $k = "/order/{$o->token}";
        $aksi = fn (string $act, array $x = []) => $this->actingAs(User::first())->post("/admin/orders/{$o->id}/aksi", ['act' => $act] + $x);
        $this->get($k)->assertOk()->assertSee('SMP Contoh')->assertSee('188.000');
        $this->get("$k/data")->assertForbidden();
        $this->post("$k/bayar", ['type' => 'dp', 'proof' => UploadedFile::fake()->image('b.jpg')])->assertSessionHas('ok');
        $aksi('verify_dp', ['dp_received' => 188000]);
        $this->get($k)->assertSee('Isi data');
        $this->get("$k/data")->assertOk();
        $this->post("$k/data", ['drive' => 'javascript:alert(1)'])->assertSessionHasErrors('drive');
        $this->post("$k/data", ['profil' => 'Sekolah kami', 'logo' => UploadedFile::fake()->image('l.png'), 'foto' => [UploadedFile::fake()->image('1.jpg'), UploadedFile::fake()->image('2.jpg')]])->assertSessionHasNoErrors();
        $foto = $o->refresh()->d('materi.foto');
        $this->assertCount(2, $foto);
        $this->assertFileExists(public_path($o->d('materi.logo')));
        $this->post("$k/data", ['profil' => 'Sekolah kami', 'hapus_foto' => [$foto[0]], 'next' => 'submit'])->assertRedirect($k);
        $this->assertSame('pengerjaan', $o->refresh()->status);
        $this->assertSame([$foto[1]], $o->d('materi.foto'));
        $this->assertFileDoesNotExist(public_path($foto[0]));
        $this->get($k)->assertOk();

        $aksi('preview')->assertSessionHas('err'); // link website belum diisi
        $rincian = $this->kontak + ['desain' => 'Bold Navy and Gold', 'paket' => 'Bronze', 'halaman' => ['Beranda'], 'price' => 750000, 'extra_fee' => 0, 'dp_amount' => 188000, 'site_url' => 'https://smpcontoh.sch.id'];
        $this->post("/admin/orders/{$o->id}", $rincian)->assertSessionHasNoErrors();
        $this->assertSame('Sekolah kami', $o->refresh()->d('materi.profil')); // data klien tidak hilang
        $aksi('preview')->assertSessionHas('ok');
        foreach ([1, 2, 3] as $n) {
            $this->post("$k/revisi", ['body' => "Revisi $n"])->assertSessionHas('ok');
        }
        $this->post("$k/revisi", ['body' => 'Revisi 4'])->assertSessionHas('err');
        $this->get($k)->assertOk()->assertSee('Kuota revisi sudah habis');
        $aksi('preview');
        $this->post("$k/setuju")->assertSessionHas('ok');
        $this->get($k)->assertSee('562.000');
        $aksi('verify_full')->assertSessionHas('ok');
        $o->refresh();
        $this->assertSame('aktif', $o->status);
        $this->assertNull($o->slug);
        $this->assertEqualsWithDelta(365, now()->diffInDays($o->active_until), 1);
        $this->get($k)->assertOk()->assertSee('https://smpcontoh.sch.id');
        $this->get("/admin/orders/{$o->id}")->assertOk();
        $this->get("/admin/orders/{$o->id}/data")->assertOk();
        $this->get('/admin')->assertOk();
        $this->get('/admin/tayang?jasa=sekolah')->assertSee('SMP Contoh');
        $this->get('/admin/tayang?jasa=undangan')->assertDontSee('SMP Contoh');
        $this->post("$k/ulasan", ['rating' => 5, 'body' => 'Ulasan sekolah', 'name' => 'Budi']);
        $o->review()->update(['is_published' => true]);
        $this->get('/invitation')->assertOk()->assertDontSee('Ulasan sekolah');
    }

    public function test_full_custom_perusahaan(): void
    {
        $this->post('/website-perusahaan/custom', $this->kontak + ['custom_brief' => 'Seperti contoh', 'halaman' => ['Rekrutmen', 'Beranda'], 'refs' => [UploadedFile::fake()->image('r.jpg')]])->assertSessionHasNoErrors();
        $o = Order::latest('id')->first();
        $this->assertSame(['konsultasi', 'custom', 'perusahaan'], [$o->status, $o->type, $o->service]);
        $this->assertSame(['Beranda', 'Rekrutmen'], $o->d('halaman'));
        $this->assertTrue($o->canRevise());
        $this->get("/order/{$o->token}")->assertOk()->assertSee('Menunggu penawaran');
        $this->actingAs(User::first())->get("/admin/orders/{$o->id}")->assertOk()->assertSee('Seperti contoh');
        $this->get('/admin/full-custom')->assertOk()->assertSee('Website perusahaan custom');
        $this->get('/admin')->assertOk()->assertSee('SMP Contoh');
    }

    public function test_isian_salah_ditolak(): void
    {
        $this->post('/website-sekolah/pesan', $this->kontak + ['desain' => 'X', 'paket' => 'Ruby', 'halaman' => []])->assertSessionHasErrors(['desain', 'paket', 'halaman']);
        $this->assertSame(0, Order::count());
    }

    public function test_pesanan_undangan_tetap_jalan(): void
    {
        $t = \App\Models\Template::where('is_active', true)->first();
        $this->post("/pesan/{$t->getRouteKey()}", ['package' => 'gold', 'customer_name' => 'Ani', 'customer_wa' => '081234567890'])->assertSessionHasNoErrors();
        $o = Order::latest('id')->first();
        $this->assertFalse($o->refresh()->isWeb());
        $this->get("/order/{$o->token}")->assertOk();
        $this->actingAs(User::first())->get("/admin/orders/{$o->id}")->assertOk();
        $this->get('/admin/orders')->assertOk()->assertSee('Undangan');
    }
}
