from django.db import models
from django.utils.text import slugify

class UMKM(models.Model):
    KATEGORI_CHOICES = [
        ('kuliner', 'Kuliner & Makanan'),
        ('kriya', 'Kriya & Kerajinan'),
        ('minuman', 'Minuman & Kopi'),
        ('jasapertanian', 'Jasa & Pertanian'),
        ('lainnya', 'Lain-lain'),
    ]
    # 1. Nama Usaha
    nama_umkm = models.CharField(max_length=200, verbose_name="Nama Usaha")
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    
    # 2. Nama Pemilik
    pemilik = models.CharField(max_length=150, help_text="Nama pemilik UMKM", verbose_name="Nama Pemilik")
    
    # 3. Kategori
    kategori = models.CharField(max_length=50, choices=KATEGORI_CHOICES, default='kuliner', verbose_name="Kategori")
    
    # 4. Produk Unggulan
    produk_unggulan = models.CharField(max_length=200, blank=True, help_text="Contoh: Kripik Tempe Original / Lampu Hias Bambu", verbose_name="Produk Unggulan")
    
    # 5. Deskripsi Usaha & Produk
    deskripsi = models.TextField(help_text="Deskripsi lengkap produk & usaha", verbose_name="Deskripsi")
    
    # 6. Lokasi / Dusun
    lokasi_dusun = models.CharField(max_length=150, default="Dusun Bojong, Desa Sumberagung", help_text="Contoh: Dusun Kemiri / Dusun Bojong", verbose_name="Lokasi / Dusun")
    
    # 7. Nomor Kontak Terizin
    nomor_kontak_izin = models.CharField(max_length=50, blank=True, help_text="Nomor kontak publik yang telah mendapat izin publikasi", verbose_name="Nomor Kontak (Terizin)")
    
    # 8. WhatsApp
    whatsapp = models.CharField(max_length=30, blank=True, help_text="Format: 628123456789 (tanpa tanda +)", verbose_name="WhatsApp")
    
    # 9. Instagram
    instagram = models.CharField(max_length=100, blank=True, help_text="Username IG (tanpa @)", verbose_name="Instagram")
    
    # 10. Marketplace
    marketplace = models.CharField(max_length=200, blank=True, help_text="Contoh: Shopee, Tokopedia, WhatsApp Business", verbose_name="Marketplace")
    
    # 11. Google Maps Link
    google_maps_link = models.URLField(blank=True, help_text="Link lokasi Google Maps usaha", verbose_name="Google Maps Link")
    
    # 12. QRIS Pembayaran
    qris_tersedia = models.BooleanField(default=True, help_text="Centang jika menerima pembayaran QRIS", verbose_name="Pembayaran QRIS Available")
    
    # 13. Foto Produk / Gambar Utama
    gambar_utama = models.ImageField(upload_to='umkm/', blank=True, null=True, verbose_name="Foto Produk Utama")
    
    # 14. Logo UMKM
    logo_umkm = models.ImageField(upload_to='umkm/logo/', blank=True, null=True, verbose_name="Logo UMKM")
    
    # 15. Hasil Pendampingan KKN
    hasil_pendampingan = models.TextField(blank=True, default="Rebranding, Desain Kemasan Modern, & Pemasaran Digital", help_text="Catatan hasil pendampingan KKN Undip", verbose_name="Hasil Pendampingan KKN")

    # 16. Foto Sebelum & Sesudah Pendampingan
    foto_sebelum = models.ImageField(upload_to='umkm/sebelum/', blank=True, null=True, verbose_name="Foto Sebelum Pendampingan (Kemasan/Produk Lama)")
    foto_sesudah = models.ImageField(upload_to='umkm/sesudah/', blank=True, null=True, verbose_name="Foto Sesudah Pendampingan (Rebranding Modern)")
    teks_sebelum = models.CharField(max_length=200, blank=True, default="Kemasan & Pemasaran Konvensional", verbose_name="Keterangan Sebelum Pendampingan")
    teks_sesudah = models.CharField(max_length=200, blank=True, default="Kemasan Modern, QRIS, & Pemasaran Digital", verbose_name="Keterangan Sesudah Rebranding")



    is_mitra_kkn = models.BooleanField(default=True, help_text="Partisipan program pendampingan KKN Undip")
    is_featured = models.BooleanField(default=False, help_text="Tampilkan di beranda")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "UMKM Mitra"
        verbose_name_plural = "Daftar UMKM Mitra"
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.nama_umkm)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.nama_umkm

    def get_absolute_url(self):
        from django.urls import reverse
        return reverse('umkm_detail', kwargs={'slug': self.slug})



