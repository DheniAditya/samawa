<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"></head>
<body style="margin:0;background:#F1F5F9;font-family:Arial,Helvetica,sans-serif;color:#0F172A">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td align="center" style="padding:28px 14px">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:480px;background:#fff;border-radius:14px;overflow:hidden">
<tr><td style="background:#0B2246;padding:18px 24px;color:#fff;font-size:20px;font-weight:bold">{{ config('shafwah.brand') }}</td></tr>
<tr><td style="padding:24px;font-size:15px;line-height:1.6">
<p style="margin:0 0 14px">Ada permintaan untuk mengatur ulang kata sandi admin. Klik tombol ini untuk membuat kata sandi baru:</p>
<p style="margin:0 0 18px"><a href="{{ $url }}" style="display:inline-block;background:#0B6BD3;color:#fff;text-decoration:none;font-weight:bold;padding:12px 22px;border-radius:10px">Buat kata sandi baru</a></p>
<p style="margin:0 0 14px">Tautan berlaku {{ $menit }} menit dan hanya bisa dipakai sekali.</p>
<p style="margin:0 0 14px;color:#475569">Kalau kamu tidak memintanya, abaikan email ini. Kata sandi lama tetap berlaku.</p>
<p style="margin:0;font-size:12px;color:#64748B;word-break:break-all">Tombol tidak bisa diklik? Salin alamat ini ke browser:<br>{{ $url }}</p>
</td></tr></table></td></tr></table></body></html>
