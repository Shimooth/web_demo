from django.db import models
from django.utils import timezone


class Banner(models.Model):
    """轮播图模型"""
    title = models.CharField(max_length=200, verbose_name='标题', blank=True)
    image = models.ImageField(upload_to='banners/', verbose_name='图片')
    link = models.URLField(verbose_name='链接', blank=True)
    order = models.IntegerField(default=0, verbose_name='排序')
    is_active = models.BooleanField(default=True, verbose_name='是否启用')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')

    class Meta:
        verbose_name = '轮播图'
        verbose_name_plural = verbose_name
        ordering = ['order', '-created_at']

    def __str__(self):
        return self.title or f'轮播图 {self.id}'


class ParkNews(models.Model):
    """园区新闻模型"""
    CATEGORY_CHOICES = [
        ('park', '园区新闻'),
        ('notice', '通知公告'),
        ('innovation', '创新创业'),
        ('party', '园区党建'),
    ]

    title = models.CharField(max_length=300, verbose_name='标题')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='park', verbose_name='分类')
    content = models.TextField(verbose_name='内容')
    summary = models.TextField(max_length=500, verbose_name='摘要', blank=True)
    author = models.CharField(max_length=100, verbose_name='作者', blank=True)
    source = models.CharField(max_length=200, verbose_name='来源', blank=True)
    cover_image = models.ImageField(upload_to='news/', verbose_name='封面图', blank=True)
    is_top = models.BooleanField(default=False, verbose_name='是否置顶')
    is_published = models.BooleanField(default=True, verbose_name='是否发布')
    view_count = models.IntegerField(default=0, verbose_name='浏览次数')
    publish_date = models.DateTimeField(default=timezone.now, verbose_name='发布时间')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    class Meta:
        verbose_name = '园区新闻'
        verbose_name_plural = verbose_name
        ordering = ['-is_top', '-publish_date']

    def __str__(self):
        return self.title


class ServicePlatform(models.Model):
    """服务平台模型"""
    name = models.CharField(max_length=200, verbose_name='平台名称')
    description = models.TextField(verbose_name='平台描述')
    icon = models.ImageField(upload_to='platforms/', verbose_name='图标', blank=True)
    link = models.URLField(verbose_name='链接', blank=True)
    order = models.IntegerField(default=0, verbose_name='排序')
    is_active = models.BooleanField(default=True, verbose_name='是否启用')

    class Meta:
        verbose_name = '服务平台'
        verbose_name_plural = verbose_name
        ordering = ['order']

    def __str__(self):
        return self.name
