from flask import Flask, render_template
import os

app = Flask(__name__)

# 公司 logo
COMPANY_LOGO = 'images/星野传媒有限公司logo.png'

@app.context_processor
def inject_globals():
    return dict(company_logo=COMPANY_LOGO)

# 扫描模特图片
def get_model_images():
    img_dir = os.path.join(app.static_folder, 'images')
    files = []
    if os.path.exists(img_dir):
        for f in sorted(os.listdir(img_dir)):
            if f.startswith('模特') and f.endswith('.png'):
                files.append('images/' + f)
    return files

MODEL_IMAGES = get_model_images()

# ========================================
# 案例数据
# ========================================
CASES = [
    {
        'id': 1,
        'brand': 'MegaRed 脉拓',
        'title': '母亲节情感特辑',
        'video': 'images/Megred脉拓.mp4',
        'cover': '',
        'data': {
            'gmv': '1.2w',
            'roi': '3.29',
            'ctr': '9.5%'
        },
        'desc': '为品牌方制作的母亲节特辑，星野工作室承包了脚本创作、拍摄、剪辑一条龙内容制作，凭借沉浸式的情感代入，该视频在母亲节当天成交 1.2w，ROI 3.29，点击率 9.5%。',
        'tag': '爆款视频'
    },
    {
        'id': 2,
        'brand': 'MoveFree 益节',
        'title': '真人口播长期投放',
        'video': 'images/MoveFree益节.mp4',
        'cover': '',
        'data': {
            'gmv': '100w+',
            'roi': '1.5+',
            'period': '2024.07 - 双11'
        },
        'desc': '为品牌方制作的真人口播，由品牌方提供脚本和主播出镜，星野工作室承包拍摄和剪辑，该素材在千川从 2024 年 7 月份投放至双 11，GMV 破 100w，ROI 1.5 以上。',
        'tag': '长期爆款'
    },
    {
        'id': 3,
        'brand': 'Optrex 爱滴氏',
        'title': '真人口播持续投放',
        'video': 'images/Optrex爱滴氏.mp4',
        'cover': '',
        'data': {
            'gmv': '50w+',
            'roi': '1.4+',
            'period': '2024.10 - 至今'
        },
        'desc': '为品牌方制作的真人口播，由品牌方提供脚本和主播出镜，星野工作室承包拍摄，该素材在千川从 2024 年 10 月份投放至今，GMV 破 50w，ROI 1.4 以上。',
        'tag': '持续投放'
    }
]

# ========================================
# 业务板块
# ========================================
SERVICES = [
    {
        'id': 'koubo',
        'icon': '🎤',
        'title': '真人口播拍摄',
        'videos': ['images/真人口播.mp4', 'images/真人口播2.mp4', 'images/真人口播3.mp4'],
        'desc': '针对大健康产品定制专业化口播脚本，涵盖用户痛点挖掘、产品功效讲解、场景化种草、合规科普、信任背书等内容。',
        'features': [
            '医生科普 / 达人种草 / 素人体验 / 品牌解说',
            '话术规避违规词，适配千川信息流投放',
            '真人出镜自然真实，转化率高、通过率稳'
        ]
    },
    {
        'id': 'shijing',
        'icon': '📷',
        'title': '产品实景拍摄',
        'videos': ['images/产品实景拍摄.mp4', 'images/产品展示拍摄2.mp4'],
        'desc': '专业灯光布景、精细化产品构图，聚焦大健康产品细节、使用场景、使用前后效果展示。',
        'features': [
            '静物特写 / 场景沉浸式 / 居家实拍 / 对比测评',
            '画面高清质感高级，贴合大健康品牌调性',
            '适配投流吸睛需求，有效提升点击率'
        ]
    },
    {
        'id': 'quancheng',
        'icon': '🎬',
        'title': '全案定制服务',
        'desc': '从脚本策划到成片交付，一站式全包服务，无需客户对接多方渠道，省心省力。',
        'features': [
            '脚本策划 → 拍摄制作 → 精剪包装 → 合规审片',
            '专属团队全程跟进，把控每一个环节质量',
            '7 天极速交付，急单可加急处理'
        ]
    }
]

# ========================================
# 合作品牌
# ========================================
BRANDS = [
    {'name': 'MoveFree 益节', 'logo': 'images/logo-MoveFree益节.png'},
    {'name': 'Durex 杜蕾斯', 'logo': 'images/logo-杜蕾斯.png'},
    {'name': 'MegaRed 脉拓', 'logo': 'images/logo-MegaRed脉拓.png'},
    {'name': 'Optrex 爱滴氏', 'logo': 'images/logo-Optrex爱滴氏.png'},
    {'name': '汤臣倍健', 'logo': 'images/logo-汤臣倍健.png'},
    {'name': '谷雨', 'logo': 'images/logo-谷雨.png'},
]


@app.route('/')
def index():
    return render_template('index.html', services=SERVICES, brands=BRANDS, cases=CASES)


@app.route('/about')
def about():
    return render_template('about.html', company_logo=COMPANY_LOGO, model_images=MODEL_IMAGES)


@app.route('/services')
def services():
    return render_template('services.html', services=SERVICES)


@app.route('/cases')
def cases():
    return render_template('cases.html', cases=CASES, brands=BRANDS)


@app.route('/contact')
def contact():
    return render_template('contact.html')


if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5001))
    app.run(host='0.0.0.0', port=port, debug=False)
