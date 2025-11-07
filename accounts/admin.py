from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.translation import gettext_lazy as _
from .models import User, UserProfile


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """用户管理"""
    list_display = ('username', 'email', 'first_name', 'user_type', 'is_staff', 'date_joined')
    list_filter = ('user_type', 'is_staff', 'is_superuser', 'is_active', 'date_joined')
    search_fields = ('username', 'first_name', 'last_name', 'email')
    ordering = ('-date_joined',)

    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        (_('个人信息'), {'fields': ('first_name', 'last_name', 'email', 'phone')}),
        (_('用户设置'), {'fields': ('user_type', 'avatar', 'bio')}),
        (_('权限'), {
            'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions'),
        }),
        (_('重要日期'), {'fields': ('last_login', 'date_joined')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'user_type', 'password1', 'password2'),
        }),
    )


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    """用户配置管理"""
    list_display = ('user', 'theme', 'language', 'email_notifications', 'auto_save_draft')
    list_filter = ('theme', 'language', 'email_notifications', 'auto_save_draft')
    search_fields = ('user__username', 'user__email')

    fieldsets = (
        ('用户信息', {
            'fields': ('user',)
        }),
        ('界面设置', {
            'fields': ('theme', 'language')
        }),
        ('功能设置', {
            'fields': ('email_notifications', 'auto_save_draft')
        }),
    )