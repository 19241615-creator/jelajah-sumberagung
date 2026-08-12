from django.contrib import admin
from .models import Galeri

@admin.register(Galeri)
class GaleriAdmin(admin.ModelAdmin):
    list_display = ('judul', 'kategori', 'tanggal_dokumentasi', 'is_featured', 'created_at')
    list_filter = ('kategori', 'is_featured', 'tanggal_dokumentasi')
    search_fields = ('judul', 'keterangan')

    fieldsets = (
        ('Upload Foto & Judul', {
            'fields': (
                'file_gambar', 
                'judul', 
                'kategori', 
                'tanggal_dokumentasi'
            )
        }),
        ('Deskripsi & Status', {
            'fields': (
                'keterangan', 
                'is_featured'
            )
        }),
    )



