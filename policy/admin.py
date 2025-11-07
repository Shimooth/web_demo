from django.contrib import admin
from .models import Policy


@admin.register(Policy)
class PolicyAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'policy_number', 'department', 'publish_date', 'is_published', 'view_count')
    list_filter = ('category', 'is_published', 'publish_date')
    search_fields = ('title', 'content', 'policy_number', 'department')
    list_editable = ('is_published',)
    date_hierarchy = 'publish_date'
    ordering = ('-publish_date',)
    readonly_fields = ('view_count', 'created_at', 'updated_at')
    fieldsets = (
        ('基本信息', {
            'fields': ('title', 'category', 'policy_number', 'department')
        }),
        ('内容', {
            'fields': ('content', 'attachment')
        }),
        ('发布设置', {
            'fields': ('publish_date', 'effective_date', 'is_published')
        }),
        ('统计信息', {
            'fields': ('view_count', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
