from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """扩展用户模型"""
    USER_TYPES = [
        ('admin', '管理员'),
        ('editor', '编辑员'),
        ('viewer', '查看者'),
    ]

    user_type = models.CharField('用户类型', max_length=10, choices=USER_TYPES, default='viewer')
    phone = models.CharField('电话', max_length=20, blank=True)
    avatar = models.ImageField('头像', upload_to='avatars/', blank=True, null=True)
    bio = models.TextField('个人简介', max_length=500, blank=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '用户'
        verbose_name_plural = '用户'
        ordering = ['-date_joined']

    def __str__(self):
        return self.username

    def is_admin_user(self):
        """检查是否为管理员"""
        return self.user_type == 'admin' or self.is_superuser

    def can_edit_news(self):
        """检查是否可以编辑新闻"""
        return self.user_type in ['admin', 'editor']

    def can_edit_notices(self):
        """检查是否可以编辑通知"""
        return self.user_type == 'admin'


class UserProfile(models.Model):
    """用户配置"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile', verbose_name='用户')
    theme = models.CharField('主题', max_length=20, choices=[
        ('light', '浅色'),
        ('dark', '深色'),
    ], default='light')
    language = models.CharField('语言', max_length=10, choices=[
        ('zh-hans', '简体中文'),
        ('en', 'English'),
    ], default='zh-hans')
    email_notifications = models.BooleanField('邮件通知', default=True)
    auto_save_draft = models.BooleanField('自动保存草稿', default=True)

    class Meta:
        verbose_name = '用户配置'
        verbose_name_plural = '用户配置'

    def __str__(self):
        return f"{self.user.username}的配置"