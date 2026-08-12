from django.shortcuts import render
from .models import InsightKesehatan

def insight_list(request):
    insights = InsightKesehatan.objects.all()
    return render(request, 'insight/index.html', {'insights': insights})

