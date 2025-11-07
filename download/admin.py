from django.contrib import admin
from .models import DownloadResource


@admin.register(DownloadResource)
class DownloadResourceAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'file_type', 'file_size', 'download_count', 'is_published', 'created_at')
    list_filter = ('category', 'is_published', 'file_type', 'created_at')
    search_fields = ('title', 'description')
    list_editable = ('is_published',)
    ordering = ('-created_at',)
    readonly_fields = ('download_count', 'created_at', 'updated_at')
    fieldsets = (
        ('基本信息', {
            'fields': ('title', 'category', 'description')
        }),
        ('文件信息', {
            'fields': ('file', 'file_type', 'file_size')
        }),
        ('发布设置', {
            'fields': ('is_published',)
        }),
        ('统计信息', {
            'fields': ('download_count', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
