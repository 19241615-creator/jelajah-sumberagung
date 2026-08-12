from django.contrib import admin
from .models import MateriEdukasi

@admin.register(MateriEdukasi)
class MateriEdukasiAdmin(admin.ModelAdmin):
    list_display = ('judul', 'jenis_file', 'ukuran_file', 'penulis_sumber', 'is_featured', 'created_at')
    list_filter = ('jenis_file', 'is_featured')
    search_fields = ('judul', 'deskripsi', 'penulis_sumber')

    fieldsets = (
        ('Informasi Utama Materi', {
            'fields': (
                'judul', 
                'jenis_file', 
                'penulis_sumber'
            )
        }),
        ('Upload File & Format', {
            'fields': (
                'file_download', 
                'ukuran_file', 
                'icon_type'
            )
        }),
        ('Deskripsi & Status Beranda', {
            'fields': (
                'deskripsi', 
                'is_featured'
            )
        }),
    )



