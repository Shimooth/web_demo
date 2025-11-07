"""
初始化数据脚本
"""
import os
import sys
import django

# 添加项目路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# 设置Django环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'suqian_kj.settings')
django.setup()

from news.models import News, NewsCategory
from notices.models import Notice
from django.contrib.auth import get_user_model
from django.utils import timezone

User = get_user_model()

def create_sample_data():
    """创建示例数据"""
    print("开始创建示例数据...")

    # 创建示例用户
    try:
        # 获取或创建管理员用户
        admin_user, created = User.objects.get_or_create(
            username='editor',
            defaults={
                'email': 'editor@suqian.gov.cn',
                'first_name': '编辑员',
                'user_type':'editor',
                'is_staff': True
            }
        )
        if created:
            admin_user.set_password('editor123')
            admin_user.save()
            print("创建编辑员用户成功")
    except Exception as e:
        print(f"创建用户失败: {e}")
        admin_user = User.objects.filter(is_staff=True).first()
        if not admin_user:
            print("警告: 没有找到管理员用户，请先创建管理员")
            return

    # 创建示例新闻
    news_data = [
        {
            'title': '宿迁市科技局荣获江苏省科技创新先进单位称号',
            'content': '''宿迁市科技局在江苏省科技创新工作中表现出色，荣获"科技创新先进单位"称号。

本次评选历时三个月，来自全省各地的13个地市科技局参加了此次评选。我市科技局在多个项目中展现出了优异的创新能力和良好的服务水平。

特别是在产学研合作项目中，我市科技局凭借出色的组织协调和创新能力，最终赢得了专家组的高度认可，获得先进称号。这充分展现了我市科技创新工作的成果和科技局全体人员的综合素质。

此次获奖不仅是对我市科技局工作的肯定，更是对我市全面贯彻创新驱动发展战略，推动经济社会高质量发展的认可。

宿迁市科技局将继续秉承科技创新理念，为推动全市科技进步和产业升级而努力奋斗。''',
            'category': '竞赛获奖',
            'author': '科技局办公室',
            'is_top': True,
            'is_active': True,
            'publish_date': timezone.now() - timezone.timedelta(days=2)
        },
        {
            'title': '宿迁市科技局举办2024年科技创新大会',
            'content': '''宿迁市科技局于2024年4月15日成功举办了科技创新大会。

本次大会共有来自全市各企事业单位、科研院所的300余名代表参加，设置了政策解读、项目路演、成果展示等多个环节，共计20个科技创新项目进行展示交流。

大会开幕式上，市长发表了热情洋溢的讲话，鼓励大家发扬"创新、协调、绿色、开放、共享"的发展理念，在科技创新中展现新作为，创出新成果，为宿迁发展贡献力量。

经过一天的深入交流，多个项目达成了合作意向。本次大会不仅促进了产学研深度融合，也激发了全社会的创新活力，营造了良好的创新氛围。

科技局局长表示，今后将继续举办更多类似的科技创新活动，为全市创新主体提供展示平台，促进宿迁科技创新事业的发展。''',
            'category': '科技资讯',
            'author': '科技局办公室',
            'is_top': False,
            'is_active': True,
            'publish_date': timezone.now() - timezone.timedelta(days=5)
        },
        {
            'title': '科技局政务服务改革取得新突破',
            'content': '''宿迁市科技局在政务服务改革方面取得了重要突破。

近年来，科技局积极响应国家"放管服"改革的号召，不断探索新的政务服务模式和方法。通过引入先进的信息化技术和管理理念，科技局的政务服务质量和效率得到了显著提升。

其中，"一网通办"服务模式的推广使用，使得企业和群众可以随时随地进行业务办理，大大提高了办事效率。同时，服务过程中采用了"分类办理"的方法，针对不同类型的业务制定个性化的服务方案，确保每个服务对象都能得到满意的服务。

此外，科技局还加强了与先进地区科技部门的交流学习，定期邀请专家进行指导培训，不断提升工作人员的服务水平。

这些改革措施的实施，使得科技局的政务服务工作走在了全市前列，为优化营商环境和推动高质量发展奠定了坚实的基础。''',
            'category': '政策文件',
            'author': '科技局政务服务处',
            'is_top': True,
            'is_active': True,
            'publish_date': timezone.now() - timezone.timedelta(days=7)
        }
    ]

    for news_info in news_data:
        try:
            # 生成slug
            import re
            slug = re.sub(r'[^\w\s-]', '', news_info['title']).strip()
            slug = re.sub(r'[-\s]+', '-', slug)

            news, created = News.objects.get_or_create(
                slug=slug,
                defaults=news_info
            )
            if created:
                print(f"创建新闻: {news.title}")
        except Exception as e:
            print(f"创建新闻失败 {news_info['title']}: {e}")

    # 创建示例通知
    notice_data = [
        {
            'title': '关于举办2024年体育文化节的通知',
            'content': '''各院系、各部门：

为丰富校园文化生活，增强学生体质，培养团队合作精神，经研究决定，我校将于2024年5月举办体育文化节。

现将有关事项通知如下：

一、活动时间：2024年5月10日-5月20日

二、活动地点：九龙湖校区体育场、体育馆

三、参加对象：全校师生

四、活动内容：
1. 开幕式及文艺表演
2. 各类体育比赛
3. 体育知识竞赛
4. 健康讲座
5. 闭幕式及颁奖仪式

五、报名方式：
请各院系于4月30日前将参赛名单报至体育系办公室。

六、注意事项：
1. 请各院系高度重视，认真组织学生参加活动。
2. 参赛队员必须身体健康，购买人身意外保险。
3. 比赛期间注意安全，遵守比赛规则。

特此通知。

宿迁市科技局
2024年4月15日''',
            'notice_type': '活动',
            'publisher': '科技局办公室',
            'is_important': True,
            'is_active': True,
            'expiry_date': timezone.now() + timezone.timedelta(days=30),
            'publish_date': timezone.now() - timezone.timedelta(days=10)
        },
        {
            'title': '关于加强科技项目申报管理的通知',
            'content': '''各相关单位、企业和科研人员：

为进一步规范科技项目申报管理，提高项目实施质量，保障科技创新工作顺利开展，现就有关事项通知如下：

一、申报时间：
1. 上半年项目申报：1月1日-3月31日
2. 下半年项目申报：7月1日-9月30日
3. 应急项目申报：全年受理

二、申报条件：
1. 申报单位需在我市注册成立满一年。
2. 项目负责人具有相关专业中级以上技术职称。
3. 项目具有较高的科技创新性和市场前景。
4. 申报材料真实有效，符合相关规定要求。

三、申报流程：
1. 网上注册并填写申报信息。
2. 提交相关证明材料。
3. 专家评审论证。
4. 公示并下达立项通知。

四、注意事项：
1. 申报前请仔细阅读申报指南。
2. 确保申报材料完整、规范。
3. 如有问题请及时咨询科技局相关科室。

请各相关单位认真组织申报，确保项目质量，共同推动我市科技创新工作发展。

宿迁市科技局
2024年4月10日''',
            'notice_type': '规定',
            'publisher': '科技局项目管理处',
            'is_important': False,
            'is_active': True,
            'expiry_date': timezone.now() + timezone.timedelta(days=90),
            'publish_date': timezone.now() - timezone.timedelta(days=15)
        }
    ]

    for notice_info in notice_data:
        try:
            # 生成slug
            import re
            slug = re.sub(r'[^\w\s-]', '', notice_info['title']).strip()
            slug = re.sub(r'[-\s]+', '-', slug)

            notice, created = Notice.objects.get_or_create(
                slug=slug,
                defaults=notice_info
            )
            if created:
                print(f"创建通知: {notice.title}")
        except Exception as e:
            print(f"创建通知失败 {notice_info['title']}: {e}")

    print("示例数据创建完成！")

if __name__ == '__main__':
    create_sample_data()