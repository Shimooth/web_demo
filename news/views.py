from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView
from django.db.models import Q
from django.utils import timezone
from .models import News, NewsCategory


class NewsListView(ListView):
    """新闻列表视图"""
    model = News
    template_name = 'news/news_list.html'
    context_object_name = 'news_list'
    paginate_by = 10

    def get_queryset(self):
        queryset = News.objects.filter(is_active=True)

        # 按分类筛选
        category = self.request.GET.get('category')
        if category:
            queryset = queryset.filter(category=category)

        # 搜索功能
        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(
                Q(title__icontains=search) |
                Q(content__icontains=search) |
                Q(summary__icontains=search)
            )

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = News.CATEGORY_CHOICES
        context['current_category'] = self.request.GET.get('category', '')
        context['search_query'] = self.request.GET.get('search', '')

        # 获取置顶新闻
        context['top_news'] = News.objects.filter(is_active=True, is_top=True)[:3]

        # 获取最新新闻
        context['latest_news'] = News.objects.filter(is_active=True).order_by('-created_at')[:5]

        return context


class NewsDetailView(DetailView):
    """新闻详情视图"""
    model = News
    template_name = 'news/news_detail.html'
    context_object_name = 'news'
    slug_url_kwarg = 'slug'

    def get_object(self):
        slug = self.kwargs.get('slug')
        news = get_object_or_404(News, slug=slug, is_active=True)

        # 增加浏览次数
        news.view_count += 1
        news.save(update_fields=['view_count'])

        return news

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        # 获取相关新闻（同分类的其他新闻）
        current_news = context['news']
        context['related_news'] = News.objects.filter(
            category=current_news.category,
            is_active=True
        ).exclude(id=current_news.id)[:5]

        # 上一篇和下一篇新闻
        context['prev_news'] = News.objects.filter(
            is_active=True,
            publish_date__lt=current_news.publish_date
        ).order_by('-publish_date').first()

        context['next_news'] = News.objects.filter(
            is_active=True,
            publish_date__gt=current_news.publish_date
        ).order_by('publish_date').first()

        return context


def home_view(request):
    """首页视图"""
    # 获取置顶新闻
    top_news = News.objects.filter(is_active=True, is_top=True)[:5]

    # 按分类获取最新新闻
    department_news = News.objects.filter(
        is_active=True,
        category='系部动态'
    )[:6]

    teaching_news = News.objects.filter(
        is_active=True,
        category='教学科研'
    )[:6]

    student_news = News.objects.filter(
        is_active=True,
        category='学生活动'
    )[:6]

    competition_news = News.objects.filter(
        is_active=True,
        category='竞赛获奖'
    )[:6]

    context = {
        'top_news': top_news,
        'department_news': department_news,
        'teaching_news': teaching_news,
        'student_news': student_news,
        'competition_news': competition_news,
    }

    return render(request, 'news/home.html', context)