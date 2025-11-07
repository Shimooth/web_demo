from django.contrib import admin
from .models import ParkOverview


@admin.register(ParkOverview)
class ParkOverviewAdmin(admin.ModelAdmin):
    list_display = ('title', 'order', 'is_published', 'created_at')
    list_filter = ('is_published', 'created_at')
    search_fields = ('title', 'content')
    list_editable = ('order', 'is_published')
    ordering = ('order',)
