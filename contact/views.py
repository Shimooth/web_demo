from django.shortcuts import render, redirect
from django.contrib import messages as django_messages
from .models import ContactInfo, Message


def contact(request):
    """联系我们视图"""
    contact_info = ContactInfo.objects.filter(is_primary=True).first()
    if not contact_info:
        contact_info = ContactInfo.objects.first()

    if request.method == 'POST':
        # 处理留言表单
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        email = request.POST.get('email', '')
        subject = request.POST.get('subject')
        content = request.POST.get('content')

        if name and phone and subject and content:
            Message.objects.create(
                name=name,
                phone=phone,
                email=email,
                subject=subject,
                content=content
            )
            django_messages.success(request, '留言提交成功,我们会尽快回复您!')
            return redirect('contact:contact')
        else:
            django_messages.error(request, '请填写所有必填项!')

    context = {'contact_info': contact_info}
    return render(request, 'contact/contact.html', context)
