from django.shortcuts import render, get_object_or_404
from django.http import FileResponse
from django.db.models import F
from .models import DownloadResource


def download_list(request, category=None):
    """资料下载列表"""
    if category:
        resources = DownloadResource.objects.filter(category=category, is_published=True)
    else:
        resources = DownloadResource.objects.filter(is_published=True)

    context = {
        'resources': resources,
        'category': category,
    }
    return render(request, 'download/download_list.html', context)


def download_file(request, pk):
    """文件下载"""
    resource = get_object_or_404(DownloadResource, pk=pk, is_published=True)

    # 增加下载次数
    DownloadResource.objects.filter(pk=pk).update(download_count=F('download_count') + 1)

    # 返回文件
    response = FileResponse(resource.file.open('rb'))
    response['Content-Disposition'] = f'attachment; filename="{resource.file.name.split("/")[-1]}"'
    return response
