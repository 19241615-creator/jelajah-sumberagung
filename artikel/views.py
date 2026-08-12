from django.shortcuts import render, get_object_or_404
from .models import Artikel

def artikel_list(request):
    kategori = request.GET.get('kategori')
    artikels = Artikel.objects.filter(is_published=True)
    if kategori:
        artikels = artikels.filter(kategori=kategori)

    context = {
        'artikels': artikels,
        'selected_kategori': kategori,
    }
    return render(request, 'artikel/index.html', context)

def artikel_detail(request, slug):
    artikel = get_object_or_404(Artikel, slug=slug, is_published=True)
    related_artikels = Artikel.objects.filter(is_published=True).exclude(id=artikel.id)[:3]
    return render(request, 'artikel/detail.html', {'artikel': artikel, 'related_artikels': related_artikels})

