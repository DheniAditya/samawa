<?php

namespace App\Http\Controllers\Admin;

use App\Http\Controllers\Controller;
use App\Models\User;
use Illuminate\Http\Request;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Facades\Password;
use Illuminate\Support\Str;
use Illuminate\Validation\Rules\Password as Aturan;
use Throwable;

/** Lupa kata sandi admin: tautan sekali pakai dikirim ke email admin. */
class PasswordController extends Controller
{
    public function request()
    {
        return view('admin.password-email');
    }

    public function email(Request $request)
    {
        $data = $request->validate(['email' => 'required|email']);

        if (app()->isProduction() && in_array(config('mail.default'), ['log', 'array'], true)) {
            return back()->withInput()->with('err', 'Pengiriman email belum diatur di server. Isi bagian MAIL_ di file .env dulu.');
        }
        try {
            Password::sendResetLink(['email' => $data['email'], 'is_admin' => true]);
        } catch (Throwable $e) {
            report($e);

            return back()->withInput()->with('err', 'Email gagal dikirim. Periksa bagian MAIL_ di file .env, lalu coba lagi.');
        }

        if (config('mail.default') === 'log') {
            return back()->with('ok', 'Mode laptop (MAIL_MAILER=log): email TIDAK dikirim ke inbox. Kalau email itu terdaftar sebagai admin, tautannya ada di bagian paling bawah file storage/logs/laravel.log.');
        }

        // Jawaban sama untuk email terdaftar maupun tidak, supaya email admin tidak bisa ditebak dari sini.
        return back()->with('ok', 'Kalau email itu terdaftar sebagai admin, tautan untuk membuat kata sandi baru sudah dikirim. Cek juga folder Spam. Belum masuk? Tunggu 1 menit sebelum meminta lagi.');
    }

    public function edit(Request $request, string $token)
    {
        return response()->view('admin.password-reset', ['token' => $token, 'email' => (string) $request->query('email')])
            ->header('Referrer-Policy', 'no-referrer');
    }

    public function update(Request $request)
    {
        $data = $request->validate([
            'token' => 'required|string',
            'email' => 'required|email',
            'password' => ['required', 'string', 'confirmed', Aturan::min(10)->letters()->numbers()],
        ], [
            'password.confirmed' => 'Ulangi kata sandi harus sama.',
            'password.min' => 'Kata sandi minimal 10 karakter.',
            'password.letters' => 'Kata sandi harus memuat huruf.',
            'password.numbers' => 'Kata sandi harus memuat angka.',
        ]);

        $status = Password::reset($data + ['is_admin' => true], function (User $user, string $password) {
            $user->forceFill(['password' => $password, 'remember_token' => Str::random(60), 'email_verified_at' => $user->email_verified_at ?? now()])->save();
            // Keluarkan perangkat lain yang masih masuk dengan kata sandi lama.
            if (config('session.driver') === 'database') {
                DB::table(config('session.table', 'sessions'))->where('user_id', $user->id)->delete();
            }
        });

        return $status === Password::PASSWORD_RESET
            ? redirect()->route('admin.login')->with('ok', 'Kata sandi baru tersimpan. Silakan masuk.')
            : redirect()->route('admin.password.request')->with('err', 'Tautan sudah tidak berlaku atau sudah dipakai. Minta tautan baru di sini.');
    }
}
