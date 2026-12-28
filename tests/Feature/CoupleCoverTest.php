<?php

namespace Tests\Feature;

use App\Models\Order;
use App\Models\Package;
use App\Models\Template;
use App\Models\User;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Http\UploadedFile;
use Illuminate\Support\Facades\File;
use Tests\TestCase;

/** Desain berlatar foto mempelai: cover memakai foto klien, bukan foto contoh. */
class CoupleCoverTest extends TestCase
{
    use RefreshDatabase;

    protected $seed = true;

    private const SLUGS = ['endless-road', 'pine-promise', 'daisy-crown', 'golden-hour', 'lilac-duet', 'azure-vow', 'marigold-story', 'garden-vow', 'blossom-letter', 'lily-letter'];

    private function order(string $slug): Order
    {
        $p = Package::orderByDesc('price')->first();
        $data = Order::starterData();
        $data['mempelai']['wanita']['panggilan'] = 'Khadijah';
        $data['mempelai']['pria']['panggilan'] = 'Muhammad';

        return Order::create(['type' => 'template', 'template_id' => Template::where('slug', $slug)->value('id'), 'package_id' => $p->id, 'status' => 'pengisian_data', 'customer_name' => 'Uji', 'customer_wa' => '6281', 'sections' => array_keys($p->availableSections()), 'data' => $data, 'price' => $p->price, 'dp_amount' => 0]);
    }

    protected function tearDown(): void
    {
        foreach (Order::pluck('code') as $c) {
            File::deleteDirectory(public_path('uploads/orders/'.$c));
        }
        parent::tearDown();
    }

    public function test_demo_and_catalogue_render(): void
    {
        $this->get('/invitation')->assertOk()->assertSee('cc-thumb', false);
        foreach (self::SLUGS as $s) {
            $this->get("/desain/$s/demo?paket=gold")->assertOk()->assertSee('couple-inv', false)->assertSee('id="openBtn"', false);
        }
        $this->get('/desain/terracotta/demo')->assertOk()->assertDontSee('couple-inv', false)->assertSee('id="openBtn"', false);
    }

    public function test_client_photos_fill_the_cover(): void
    {
        foreach (['azure-vow' => ['photo_wanita', 'photo_pria'], 'endless-road' => ['photo_cover']] as $slug => $files) {
            $o = $this->order($slug);
            $this->get(route('invite.preview', $o->token))->assertOk()->assertSee('cc-empty', false)->assertDontSee('img/demo/', false);
            $up = [];
            foreach ($files as $f) {
                $up[$f] = UploadedFile::fake()->image("$f.jpg", 1200, 1800);
            }
            $data = $o->data;
            $data['cover']['fokus'] = ['wanita' => ['x' => 40, 'y' => 10, 'z' => 130], 'bersama' => ['x' => 30, 'y' => 60, 'z' => 100]];
            $this->get(route('client.data', $o->token))->assertOk()->assertSee('Atur posisi foto di cover');
            $this->post(route('client.data.update', $o->token), ['data' => $data] + $up)->assertSessionHasNoErrors();
            $o->refresh();
            $path = $slug === 'azure-vow' ? $o->d('mempelai.wanita.foto') : $o->d('cover.foto');
            $this->assertFileExists(public_path($path));
            $this->get(route('invite.preview', $o->token))->assertOk()->assertSee($path, false)->assertDontSee('cc-empty', false)
                ->assertSee($slug === 'azure-vow' ? '--p:40% 10%' : '--p:30% 60%', false);
            // simpan ulang tanpa memilih file: foto tidak hilang
            $this->post(route('client.data.update', $o->token), ['data' => $o->data]);
            $this->assertSame($path, $slug === 'azure-vow' ? $o->fresh()->d('mempelai.wanita.foto') : $o->fresh()->d('cover.foto'));
        }
    }

    public function test_saving_theme_keeps_layout(): void
    {
        $t = Template::where('slug', 'golden-hour')->first();
        $this->actingAs(User::where('is_admin', true)->first());
        $this->get(route('admin.templates.edit', $t))->assertOk()->assertSee('Warna gelap cover');
        $theme = $t->theme;
        $theme['cover']['couple'] = ['bg' => '#112233', 'btn' => '#ffffff', 'btn_fg' => '#112233'];
        unset($theme['demo'], $theme['people']);
        $this->post(route('admin.templates.update', $t), ['name' => $t->name, 'category' => $t->category, 'is_active' => 1, 'theme' => $theme])->assertSessionHasNoErrors();
        $n = $t->fresh();
        $this->assertSame('#112233', $n->t('cover.couple.bg'));
        $this->assertSame('split', $n->t('cover.couple.kind'));
        $this->assertSame($t->t('people'), $n->t('people'));
        $this->assertSame('duo', $n->sec()['band']);
    }

    public function test_new_designs_take_requested_catalogue_positions(): void
    {
        $sort = fn ($s) => (int) Template::where('slug', $s)->value('sort');
        $this->assertSame(2, $sort('pine-promise'));

        // database lama: Cascade Lily sudah dipindah admin ke nomor 2, desain baru belum ada
        Template::whereIn('slug', self::SLUGS)->delete();
        Template::where('slug', 'cascade-lily')->first()->moveTo(2);
        $damask = $sort('damask-biru');
        $third = Template::where('sort', 3)->value('slug');
        $this->seed();
        $this->assertSame([2, $damask, 3], [$sort('pine-promise'), $sort('daisy-crown'), $sort($third)]);
        $this->assertSame(Template::count(), Template::distinct()->count('sort'));

        Template::where('slug', 'pine-promise')->first()->moveTo(9);
        $this->seed();
        $this->assertSame(9, $sort('pine-promise'));
    }
}
