from django.shortcuts import render
from .models import Galeri

def galeri_list(request):
    kategori = request.GET.get('kategori')
    galeri_items = Galeri.objects.all()
    if kategori:
        galeri_items = galeri_items.filter(kategori=kategori)

    context = {
        'galeri_items': galeri_items,
        'selected_kategori': kategori,
    }
    return render(request, 'galeri/index.html', context)

