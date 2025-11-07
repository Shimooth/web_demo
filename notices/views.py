from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView
from django.db.models import Q
from django.utils import timezone
from .models import Notice


class NoticeListView(ListView):
    """通知列表视图"""
    model = Notice
    template_name = 'notices/notice_list.html'
    context_object_name = 'notice_list'
    paginate_by = 15

    def get_queryset(self):
        queryset = Notice.objects.filter(is_active=True)

        # 过滤已过期的通知
        queryset = [notice for notice in queryset if not notice.is_expired()]

        # 按类型筛选
        notice_type = self.request.GET.get('type')
        if notice_type:
            queryset = Notice.objects.filter(is_active=True, notice_type=notice_type)

        # 搜索功能
        search = self.request.GET.get('search')
        if search:
            queryset = Notice.objects.filter(
                Q(title__icontains=search) |
                Q(content__icontains=search),
                is_active=True
            )
            # 再次过滤已过期的通知
            queryset = [notice for notice in queryset if not notice.is_expired()]

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['notice_types'] = Notice.NOTICE_TYPES
        context['current_type'] = self.request.GET.get('type', '')
        context['search_query'] = self.request.GET.get('search', '')

        # 获取重要通知
        context['important_notices'] = Notice.objects.filter(
            is_active=True,
            is_important=True
        ).order_by('-publish_date')[:5]

        return context


class NoticeDetailView(DetailView):
    """通知详情视图"""
    model = Notice
    template_name = 'notices/notice_detail.html'
    context_object_name = 'notice'
    slug_url_kwarg = 'slug'

    def get_object(self):
        slug = self.kwargs.get('slug')
        notice = get_object_or_404(Notice, slug=slug, is_active=True)

        # 检查是否已过期
        if notice.is_expired():
            from django.http import Http404
            raise Http404("该通知已过期")

        # 增加浏览次数
        notice.view_count += 1
        notice.save(update_fields=['view_count'])

        return notice

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        # 获取其他通知（同类型）
        current_notice = context['notice']
        context['related_notices'] = Notice.objects.filter(
            notice_type=current_notice.notice_type,
            is_active=True
        ).exclude(id=current_notice.id)[:5]

        # 过滤已过期的相关通知
        context['related_notices'] = [
            notice for notice in context['related_notices']
            if not notice.is_expired()
        ]

        return context