from django.shortcuts import render, get_object_or_404
from django.db.models import F
from .models import Banner, ParkNews, ServicePlatform


def index(request):
    """首页视图"""
    # 获取激活的轮播图
    banners = Banner.objects.filter(is_active=True)[:5]

    # 获取各分类新闻
    park_news = ParkNews.objects.filter(category='park', is_published=True)[:8]
    notices = ParkNews.objects.filter(category='notice', is_published=True)[:8]
    innovation = ParkNews.objects.filter(category='innovation', is_published=True)[:6]
    party_news = ParkNews.objects.filter(category='party', is_published=True)[:6]

    # 获取服务平台
    platforms = ServicePlatform.objects.filter(is_active=True)[:6]

    context = {
        'banners': banners,
        'park_news': park_news,
        'notices': notices,
        'innovation': innovation,
        'party_news': party_news,
        'platforms': platforms,
    }
    return render(request, 'home/index.html', context)


def news_list(request, category=None):
    """新闻列表视图"""
    if category:
        news = ParkNews.objects.filter(category=category, is_published=True)
    else:
        news = ParkNews.objects.filter(is_published=True)

    context = {
        'news_list': news,
        'category': category,
    }
    return render(request, 'home/news_list.html', context)


def news_detail(request, pk):
    """新闻详情视图"""
    news = get_object_or_404(ParkNews, pk=pk, is_published=True)

    # 增加浏览次数
    ParkNews.objects.filter(pk=pk).update(view_count=F('view_count') + 1)
    news.refresh_from_db()

    # 获取相关新闻
    related_news = ParkNews.objects.filter(
        category=news.category,
        is_published=True
    ).exclude(pk=pk)[:5]

    context = {
        'news': news,
        'related_news': related_news,
    }
    return render(request, 'home/news_detail.html', context)
