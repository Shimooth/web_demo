from django.db import models
from django.urls import reverse
from django.utils import timezone


class Notice(models.Model):
    """通知公告模型"""
    NOTICE_TYPES = [
        ('通知', '通知'),
        ('公告', '公告'),
        ('规定', '规定'),
        ('活动', '活动'),
        ('其他', '其他'),
    ]

    title = models.CharField('标题', max_length=200)
    slug = models.SlugField('URL标识', max_length=200, unique=True)
    content = models.TextField('内容')
    notice_type = models.CharField('类型', max_length=10, choices=NOTICE_TYPES, default='通知')
    publisher = models.CharField('发布人', max_length=50)
    publish_date = models.DateTimeField('发布时间', default=timezone.now)
    expiry_date = models.DateTimeField('过期时间', blank=True, null=True)
    is_active = models.BooleanField('是否激活', default=True)
    is_important = models.BooleanField('重要通知', default=False)
    view_count = models.IntegerField('浏览次数', default=0)
    attachment = models.FileField('附件', upload_to='notices/attachments/', blank=True, null=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '通知公告'
        verbose_name_plural = '通知公告'
        ordering = ['-is_important', '-publish_date']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('notices:detail', kwargs={'pk': self.pk})

    def is_expired(self):
        """检查通知是否已过期"""
        if self.expiry_date:
            return timezone.now() > self.expiry_date
        return False

    def save(self, *args, **kwargs):
        # 如果没有设置过期时间且类型是活动，自动设置30天后过期
        if not self.expiry_date and self.notice_type == '活动':
            from datetime import timedelta
            self.expiry_date = timezone.now() + timedelta(days=30)
        super().save(*args, **kwargs)