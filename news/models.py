from django.db import models
from django.urls import reverse
from django.utils import timezone


class NewsCategory(models.Model):
    """新闻分类"""
    name = models.CharField('分类名称', max_length=50, unique=True)
    slug = models.SlugField('URL标识', max_length=50, unique=True)
    description = models.TextField('分类描述', blank=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)

    class Meta:
        verbose_name = '新闻分类'
        verbose_name_plural = '新闻分类'
        ordering = ['name']

    def __str__(self):
        return self.name


class News(models.Model):
    """新闻模型"""
    CATEGORY_CHOICES = [
        ('系部动态', '系部动态'),
        ('教学科研', '教学科研'),
        ('学生活动', '学生活动'),
        ('竞赛获奖', '竞赛获奖'),
        ('通知公告', '通知公告'),
    ]

    title = models.CharField('标题', max_length=200)
    slug = models.SlugField('URL标识', max_length=200, unique=True)
    content = models.TextField('内容')
    summary = models.TextField('摘要', max_length=500, blank=True)
    category = models.CharField('分类', max_length=20, choices=CATEGORY_CHOICES, default='系部动态')
    author = models.CharField('作者', max_length=50)
    publish_date = models.DateTimeField('发布时间', default=timezone.now)
    is_top = models.BooleanField('置顶', default=False)
    is_active = models.BooleanField('是否激活', default=True)
    view_count = models.IntegerField('浏览次数', default=0)
    image = models.ImageField('封面图片', upload_to='news/images/', blank=True, null=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '新闻'
        verbose_name_plural = '新闻'
        ordering = ['-is_top', '-publish_date']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('news:detail', kwargs={'pk': self.pk})

    def save(self, *args, **kwargs):
        if not self.summary and self.content:
            # 自动生成摘要（取内容前200字符）
            self.summary = self.content[:200] + '...' if len(self.content) > 200 else self.content
        super().save(*args, **kwargs)


class NewsImage(models.Model):
    """新闻图片"""
    news = models.ForeignKey(News, on_delete=models.CASCADE, related_name='images', verbose_name='新闻')
    image = models.ImageField('图片', upload_to='news/gallery/')
    caption = models.CharField('图片说明', max_length=200, blank=True)
    order = models.PositiveIntegerField('排序', default=0)

    class Meta:
        verbose_name = '新闻图片'
        verbose_name_plural = '新闻图片'
        ordering = ['order']

    def __str__(self):
        return f"{self.news.title} - 图片{self.order}"