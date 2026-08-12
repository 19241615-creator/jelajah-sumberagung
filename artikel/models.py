from django.db import models
from django.utils.text import slugify

class Artikel(models.Model):
    KATEGORI_CHOICES = [
        ('desa', 'Desa'),
        ('umkm', 'UMKM'),
        ('kesehatan', 'Kesehatan'),
        ('lingkungan', 'Lingkungan'),
        ('pertanian', 'Pertanian'),
        ('edukasi', 'Edukasi'),
        ('pemberdayaan', 'Pemberdayaan'),
        ('kegiatan', 'Kegiatan'),
    ]

    # 1. Judul
    judul = models.CharField(max_length=250, verbose_name="Judul Artikel")
    slug = models.SlugField(max_length=260, unique=True, blank=True)

    # 2. Thumbnail / Foto Utama Header
    gambar_header = models.ImageField(upload_to='artikel/', blank=True, null=True, verbose_name="Thumbnail / Foto Utama")

    # 3. Kategori (8 Kategori Resmi)
    kategori = models.CharField(max_length=50, choices=KATEGORI_CHOICES, default='desa', verbose_name="Kategori")

    # 4. Tanggal & 5. Penulis / Sumber
    penulis = models.CharField(max_length=150, default="Tim KKN Undip Sumberagung", help_text="Nama Penulis atau Sumber Berita/Artikel", verbose_name="Penulis / Sumber")
    
    # 6. Isi Artikel Lengkap
    ringkasan = models.TextField(help_text="Ringkasan singkat untuk tampilan kartu (1-2 kalimat)", verbose_name="Ringkasan")
    konten = models.TextField(help_text="Isi lengkap artikel (mendukung teks panjang)", verbose_name="Isi Artikel")

    # 7. Foto Tambahan / Galeri Foto Opsional
    foto_galeri_1 = models.ImageField(upload_to='artikel/galeri/', blank=True, null=True, verbose_name="Foto Galeri 1 (Opsional)")
    foto_galeri_2 = models.ImageField(upload_to='artikel/galeri/', blank=True, null=True, verbose_name="Foto Galeri 2 (Opsional)")

    is_published = models.BooleanField(default=True, verbose_name="Dipublikasikan")
    is_featured = models.BooleanField(default=False, help_text="Tampilkan sebagai artikel utama di beranda", verbose_name="Artikel Unggulan")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Tanggal Dibuat")
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Artikel & Edukasi"
        verbose_name_plural = "Daftar Artikel & Edukasi"
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.judul)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.judul

    def get_absolute_url(self):
        from django.urls import reverse
        return reverse('artikel_detail', kwargs={'slug': self.slug})



