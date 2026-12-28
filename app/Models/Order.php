<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;
use Illuminate\Support\Arr;
use Illuminate\Support\Str;

class Order extends Model
{
    protected $guarded = [];

    protected $casts = [
        'sections' => 'array',
        'data' => 'array',
        'custom_refs' => 'array',
        'discount_review' => 'boolean',
        'discount_asset' => 'boolean',
        'dp_paid_at' => 'datetime',
        'full_paid_at' => 'datetime',
        'published_at' => 'datetime',
        'active_until' => 'datetime',
    ];

    public const ACTIVE = ['aktif'];
    public const HISTORY = ['selesai', 'batal'];

    protected static function booted(): void
    {
        static::creating(function (Order $o) {
            $o->token ??= Str::random(40);
            $o->code ??= self::nextCode();
        });
    }

    public static function nextCode(): string
    {
        $prefix = 'SMW-'.now()->format('ym').'-';
        $last = static::where('code', 'like', $prefix.'%')->orderByDesc('code')->value('code');
        $n = $last ? ((int) substr($last, -4)) + 1 : 1;

        return $prefix.str_pad((string) $n, 4, '0', STR_PAD_LEFT);
    }

    // Relasi ---------------------------------------------------------------

    public function template()
    {
        return $this->belongsTo(Template::class);
    }

    public function package()
    {
        return $this->belongsTo(Package::class);
    }

    public function revisions()
    {
        return $this->hasMany(OrderRevision::class)->latest();
    }

    public function rsvps()
    {
        return $this->hasMany(Rsvp::class)->latest();
    }

    public function wishes()
    {
        return $this->hasMany(Wish::class)->latest();
    }

    public function review()
    {
        return $this->hasOne(Review::class);
    }

    // Harga ----------------------------------------------------------------

    public function subtotal(): int
    {
        return (int) $this->price + (int) $this->extra_fee;
    }

    public function discountAssetAmount(): int
    {
        return $this->discount_asset ? (int) round($this->subtotal() * config('shafwah.discount_asset') / 100) : 0;
    }

    public function total(): int
    {
        return max(0, $this->subtotal() - $this->discountAssetAmount());
    }

    public function remaining(): int
    {
        if ($this->full_paid_at) {
            return 0;
        }

        return max(0, $this->total() - ($this->dp_paid_at ? (int) $this->dp_amount : 0));
    }

    public static function computeDp(int $amount): int
    {
        // dibulatkan ke ribuan terdekat
        return (int) (round($amount * config('shafwah.dp_percent') / 100 / 1000) * 1000);
    }

    public static function rupiah(int $n): string
    {
        return 'Rp'.number_format($n, 0, ',', '.');
    }

    // Revisi ---------------------------------------------------------------

    public function revisionQuota(): int
    {
        return (int) ($this->package?->revision_quota ?? 0);
    }

    public function revisionsLeft(): int
    {
        return max(0, $this->revisionQuota() - $this->revisions_used);
    }

    // Section & fitur ------------------------------------------------------

    public function hasFeature(string $feature): bool
    {
        return (bool) $this->package?->has($feature);
    }

    /** Daftar key section yang tampil, urut sesuai config. */
    public function sectionKeys(): array
    {
        $all = config('shafwah.sections');
        $chosen = $this->sections ?: array_keys($this->package?->availableSections() ?? $all);

        return collect($all)
            ->filter(fn ($s, $k) => ($s['required'] ?? false) || in_array($k, $chosen, true))
            ->filter(fn ($s) => empty($s['feature']) || $this->hasFeature($s['feature']))
            ->keys()->all();
    }

    // Data undangan ---------------------------------------------------------

    public function d(string $key, $default = null)
    {
        $v = data_get($this->data ?? [], $key);

        return ($v === null || $v === '' || $v === []) ? $default : $v;
    }

    public function coupleTitle(): string
    {
        $a = $this->d('mempelai.wanita.panggilan', 'Mempelai');
        $b = $this->d('mempelai.pria.panggilan', 'Mempelai');

        return $this->d('mempelai.urutan') === 'pria' ? "$b & $a" : "$a & $b";
    }

    public function firstEvent(): ?array
    {
        return Arr::first($this->d('acara', []));
    }

    /** Acara akad: acara yang namanya memuat "akad"; bila tidak ada, acara pertama. */
    public function akadEvent(): ?array
    {
        $acara = $this->d('acara', []);

        return Arr::first($acara, fn ($ev) => str_contains(mb_strtolower($ev['nama'] ?? ''), 'akad')) ?? Arr::first($acara);
    }

    // Status ---------------------------------------------------------------

    public function statusLabel(): string
    {
        return config('shafwah.statuses.'.$this->status, $this->status);
    }

    public function isLive(): bool
    {
        return $this->status === 'aktif' && (! $this->active_until || $this->active_until->isFuture());
    }

    public function canEditData(): bool
    {
        return in_array($this->status, ['pengisian_data', 'pengerjaan', 'preview', 'revisi', 'menunggu_pelunasan', 'aktif'], true);
    }

    public function publicUrl(): ?string
    {
        return $this->slug ? route('invite.show', $this->slug) : null;
    }

    public function previewUrl(): string
    {
        return route('invite.preview', $this->token);
    }

    public function clientUrl(): string
    {
        return route('client.show', $this->token);
    }

    public function ensureSlug(): void
    {
        if ($this->slug) {
            return;
        }
        $base = Str::slug($this->d('mempelai.wanita.panggilan', '').'-'.$this->d('mempelai.pria.panggilan', '')) ?: 'undangan';
        if (in_array($base, self::reservedSlugs(), true)) {
            $base .= '-wedding';
        }
        $slug = $base;
        $i = 2;
        while (static::where('slug', $slug)->where('id', '!=', $this->id)->exists()) {
            $slug = $base.'-'.$i++;
        }
        $this->slug = $slug;
    }

    public static function reservedSlugs(): array
    {
        return ['admin', 'login', 'logout', 'pesan', 'order', 'desain', 'custom', 'u', 'p', 'uploads', 'templates', 'css', 'js', 'img', 'storage', 'up', 'demo', 'invitation', 'undangan', 'jasa', 'website-sekolah', 'website-perusahaan', 'cara-order', 'bantuan', 'buatwebsekolah', 'buatwebperusahaan'];
    }

    /** Undangan yang masa tayangnya habis dipindah ke history. */
    public static function expireDue(): int
    {
        return static::where('status', 'aktif')->whereNotNull('active_until')->where('active_until', '<', now())->update(['status' => 'selesai']);
    }

    public function publish(): void
    {
        $this->ensureSlug();
        $this->status = 'aktif';
        $this->published_at ??= now();
        $days = (int) ($this->package?->active_days ?? 30);
        $this->active_until ??= now()->addDays($days);
    }

    /** Isian awal untuk pesanan baru: teks standar terisi, data pribadi kosong. */
    public static function starterData(): array
    {
        $d = self::demoData();

        return [
            'cover' => $d['cover'],
            'ayat' => $d['ayat'],
            'mempelai' => [
                'urutan' => 'wanita',
                'pembuka' => $d['mempelai']['pembuka'],
                'wanita' => ['nama' => '', 'panggilan' => '', 'ayah' => '', 'ibu' => '', 'anak_ke' => '', 'instagram' => '', 'foto' => null],
                'pria' => ['nama' => '', 'panggilan' => '', 'ayah' => '', 'ibu' => '', 'anak_ke' => '', 'instagram' => '', 'foto' => null],
            ],
            'acara' => [
                ['nama' => 'Akad Nikah', 'tanggal' => '', 'mulai' => '', 'selesai' => '', 'tempat' => '', 'kota' => '', 'alamat' => '', 'maps' => ''],
                ['nama' => 'Resepsi', 'tanggal' => '', 'mulai' => '', 'selesai' => '', 'tempat' => '', 'kota' => '', 'alamat' => '', 'maps' => ''],
            ],
            'story' => [],
            'galeri' => [],
            'gift' => ['pengantar' => $d['gift']['pengantar'], 'rekening' => [], 'kado_nama' => '', 'kado_hp' => '', 'alamat_kado' => ''],
            'rsvp' => ['batas' => '', 'wa' => ''],
            'terimakasih' => $d['terimakasih'],
            'musik' => ['youtube' => ''],
        ];
    }

    /** Akad contoh untuk cover di katalog (sama dengan yang tampil di demo undangan). */
    public static function demoAkad(): array
    {
        static $akad;

        return $akad ??= self::demoData()['acara'][0];
    }

    /** Data contoh untuk demo template. */
    public static function demoData(?Template $template = null): array
    {
        $ph = $template?->demoPhotos() ?? [
            'wanita' => 'img/demo/w-daisy-warm.jpg', 'pria' => 'img/demo/m-tux-garden.jpg',
            'galeri' => ['img/demo/w-daisy-warm.jpg', 'img/demo/m-tux-garden.jpg', 'img/demo/g1.jpg', 'img/demo/w-daisy-sun.jpg', 'img/demo/g6.jpg', 'img/demo/m-grey-garden.jpg'],
        ];

        $bride = $template?->t('demo.nama', 'Anindya') ?? 'Anindya';

        return [
            'cover' => ['judul' => 'The Wedding of'],
            'ayat' => [
                'arab' => 'وَمِنْ آيَاتِهِ أَنْ خَلَقَ لَكُمْ مِنْ أَنْفُسِكُمْ أَزْوَاجًا لِتَسْكُنُوا إِلَيْهَا وَجَعَلَ بَيْنَكُمْ مَوَدَّةً وَرَحْمَةً',
                'arti' => 'Dan di antara tanda-tanda kebesaran-Nya ialah Dia menciptakan pasangan-pasangan untukmu dari jenismu sendiri, agar kamu cenderung dan merasa tenteram kepadanya, dan Dia menjadikan di antaramu rasa kasih dan sayang.',
                'sumber' => 'QS. Ar-Rum: 21',
            ],
            'mempelai' => [
                'urutan' => 'wanita',
                'pembuka' => 'Dengan memohon rahmat dan ridho Allah SWT, kami bermaksud menyelenggarakan pernikahan putra-putri kami:',
                'wanita' => ['nama' => $bride.' Putri Wijaya', 'panggilan' => $bride, 'ayah' => 'Bapak Hendra Wijaya', 'ibu' => 'Ibu Sari Wulandari', 'anak_ke' => 'Putri pertama', 'instagram' => '', 'foto' => $ph['wanita']],
                'pria' => ['nama' => 'Raka Pratama Santoso', 'panggilan' => 'Raka', 'ayah' => 'Bapak Agus Santoso', 'ibu' => 'Ibu Dewi Lestari', 'anak_ke' => 'Putra kedua', 'instagram' => '', 'foto' => $ph['pria']],
            ],
            'acara' => [
                ['nama' => 'Akad Nikah', 'tanggal' => now()->addMonths(2)->format('Y-m-d'), 'mulai' => '08:00', 'selesai' => '10:00', 'tempat' => 'Masjid Al-Hikmah', 'kota' => 'Surakarta', 'alamat' => 'Jl. Melati No. 12, Banjarsari, Surakarta', 'maps' => 'https://maps.google.com/?q=Surakarta'],
                ['nama' => 'Resepsi', 'tanggal' => now()->addMonths(2)->format('Y-m-d'), 'mulai' => '11:00', 'selesai' => '14:00', 'tempat' => 'Gedung Graha Mawar', 'kota' => 'Surakarta', 'alamat' => 'Jl. Anggrek No. 8, Surakarta', 'maps' => 'https://maps.google.com/?q=Surakarta'],
            ],
            'story' => [
                ['waktu' => '2019', 'judul' => 'Awal Bertemu', 'isi' => 'Kami pertama kali bertemu di sebuah kegiatan kampus di Surakarta.'],
                ['waktu' => '2023', 'judul' => 'Saling Mengenal', 'isi' => 'Perlahan kami saling mengenal dan memantapkan niat.'],
                ['waktu' => '2025', 'judul' => 'Lamaran', 'isi' => 'Dengan restu kedua keluarga, kami melangsungkan lamaran.'],
            ],
            'galeri' => $ph['galeri'],
            'gift' => [
                'pengantar' => 'Doa restu Anda merupakan karunia yang sangat berarti bagi kami. Jika ingin memberikan tanda kasih, dapat melalui:',
                'rekening' => [
                    ['bank' => 'BSI', 'nomor' => '7123456789', 'nama' => $bride.' Putri Wijaya'],
                    ['bank' => 'BCA', 'nomor' => '8012345678', 'nama' => 'Raka Pratama Santoso'],
                ],
                'kado_nama' => $bride.' Putri Wijaya',
                'kado_hp' => '62123456789',
                'alamat_kado' => 'Jl. Melati No. 12, Banjarsari, Surakarta',
            ],
            'rsvp' => ['batas' => now()->addMonths(2)->subWeek()->format('Y-m-d'), 'wa' => ''],
            'terimakasih' => [
                'pesan' => 'Merupakan suatu kehormatan dan kebahagiaan bagi kami apabila Bapak/Ibu/Saudara/i berkenan hadir dan memberikan doa restu.',
                'penutup' => 'Kami yang berbahagia',
            ],
            'musik' => ['youtube' => config('shafwah.default_music')],
        ];
    }
}
