from django.contrib import admin
from .models import Notice


@admin.register(Notice)
class NoticeAdmin(admin.ModelAdmin):
    """通知公告管理"""
    list_display = ('title', 'notice_type', 'publisher', 'is_important', 'is_active', 'view_count', 'publish_date', 'expiry_date')
    list_filter = ('notice_type', 'is_important', 'is_active', 'publish_date', 'expiry_date')
    search_fields = ('title', 'content', 'publisher')
    list_editable = ('is_important', 'is_active')
    readonly_fields = ('view_count', 'created_at', 'updated_at')
    date_hierarchy = 'publish_date'
    ordering = ('-is_important', '-publish_date')

    fieldsets = (
        ('基本信息', {
            'fields': ('title', 'slug', 'notice_type', 'publisher')
        }),
        ('内容', {
            'fields': ('content', 'attachment')
        }),
        ('发布设置', {
            'fields': ('is_important', 'is_active', 'publish_date', 'expiry_date')
        }),
        ('统计信息', {
            'fields': ('view_count', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    prepopulated_fields = {'slug': ('title',)}

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        # 添加过期状态标识
        for notice in qs:
            notice.is_expired_check = notice.is_expired()
        return qs

    def get_list_display(self, request):
        list_display = list(super().get_list_display(request))
        # 添加过期状态列
        if 'expiry_date' in list_display:
            expiry_index = list_display.index('expiry_date')
            list_display.insert(expiry_index + 1, 'is_expired_status')
        return list_display

    def is_expired_status(self, obj):
        """显示过期状态"""
        if obj.expiry_date and obj.is_expired():
            return '已过期'
        elif obj.expiry_date:
            return '有效'
        return '永不过期'
    is_expired_status.short_description = '状态'
    is_expired_status.admin_order_field = 'expiry_date'

    def is_expired_status(self, obj):
        if obj.expiry_date and obj.is_expired():
            from django.utils.html import format_html
            return format_html('<span style="color: #dc3545;">已过期</span>')
        elif obj.expiry_date:
            from django.utils.html import format_html
            return format_html('<span style="color: #28a745;">有效</span>')
        return '永不过期'
    is_expired_status.short_description = '状态'

    class Media:
        css = {
            'all': ('admin/css/notices_admin.css',)
        }