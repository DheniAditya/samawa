<?php

namespace Tests\Feature;

use App\Models\Order;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Str;
use Tests\TestCase;

class JasaTest extends TestCase
{
    use RefreshDatabase;

    protected $seed = true;

    public function test_halaman_depan_menautkan_semua_jasa(): void
    {
        $r = $this->get('/')->assertOk();
        foreach (['/invitation', '/website-sekolah', '/website-perusahaan'] as $alamat) {
            $r->assertSee(url($alamat), false);
            $this->get($alamat)->assertOk();
        }
    }

    public function test_navbar_depan_membuka_cara_order_dan_bantuan(): void
    {
        foreach (['/', '/cara-order', '/bantuan'] as $alamat) {
            $r = $this->get($alamat)->assertOk();
            $r->assertSee('href="'.url('/cara-order').'"', false)->assertSee('href="'.url('/bantuan').'"', false);
        }
        $this->get('/cara-order')->assertSee('Bayar DP minimal '.config('shafwah.dp_percent').'%');
        $this->get('/bantuan')->assertSee('Hubungi admin')->assertSee(config('shafwah.admin_wa'));
    }

    public function test_alamat_lama_dialihkan(): void
    {
        $this->get('/buatwebsekolah')->assertRedirect('/website-sekolah');
        $this->get('/buatwebperusahaan')->assertRedirect('/website-perusahaan');
    }

    public function test_setiap_desain_punya_gambar(): void
    {
        foreach (['sekolah', 'perusahaan'] as $kode) {
            $r = $this->get('/website-'.$kode);
            foreach (config("jasa.$kode.desain") as $nama => $kata) {
                $r->assertSee('data-nama="'.$nama.'"', false);
                foreach (['', '-kecil'] as $ukuran) {
                    $this->assertFileExists(public_path("jasa/$kode/desain/".Str::slug($nama).$ukuran.'.webp'));
                }
            }
        }
    }

    public function test_alamat_jasa_tidak_bisa_dipakai_undangan(): void
    {
        foreach (['invitation', 'website-sekolah', 'website-perusahaan', 'buatwebsekolah', 'buatwebperusahaan', 'jasa', 'cara-order', 'bantuan'] as $slug) {
            $this->assertContains($slug, Order::reservedSlugs());
        }
    }
}
