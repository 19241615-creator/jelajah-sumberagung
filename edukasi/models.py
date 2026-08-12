from django.db import models
from django.core.exceptions import ValidationError
import os

def validate_file_extension(value):
    ext = os.path.splitext(value.name)[1].lower()
    valid_extensions = ['.pdf', '.png', '.jpg', '.jpeg', '.doc', '.docx', '.xls', '.xlsx', '.zip']
    if ext not in valid_extensions:
        raise ValidationError(f'Tipe file {ext} tidak diizinkan. Tipe diizinkan: {", ".join(valid_extensions)}')

def validate_file_size(value):
    max_size = 10 * 1024 * 1024  # 10 MB
    if value.size > max_size:
        raise ValidationError('Ukuran file tidak boleh melebihi 10 MB.')

class MateriEdukasi(models.Model):
    JENIS_FILE_CHOICES = [
        ('modul', 'Modul'),
        ('panduan', 'Panduan'),
        ('poster', 'Poster'),
        ('leaflet', 'Leaflet'),
        ('booklet', 'Booklet'),
        ('flashcard', 'Flashcard'),
        ('playbook', 'Playbook'),
        ('pdf', 'Dokumen PDF / Lainnya'),
    ]
    judul = models.CharField(max_length=200, verbose_name="Judul Materi")
    jenis_file = models.CharField(max_length=50, choices=JENIS_FILE_CHOICES, default='modul', verbose_name="Jenis Materi")
    file_download = models.FileField(upload_to='edukasi/', validators=[validate_file_extension, validate_file_size], verbose_name="File Download")

    ukuran_file = models.CharField(max_length=50, blank=True, help_text="Contoh: PDF • 2.4 MB / JPG • 12 MB", verbose_name="Ukuran / Format File")
    deskripsi = models.TextField(blank=True, help_text="Deskripsi singkat materi edukasi", verbose_name="Deskripsi Singkat")
    penulis_sumber = models.CharField(max_length=150, default="Tim KKN Undip Sumberagung", help_text="Contoh: Tim KKN Saintek • Mei 2024", verbose_name="Penulis / Sumber & Tanggal")
    icon_type = models.CharField(max_length=50, default='picture_as_pdf', help_text="Material Symbol icon (picture_as_pdf, image, description, folder_zip, dll)", verbose_name="Icon Material Symbol")
    is_featured = models.BooleanField(default=False, help_text="Tampilkan di beranda", verbose_name="Materi Unggulan")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Materi Edukasi"
        verbose_name_plural = "Daftar Materi Edukasi"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.judul} ({self.get_jenis_file_display()})"


