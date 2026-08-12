from django.db import models
from django.utils.text import slugify

class Kegiatan(models.Model):
    judul = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    deskripsi = models.TextField()
    tanggal = models.DateField(help_text="Tanggal pelaksanaan kegiatan")
    lokasi = models.CharField(max_length=150, default="Desa Sumberagung, Weleri")
    gambar = models.ImageField(upload_to='kegiatan/', blank=True, null=True)
    is_agenda = models.BooleanField(default=False, help_text="Centang jika merupakan agenda mendatang, uncentang jika arsip kegiatan")
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Kegiatan & Agenda"
        verbose_name_plural = "Daftar Kegiatan & Agenda"
        ordering = ['-tanggal']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.judul)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.judul} ({self.tanggal})"

