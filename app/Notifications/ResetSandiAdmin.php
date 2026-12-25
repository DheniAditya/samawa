<?php

namespace App\Notifications;

use Illuminate\Notifications\Messages\MailMessage;
use Illuminate\Notifications\Notification;

class ResetSandiAdmin extends Notification
{
    public function __construct(private string $token)
    {
    }

    public function via(object $notifiable): array
    {
        return ['mail'];
    }

    public function toMail(object $notifiable): MailMessage
    {
        $path = route('admin.password.reset', ['token' => $this->token, 'email' => $notifiable->email], false);
        // Di hosting alamatnya selalu dari APP_URL, bukan dari permintaan, supaya tautan tidak bisa diarahkan ke situs lain.
        $url = app()->isProduction() ? rtrim((string) config('app.url'), '/').$path : url($path);

        return (new MailMessage)
            ->subject('Atur ulang kata sandi admin '.config('shafwah.brand'))
            ->view(['html' => 'emails.reset-sandi', 'text' => 'emails.reset-sandi-teks'], [
                'url' => $url,
                'menit' => config('auth.passwords.users.expire'),
            ]);
    }
}
