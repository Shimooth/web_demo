from django.db import models


class ParkOverview(models.Model):
    """园区概况模型"""
    title = models.CharField(max_length=200, verbose_name='标题')
    content = models.TextField(verbose_name='内容')
    image = models.ImageField(upload_to='park/', verbose_name='图片', blank=True)
    order = models.IntegerField(default=0, verbose_name='排序')
    is_published = models.BooleanField(default=True, verbose_name='是否发布')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    class Meta:
        verbose_name = '园区概况'
        verbose_name_plural = verbose_name
        ordering = ['order']

    def __str__(self):
        return self.title
