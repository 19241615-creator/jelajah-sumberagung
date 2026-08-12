from django.contrib import admin
from .models import Kegiatan

@admin.register(Kegiatan)
class KegiatanAdmin(admin.ModelAdmin):
    list_display = ('judul', 'tanggal', 'lokasi', 'is_agenda', 'is_featured', 'created_at')
    list_filter = ('is_agenda', 'is_featured', 'tanggal')
    search_fields = ('judul', 'deskripsi', 'lokasi')
    prepopulated_fields = {'slug': ('judul',)}

