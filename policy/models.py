from django.db import models
from django.utils import timezone


class Policy(models.Model):
    """政策法规模型"""
    CATEGORY_CHOICES = [
        ('national', '国家政策'),
        ('provincial', '省级政策'),
        ('city', '市级政策'),
        ('park', '园区政策'),
    ]

    title = models.CharField(max_length=300, verbose_name='标题')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='park', verbose_name='分类')
    content = models.TextField(verbose_name='内容')
    policy_number = models.CharField(max_length=100, verbose_name='文件编号', blank=True)
    department = models.CharField(max_length=200, verbose_name='发文部门', blank=True)
    attachment = models.FileField(upload_to='policies/', verbose_name='附件', blank=True)
    publish_date = models.DateField(default=timezone.now, verbose_name='发布日期')
    effective_date = models.DateField(null=True, blank=True, verbose_name='生效日期')
    is_published = models.BooleanField(default=True, verbose_name='是否发布')
    view_count = models.IntegerField(default=0, verbose_name='浏览次数')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    class Meta:
        verbose_name = '政策法规'
        verbose_name_plural = verbose_name
        ordering = ['-publish_date']

    def __str__(self):
        return self.title
