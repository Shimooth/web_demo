from django.contrib import admin
from .models import ContactInfo, Message


@admin.register(ContactInfo)
class ContactInfoAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'email', 'address', 'is_primary')
    list_filter = ('is_primary',)
    search_fields = ('name', 'address', 'phone', 'email')
    list_editable = ('is_primary',)


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'subject', 'is_read', 'created_at')
    list_filter = ('is_read', 'created_at')
    search_fields = ('name', 'phone', 'email', 'subject', 'content')
    list_editable = ('is_read',)
    ordering = ('-created_at',)
    readonly_fields = ('created_at',)
    fieldsets = (
        ('留言信息', {
            'fields': ('name', 'phone', 'email', 'subject', 'content', 'created_at')
        }),
        ('回复', {
            'fields': ('is_read', 'reply', 'replied_at')
        }),
    )
