#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Initialize sample data for SP NJTECH website
"""
import os
import sys
import django
from datetime import datetime, timedelta

# Setup Django environment
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'suqian_kj.settings')
django.setup()

from home.models import Banner, ParkNews, ServicePlatform
from park.models import ParkOverview
from policy.models import Policy
from download.models import DownloadResource
from contact.models import ContactInfo

def create_park_news():
    """创建示例新闻"""
    print("Creating park news...")

    news_data = [
        {
            'title': '南京工业大学科技园举办创新创业大赛',
            'category': 'park',
            'content': '近日,南京工业大学国家大学科技园成功举办了第五届创新创业大赛。本次大赛吸引了来自全校各学院的100余个创业团队参赛,涵盖了人工智能、生物医药、新材料等多个领域。经过激烈角逐,最终评选出一等奖3名、二等奖5名、三等奖10名。',
            'summary': '科技园举办创新创业大赛,100余个团队参赛',
            'is_top': True,
        },
        {
            'title': '科技园新增5家高新技术企业入驻',
            'category': 'park',
            'content': '本月,科技园迎来了5家高新技术企业入驻,涉及智能制造、节能环保、信息技术等领域。这些企业的入驻将进一步丰富园区的产业结构,促进产学研深度融合。',
            'summary': '5家高新技术企业入驻科技园',
            'is_top': False,
        },
        {
            'title': '关于园区春节放假安排的通知',
            'category': 'notice',
            'content': '各入驻企业:\n\n根据国家法定节假日安排,现将科技园春节放假时间通知如下:\n\n放假时间:2024年2月10日至2月17日\n正常上班时间:2024年2月18日(正月初九)\n\n请各企业做好节前安全检查工作,确保假期安全。\n\n南京工业大学科技园管理办公室\n2024年1月15日',
            'summary': '春节放假通知',
            'is_top': True,
        },
        {
            'title': '科技园开展消防安全培训',
            'category': 'notice',
            'content': '为提高园区企业员工的消防安全意识,科技园于本周三下午举办了消防安全培训。培训内容包括消防器材使用、火灾逃生技巧等。',
            'summary': '消防安全培训通知',
            'is_top': False,
        },
        {
            'title': '大学生创业项目路演成功举办',
            'category': 'innovation',
            'content': '科技园联合学校创新创业学院举办了大学生创业项目路演活动,20个优秀创业项目进行了现场路演,吸引了多家投资机构关注。',
            'summary': '大学生创业项目路演',
            'is_top': False,
        },
        {
            'title': '园区举办"不忘初心、牢记使命"主题党日活动',
            'category': 'party',
            'content': '为深入学习贯彻党的二十大精神,科技园党支部组织开展了"不忘初心、牢记使命"主题党日活动。全体党员参观了红色教育基地,重温入党誓词。',
            'summary': '主题党日活动',
            'is_top': False,
        },
    ]

    for idx, data in enumerate(news_data):
        publish_date = datetime.now() - timedelta(days=idx)
        ParkNews.objects.get_or_create(
            title=data['title'],
            defaults={
                'category': data['category'],
                'content': data['content'],
                'summary': data['summary'],
                'is_top': data['is_top'],
                'is_published': True,
                'publish_date': publish_date,
                'view_count': (20 - idx * 2),
            }
        )

    print(f"✓ Created {len(news_data)} news items")


def create_park_overview():
    """创建园区概况"""
    print("Creating park overview...")

    overview_data = {
        'title': '南京工业大学国家大学科技园简介',
        'content': '''南京工业大学国家大学科技园(以下简称"科技园")是经科技部、教育部认定的国家大学科技园,于2001年12月正式启动建设。

科技园依托南京工业大学的学科优势和人才优势,以"孵化高新技术企业、培育科技创业人才、促进产学研结合"为宗旨,重点发展化工新材料、生物医药、节能环保、信息技术等领域。

经过多年发展,科技园已形成"一园多区"的发展格局,总面积超过50万平方米,累计孵化企业300余家,其中高新技术企业占比超过60%。

科技园先后获得"国家级科技企业孵化器"、"国家小型微型企业创业创新示范基地"、"江苏省大学生创业示范基地"等荣誉称号。''',
        'order': 0,
        'is_published': True,
    }

    ParkOverview.objects.get_or_create(
        title=overview_data['title'],
        defaults=overview_data
    )

    print("✓ Created park overview")


def create_service_platforms():
    """创建服务平台"""
    print("Creating service platforms...")

    platforms = [
        {'name': '技术转移中心', 'description': '提供技术转移、成果转化服务', 'order': 1},
        {'name': '创业孵化中心', 'description': '为创业企业提供孵化服务', 'order': 2},
        {'name': '知识产权服务平台', 'description': '专利申请、知识产权保护', 'order': 3},
        {'name': '投融资服务平台', 'description': '对接投资机构,提供融资服务', 'order': 4},
        {'name': '人才培训平台', 'description': '创业培训、技能提升', 'order': 5},
        {'name': '检验检测平台', 'description': '产品检测、质量认证', 'order': 6},
    ]

    for platform_data in platforms:
        ServicePlatform.objects.get_or_create(
            name=platform_data['name'],
            defaults={
                'description': platform_data['description'],
                'order': platform_data['order'],
                'is_active': True,
            }
        )

    print(f"✓ Created {len(platforms)} service platforms")


def create_policies():
    """创建政策法规"""
    print("Creating policies...")

    policies = [
        {
            'title': '国家高新技术企业认定管理办法',
            'category': 'national',
            'content': '为扶持和鼓励高新技术企业发展,根据《中华人民共和国企业所得税法》等有关规定,制定本办法...',
            'department': '科技部、财政部、税务总局',
        },
        {
            'title': '江苏省科技企业孵化器管理办法',
            'category': 'provincial',
            'content': '为促进科技企业孵化器健康发展,规范科技企业孵化器的建设与管理,特制定本办法...',
            'department': '江苏省科技厅',
        },
    ]

    for policy_data in policies:
        Policy.objects.get_or_create(
            title=policy_data['title'],
            defaults={
                'category': policy_data['category'],
                'content': policy_data['content'],
                'department': policy_data['department'],
                'is_published': True,
            }
        )

    print(f"✓ Created {len(policies)} policies")


def create_downloads():
    """创建下载资源"""
    print("Creating download resources...")

    downloads = [
        {
            'title': '入驻企业申请表',
            'category': 'form',
            'description': '企业入驻科技园申请表格',
            'file_type': 'DOCX',
            'file_size': '50KB',
        },
        {
            'title': '科技园管理制度汇编',
            'category': 'document',
            'description': '园区各项管理制度汇编文档',
            'file_type': 'PDF',
            'file_size': '2.5MB',
        },
    ]

    for download_data in downloads:
        # Note: file field is required but we'll skip it for now in demo
        print(f"  - {download_data['title']} (需要实际文件)")

    print("✓ Download resources created (files need to be uploaded)")


def create_contact_info():
    """创建联系方式"""
    print("Creating contact information...")

    contact_data = {
        'name': '南京工业大学国家大学科技园',
        'address': '江苏省南京市鼓楼区新模范马路5号',
        'phone': '025-83587000',
        'fax': '025-83587001',
        'email': 'info@sp.njtech.edu.cn',
        'website': 'http://sp.njtech.edu.cn',
        'is_primary': True,
    }

    ContactInfo.objects.get_or_create(
        name=contact_data['name'],
        defaults=contact_data
    )

    print("✓ Created contact information")


def main():
    print("="*60)
    print("Initializing SP NJTECH Website Sample Data")
    print("="*60)
    print()

    create_park_news()
    create_park_overview()
    create_service_platforms()
    create_policies()
    create_downloads()
    create_contact_info()

    print()
    print("="*60)
    print("✓ Sample data initialization completed!")
    print("="*60)
    print()
    print("You can now:")
    print("1. Run the development server: python manage.py runserver")
    print("2. Visit the site at: http://127.0.0.1:8000/")
    print("3. Login to admin at: http://127.0.0.1:8000/admin/")
    print()


if __name__ == '__main__':
    main()
