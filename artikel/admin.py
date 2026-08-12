from django.contrib import admin
from .models import Artikel

@admin.register(Artikel)
class ArtikelAdmin(admin.ModelAdmin):
    list_display = ('judul', 'kategori', 'penulis', 'is_published', 'is_featured', 'created_at')
    list_filter = ('kategori', 'is_published', 'is_featured', 'created_at')
    search_fields = ('judul', 'ringkasan', 'konten', 'penulis')
    prepopulated_fields = {'slug': ('judul',)}

    fieldsets = (
        ('Informasi Utama Artikel', {
            'fields': (
                'judul', 
                'slug', 
                'kategori', 
                'penulis'
            )
        }),
        ('Thumbnail & Galeri Foto', {
            'fields': (
                'gambar_header', 
                'foto_galeri_1', 
                'foto_galeri_2'
            )
        }),
        ('Isi & Ringkasan Artikel', {
            'fields': (
                'ringkasan', 
                'konten'
            )
        }),
        ('Status Publikasi', {
            'fields': (
                'is_published', 
                'is_featured'
            )
        }),
    )


