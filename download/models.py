from django.db import models


class DownloadResource(models.Model):
    """资料下载模型"""
    CATEGORY_CHOICES = [
        ('form', '表格下载'),
        ('document', '文档资料'),
        ('guide', '办事指南'),
        ('other', '其他资料'),
    ]

    title = models.CharField(max_length=300, verbose_name='标题')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='document', verbose_name='分类')
    description = models.TextField(verbose_name='描述', blank=True)
    file = models.FileField(upload_to='downloads/', verbose_name='文件')
    file_size = models.CharField(max_length=50, verbose_name='文件大小', blank=True)
    file_type = models.CharField(max_length=50, verbose_name='文件类型', blank=True)
    download_count = models.IntegerField(default=0, verbose_name='下载次数')
    is_published = models.BooleanField(default=True, verbose_name='是否发布')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    class Meta:
        verbose_name = '资料下载'
        verbose_name_plural = verbose_name
        ordering = ['-created_at']

    def __str__(self):
        return self.title
