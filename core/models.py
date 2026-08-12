from django.db import models

class ProfilDesa(models.Model):
    judul = models.CharField(max_length=200, default="Profil Desa Sumberagung")
    tentang = models.TextField(blank=True, help_text="Gambaran umum desa")
    sejarah = models.TextField(blank=True, help_text="Sejarah Desa Sumberagung")
    geografis = models.TextField(blank=True, help_text="Kondisi wilayah dan demografi")
    demografi = models.TextField(blank=True, help_text="Data demografi & kependudukan")
    lokasi_alamat = models.CharField(max_length=255, default="Dusun Bojong, RT 002 / RW 005, Desa Sumberagung, Kec. Weleri, Kab. Kendal, Jawa Tengah 51355")
    video_url = models.URLField(blank=True, help_text="Link video profil (Youtube/Vimeo)")
    updated_at = models.DateTimeField(auto_now=True)

    @property
    def embed_video_url(self):
        if not self.video_url:
            return ""
        url = self.video_url.strip()
        if "embed/" in url:
            return url
        if "youtube.com/watch?v=" in url:
            video_id = url.split("v=")[1].split("&")[0]
            return f"https://www.youtube.com/embed/{video_id}"
        if "youtu.be/" in url:
            video_id = url.split("youtu.be/")[1].split("?")[0]
            return f"https://www.youtube.com/embed/{video_id}"
        return url

    def __str__(self):

        return self.judul


class PotensiDesa(models.Model):
    KATEGORI_CHOICES = [
        ('pertanian', 'Pertanian'),
        ('peternakan', 'Peternakan'),
        ('umkm', 'UMKM & Perdagangan'),
        ('budaya', 'Budaya & Tradisi'),
        ('lainnya', 'Potensi Lainnya'),
    ]
    judul = models.CharField(max_length=200)
    kategori = models.CharField(max_length=50, choices=KATEGORI_CHOICES, default='pertanian')
    ringkasan = models.TextField(help_text="Ringkasan singkat potensi")
    deskripsi_lengkap = models.TextField(blank=True)
    gambar = models.ImageField(upload_to='potensi/', blank=True, null=True)
    icon_name = models.CharField(max_length=50, default='agriculture', help_text="Material Symbol icon identifier")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Potensi Desa"
        verbose_name_plural = "Potensi Desa"
        ordering = ['id']

    def __str__(self):
        return f"{self.judul} ({self.get_kategori_display()})"


class ProgramPemberdayaan(models.Model):
    SEKTOR_CHOICES = [
        ('umkm', 'Ekonomi & UMKM'),
        ('kesehatan', 'Kesehatan Masyarakat'),
        ('lingkungan', 'Lingkungan Hijau'),
        ('edukasi', 'Edukasi Kreatif'),
    ]

    # 1. Nama Program & Sektor
    nama_program = models.CharField(max_length=220, verbose_name="Nama Program")
    slug = models.SlugField(max_length=240, unique=True, blank=True)
    kategori_sektor = models.CharField(max_length=50, choices=SEKTOR_CHOICES, default='umkm', verbose_name="Sektor Program")
    icon_name = models.CharField(max_length=50, default="storefront", help_text="Contoh: storefront, health_and_safety, eco, school", verbose_name="Icon Material Symbol")

    # 2. Latar Belakang
    latar_belakang = models.TextField(help_text="Latar belakang pentingnya program ini", verbose_name="Latar Belakang")

    # 3. Permasalahan
    permasalahan = models.TextField(blank=True, help_text="Kendala / permasalahan riil yang dihadapi di lapangan", verbose_name="Permasalahan")

    # 4. Tujuan
    tujuan = models.TextField(help_text="Tujuan & target yang ingin dicapai", verbose_name="Tujuan Program")

    # 5. Sasaran
    sasaran = models.CharField(max_length=200, help_text="Contoh: 15 UMKM Unggulan / Warga Lansia Posyandu Dusun Kemiri", verbose_name="Sasaran Peserta / Warga")

    # 6. Pelaksanaan
    pelaksanaan = models.TextField(help_text="Tahapan & durasi pelaksanaan sesi pendampingan", verbose_name="Pelaksanaan Program")

    # 7. Hasil
    hasil = models.TextField(help_text="Hasil & dampak riil setelah pelaksanaan", verbose_name="Hasil Program")

    # 8. Luaran
    luaran = models.CharField(max_length=250, help_text="Contoh: 15 Logo Baru, Standee QRIS, Modul Flashcard, Biopori", verbose_name="Luaran / Output Program")

    # 9. Dokumentasi Foto
    dokumentasi_1 = models.ImageField(upload_to='pemberdayaan/', blank=True, null=True, verbose_name="Foto Dokumentasi 1")
    dokumentasi_2 = models.ImageField(upload_to='pemberdayaan/', blank=True, null=True, verbose_name="Foto Dokumentasi 2")
    dokumentasi_3 = models.ImageField(upload_to='pemberdayaan/', blank=True, null=True, verbose_name="Foto Dokumentasi 3")

    is_executed = models.BooleanField(default=True, help_text="Centang jika program telah benar-benar dilaksanakan", verbose_name="Telah Dilaksanakan")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Program Pemberdayaan"
        verbose_name_plural = "Daftar Program Pemberdayaan"
        ordering = ['id']

    def save(self, *args, **kwargs):
        if not self.slug:
            from django.utils.text import slugify
            self.slug = slugify(self.nama_program)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.nama_program} [{self.get_kategori_sektor_display()}]"


