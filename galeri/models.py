from django.db import models
from io import BytesIO
from django.core.files.base import ContentFile
import os

class Galeri(models.Model):
    KATEGORI_CHOICES = [
        ('potensi', 'Potensi Desa'),
        ('pertanian', 'Pertanian'),
        ('umkm', 'UMKM'),
        ('budaya', 'Budaya'),
        ('masyarakat', 'Masyarakat'),
        ('kegiatan', 'Kegiatan'),
        ('pemberdayaan', 'Program Pemberdayaan'),
        ('kkn', 'KKN'),
    ]
    
    # 1. Foto
    file_gambar = models.ImageField(upload_to='galeri/', verbose_name="File Foto")
    
    # 2. Judul
    judul = models.CharField(max_length=200, verbose_name="Judul Foto / Kegiatan")
    
    # 3. Deskripsi Singkat
    keterangan = models.TextField(blank=True, help_text="Deskripsi singkat atau caption foto", verbose_name="Deskripsi Singkat")
    
    # 4. Kategori (8 Kategori Resmi)
    kategori = models.CharField(max_length=50, choices=KATEGORI_CHOICES, default='potensi', verbose_name="Kategori")
    
    # 5. Tanggal (Jika tersedia)
    tanggal_dokumentasi = models.DateField(blank=True, null=True, help_text="Tanggal foto diambil / kegiatan (opsional)", verbose_name="Tanggal (Jika Tersedia)")
    
    is_featured = models.BooleanField(default=False, help_text="Tampilkan di galeri beranda", verbose_name="Foto Unggulan")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Galeri Foto"
        verbose_name_plural = "Daftar Galeri Foto"
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        # Auto-optimize / Compress uploaded image before saving
        if self.file_gambar and hasattr(self.file_gambar, 'file'):
            try:
                from PIL import Image
                img = Image.open(self.file_gambar)
                if img.mode in ('RGBA', 'P'):
                    img = img.convert('RGB')
                
                # Resize if dimensions exceed 1200px max width/height
                max_size = (1200, 1200)
                img.thumbnail(max_size, Image.Resampling.LANCZOS)
                
                output = BytesIO()
                img.save(output, format='JPEG', quality=82, optimize=True)
                output.seek(0)
                
                filename = os.path.splitext(self.file_gambar.name)[0] + '.jpg'
                self.file_gambar = ContentFile(output.read(), name=filename)
            except Exception as e:
                pass

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.judul} [{self.get_kategori_display()}]"



