<?php

namespace Tests\Feature;

use App\Models\User;
use App\Notifications\ResetSandiAdmin;
use Database\Seeders\DatabaseSeeder;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Facades\Hash;
use Illuminate\Support\Facades\Notification;
use Tests\TestCase;

class ResetSandiTest extends TestCase
{
    use RefreshDatabase;

    private function admin(): User
    {
        User::query()->delete(); // admin bawaan dari uji lain

        return User::create(['name' => 'Admin', 'email' => 'admin@contoh.test', 'password' => 'lama-lama-12', 'is_admin' => true]);
    }

    public function test_alur_reset_sekali_pakai(): void
    {
        Notification::fake();
        $u = $this->admin();
        $this->post('/admin/lupa-sandi', ['email' => $u->email])->assertSessionHas('ok');
        $url = null;
        Notification::assertSentTo($u, ResetSandiAdmin::class, function ($n) use ($u, &$url) {
            $url = $n->toMail($u)->viewData['url'];

            return true;
        });
        $this->get($url)->assertOk()->assertSee($u->email);
        $token = basename(parse_url($url, PHP_URL_PATH));
        $isi = ['token' => $token, 'email' => $u->email, 'password' => 'SandiBaru2027', 'password_confirmation' => 'SandiBaru2027'];

        $this->post('/admin/sandi-baru', ['password' => 'pendek', 'password_confirmation' => 'pendek'] + $isi)->assertSessionHasErrors('password');
        $this->post('/admin/sandi-baru', $isi)->assertRedirect('/admin/login');
        $this->assertTrue(Hash::check('SandiBaru2027', $u->fresh()->password));
        $this->post('/admin/sandi-baru', $isi)->assertRedirect('/admin/lupa-sandi')->assertSessionHas('err');

        $this->seed(DatabaseSeeder::class); // db:seed tidak menimpa sandi
        $this->assertTrue(Hash::check('SandiBaru2027', User::where('is_admin', true)->sole()->password));
        $this->post('/admin/login', ['email' => User::where('is_admin', true)->sole()->email, 'password' => 'SandiBaru2027'])->assertRedirect('/admin');
    }

    public function test_email_tidak_dikenal_dijawab_sama(): void
    {
        Notification::fake();
        $this->admin();
        User::create(['name' => 'Bukan admin', 'email' => 'lain@contoh.test', 'password' => 'x-lama-lama-1', 'is_admin' => false]);
        foreach (['tidak@ada.test', 'lain@contoh.test'] as $e) {
            $this->post('/admin/lupa-sandi', ['email' => $e])->assertSessionHas('ok');
        }
        Notification::assertNothingSent();
    }

    public function test_tautan_di_hosting_memakai_app_url(): void
    {
        $this->app['env'] = 'production';
        config(['app.url' => 'https://contoh.test']);
        $url = (new ResetSandiAdmin('abc'))->toMail($this->admin())->viewData['url'];
        $this->assertStringStartsWith('https://contoh.test/admin/sandi-baru/abc?', $url);
    }
}
