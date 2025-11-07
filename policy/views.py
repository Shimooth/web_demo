from django.shortcuts import render, get_object_or_404
from django.db.models import F
from .models import Policy


def policy_list(request, category=None):
    """政策法规列表"""
    if category:
        policies = Policy.objects.filter(category=category, is_published=True)
    else:
        policies = Policy.objects.filter(is_published=True)

    context = {
        'policies': policies,
        'category': category,
    }
    return render(request, 'policy/policy_list.html', context)


def policy_detail(request, pk):
    """政策详情"""
    policy = get_object_or_404(Policy, pk=pk, is_published=True)

    # 增加浏览次数
    Policy.objects.filter(pk=pk).update(view_count=F('view_count') + 1)
    policy.refresh_from_db()

    context = {'policy': policy}
    return render(request, 'policy/policy_detail.html', context)
