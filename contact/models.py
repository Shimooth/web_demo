from django.db import models


class ContactInfo(models.Model):
    """联系我们模型"""
    name = models.CharField(max_length=200, verbose_name='名称')
    address = models.CharField(max_length=500, verbose_name='地址')
    phone = models.CharField(max_length=100, verbose_name='电话')
    fax = models.CharField(max_length=100, verbose_name='传真', blank=True)
    email = models.EmailField(verbose_name='邮箱', blank=True)
    website = models.URLField(verbose_name='网站', blank=True)
    map_latitude = models.FloatField(verbose_name='纬度', null=True, blank=True)
    map_longitude = models.FloatField(verbose_name='经度', null=True, blank=True)
    is_primary = models.BooleanField(default=False, verbose_name='是否主要联系方式')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    class Meta:
        verbose_name = '联系方式'
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.name


class Message(models.Model):
    """留言模型"""
    name = models.CharField(max_length=100, verbose_name='姓名')
    phone = models.CharField(max_length=50, verbose_name='电话')
    email = models.EmailField(verbose_name='邮箱', blank=True)
    subject = models.CharField(max_length=200, verbose_name='主题')
    content = models.TextField(verbose_name='内容')
    is_read = models.BooleanField(default=False, verbose_name='是否已读')
    reply = models.TextField(verbose_name='回复', blank=True)
    replied_at = models.DateTimeField(null=True, blank=True, verbose_name='回复时间')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')

    class Meta:
        verbose_name = '留言'
        verbose_name_plural = verbose_name
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.name} - {self.subject}'
