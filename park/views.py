from django.shortcuts import render
from .models import ParkOverview


def overview(request):
    """园区概况视图"""
    overviews = ParkOverview.objects.filter(is_published=True)
    context = {'overviews': overviews}
    return render(request, 'park/overview.html', context)
