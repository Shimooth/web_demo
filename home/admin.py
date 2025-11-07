from django.contrib import admin
from .models import Banner, ParkNews, ServicePlatform


@admin.register(Banner)
class BannerAdmin(admin.ModelAdmin):
    list_display = ('title', 'order', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('title',)
    list_editable = ('order', 'is_active')
    ordering = ('order', '-created_at')


@admin.register(ParkNews)
class ParkNewsAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'is_top', 'is_published', 'publish_date', 'view_count')
    list_filter = ('category', 'is_top', 'is_published', 'publish_date')
    search_fields = ('title', 'content', 'summary')
    list_editable = ('is_top', 'is_published')
    date_hierarchy = 'publish_date'
    ordering = ('-is_top', '-publish_date')
    readonly_fields = ('view_count', 'created_at', 'updated_at')
    fieldsets = (
        ('基本信息', {
            'fields': ('title', 'category', 'author', 'source')
        }),
        ('内容', {
            'fields': ('summary', 'content', 'cover_image')
        }),
        ('发布设置', {
            'fields': ('is_top', 'is_published', 'publish_date')
        }),
        ('统计信息', {
            'fields': ('view_count', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(ServicePlatform)
class ServicePlatformAdmin(admin.ModelAdmin):
    list_display = ('name', 'order', 'is_active', 'link')
    list_filter = ('is_active',)
    search_fields = ('name', 'description')
    list_editable = ('order', 'is_active')
    ordering = ('order',)
