from django.shortcuts import render
from .models import Kegiatan

def kegiatan_list(request):
    agenda_list = Kegiatan.objects.filter(is_agenda=True)
    arsip_list = Kegiatan.objects.filter(is_agenda=False)
    context = {
        'agenda_list': agenda_list,
        'arsip_list': arsip_list,
    }
    return render(request, 'kegiatan/index.html', context)

