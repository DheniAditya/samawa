<?php

namespace Tests\Feature;

use App\Models\Order;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Facades\File;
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

    public function test_setiap_desain_punya_demo_lengkap(): void
    {
        $info = File::json(resource_path('jasa/demo/info.json'));
        foreach (['sekolah', 'perusahaan'] as $kode) {
            $katalog = $this->get('/website-'.$kode);
            foreach (array_keys(config("jasa.$kode.desain")) as $nama) {
                $slug = Str::slug($nama);
                $alamat = "/website-$kode/desain/$slug";
                $katalog->assertSee('data-demo="'.url($alamat).'"', false);
                $this->assertSame($nama, $info[$kode][$slug]['nama']);
                $this->assertCount(6, $info[$kode][$slug]['halaman']);
                foreach (array_keys($info[$kode][$slug]['halaman']) as $halaman) {
                    $isi = $this->get("$alamat/$halaman")->assertOk()->getContent();
                    $this->assertDoesNotMatchRegularExpression('/@[UF]@|@@\w/', $isi);
                    preg_match_all('#/(jasa/foto/[\w-]+\.webp)#', $isi, $foto);
                    foreach (array_unique($foto[1]) as $f) {
                        $this->assertFileExists(public_path($f));
                    }
                    preg_match_all('#href="'.preg_quote(url($alamat), '#').'(?:/(\w+))?"#', $isi, $tautan);
                    $this->assertEmpty(array_diff(array_filter($tautan[1]), array_keys($info[$kode][$slug]['halaman'])));
                }
            }
        }
        $this->get('/website-sekolah/desain/tidak-ada')->assertNotFound();
        $this->get('/website-sekolah/desain/bold-navy-and-gold/layanan')->assertNotFound();
        $this->get('/website-perusahaan/desain/bold-navy-and-gold')->assertNotFound();
    }

    public function test_alamat_jasa_tidak_bisa_dipakai_undangan(): void
    {
        foreach (['invitation', 'website-sekolah', 'website-perusahaan', 'buatwebsekolah', 'buatwebperusahaan', 'jasa', 'cara-order', 'bantuan'] as $slug) {
            $this->assertContains($slug, Order::reservedSlugs());
        }
    }
}
