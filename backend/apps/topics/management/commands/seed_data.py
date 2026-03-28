"""Seed initial categories and trending topics"""
from django.core.management.base import BaseCommand
from django.utils.text import slugify
from apps.topics.models import Category, Topic

CATEGORIES = [
    {'name':'Academic','slug':'academic','icon':'🎓','color':'#6366F1','order':1},
    {'name':'Programming','slug':'programming','icon':'💻','color':'#22D3EE','order':2},
    {'name':'Web Development','slug':'web-development','icon':'🌐','color':'#3B82F6','order':3},
    {'name':'Data Science & AI','slug':'data-science-ai','icon':'🤖','color':'#8B5CF6','order':4},
    {'name':'Mobile Development','slug':'mobile-development','icon':'📱','color':'#10B981','order':5},
    {'name':'Cybersecurity','slug':'cybersecurity','icon':'🔐','color':'#EF4444','order':6},
    {'name':'DevOps & Cloud','slug':'devops-cloud','icon':'☁️','color':'#F59E0B','order':7},
    {'name':'Design & UX','slug':'design-ux','icon':'🎨','color':'#EC4899','order':8},
    {'name':'Digital Marketing','slug':'digital-marketing','icon':'📣','color':'#F97316','order':9},
    {'name':'Language Learning','slug':'language-learning','icon':'🗣️','color':'#14B8A6','order':10},
    {'name':'Robotics & Electronics','slug':'robotics-electronics','icon':'🤖','color':'#6366F1','order':11},
    {'name':'Business & Finance','slug':'business-finance','icon':'💼','color':'#84CC16','order':12},
    {'name':'Arts & Music','slug':'arts-music','icon':'🎵','color':'#A855F7','order':13},
    {'name':'Health & Medicine','slug':'health-medicine','icon':'⚕️','color':'#22D3EE','order':14},
    {'name':'Mathematics','slug':'mathematics','icon':'📐','color':'#3B82F6','order':15},
]

TOPICS = [
    # Academic
    ('Class 1 Mathematics','academic','elementary','📐','Numbers, counting, basic addition and subtraction for beginners',True,50000),
    ('Class 5 Science','academic','elementary','🔬','Living things, environment, basic physics for grade 5',False,30000),
    ('Class 10 Mathematics','academic','high','📊','Algebra, geometry, trigonometry for SSC level',True,120000),
    ('HSC Physics','academic','high','⚡','Mechanics, waves, thermodynamics, electricity',True,80000),
    ('HSC Chemistry','academic','high','🧪','Organic, inorganic, physical chemistry',False,70000),
    ('HSC Biology','academic','high','🧬','Cell biology, genetics, ecology',False,65000),
    ('Undergraduate Calculus','academic','undergraduate','∫','Limits, derivatives, integrals, multivariable calculus',False,40000),
    ('Linear Algebra','academic','undergraduate','🔢','Vectors, matrices, eigenvalues, transformations',False,35000),
    ('PhD Research Methodology','academic','phd','🔭','Research design, statistics, academic writing, publishing',False,10000),
    # Programming
    ('Python Programming','programming','any','🐍','Learn Python from absolute basics to advanced — most popular language',True,500000),
    ('C Programming','programming','any','⚙️','Systems programming, pointers, memory management',True,200000),
    ('Java Programming','programming','any','☕','OOP, enterprise development, Android basics',True,300000),
    ('JavaScript','programming','any','⚡','Scripting, DOM, async, modern ES6+',True,450000),
    ('C++ Programming','programming','any','🔧','Performance programming, STL, competitive coding',False,180000),
    ('Rust Programming','programming','professional','🦀','Systems programming, memory safety, performance',False,50000),
    ('Go Programming','programming','professional','🐹','Concurrency, microservices, cloud-native',False,70000),
    # Web Dev
    ('HTML & CSS','web-development','any','🌐','Build websites from scratch, responsive design',True,600000),
    ('React.js','web-development','any','⚛️','Component-based UI, hooks, state management',True,400000),
    ('Django (Python)','web-development','any','🔧','Full-stack web with Python, REST APIs, deployment',True,250000),
    ('Node.js & Express','web-development','any','🟢','Backend JavaScript, APIs, real-time apps',True,300000),
    ('Next.js','web-development','professional','▲','Full-stack React, SSR, deployment on Vercel',False,150000),
    ('Vue.js','web-development','any','💚','Progressive framework, reactive UI',False,120000),
    # Data Science & AI
    ('Data Science','data-science-ai','any','📊','Python for data, pandas, visualization, ML intro',True,350000),
    ('Machine Learning','data-science-ai','any','🤖','Supervised, unsupervised, scikit-learn, real projects',True,280000),
    ('Deep Learning','data-science-ai','professional','🧠','Neural networks, TensorFlow, PyTorch, CNNs, RNNs',True,200000),
    ('Natural Language Processing','data-science-ai','professional','💬','Text processing, transformers, LLMs, BERT, GPT',False,100000),
    ('Computer Vision','data-science-ai','professional','👁️','Image processing, OpenCV, object detection, YOLO',False,90000),
    ('Data Engineering','data-science-ai','professional','⚙️','ETL pipelines, Spark, Airflow, data warehouses',False,70000),
    # Mobile
    ('Flutter & Dart','mobile-development','any','🦋','Cross-platform mobile apps for iOS and Android',True,200000),
    ('React Native','mobile-development','any','📱','JavaScript-based mobile development',True,180000),
    ('Android (Kotlin)','mobile-development','any','🤖','Native Android development with Kotlin',False,150000),
    ('iOS (Swift)','mobile-development','any','🍎','Native iOS development with Swift',False,120000),
    # Cybersecurity
    ('Ethical Hacking','cybersecurity','any','🔐','Penetration testing, vulnerability assessment, tools',True,250000),
    ('Network Security','cybersecurity','professional','🛡️','Firewalls, VPNs, intrusion detection, cryptography',False,100000),
    ('Bug Bounty Hunting','cybersecurity','professional','🎯','Finding vulnerabilities, reporting, platforms',False,80000),
    # DevOps
    ('Docker & Kubernetes','devops-cloud','professional','🐳','Containerization, orchestration, microservices',True,200000),
    ('AWS Cloud','devops-cloud','professional','☁️','EC2, S3, Lambda, RDS, DevOps on AWS',True,180000),
    ('CI/CD & Git','devops-cloud','any','🔄','Version control, GitHub Actions, Jenkins, deployment',True,150000),
    # Design
    ('UI/UX Design','design-ux','any','🎨','User research, wireframing, prototyping, Figma',True,300000),
    ('Figma','design-ux','any','🖌️','Design tools, components, auto-layout, collaboration',True,200000),
    ('Graphic Design','design-ux','any','✏️','Principles, typography, color theory, Adobe tools',False,180000),
    # Marketing
    ('Digital Marketing','digital-marketing','any','📣','SEO, social media, email marketing, ads',True,250000),
    ('SEO','digital-marketing','any','🔍','On-page, off-page, technical SEO, ranking',True,180000),
    ('Content Marketing','digital-marketing','any','📝','Blog writing, video content, strategy',False,120000),
    # Language
    ('IELTS Preparation','language-learning','any','📝','All 4 bands: Reading, Writing, Listening, Speaking',True,400000),
    ('English Speaking','language-learning','any','🗣️','Fluency, pronunciation, vocabulary, confidence',True,350000),
    ('TOEFL Preparation','language-learning','any','📋','Academic English for US university admissions',False,150000),
    # Robotics
    ('Arduino Programming','robotics-electronics','any','⚙️','Microcontrollers, sensors, actuators, IoT',True,150000),
    ('Robotics with ROS','robotics-electronics','professional','🤖','Robot Operating System, SLAM, motion planning',False,50000),
    ('IoT Development','robotics-electronics','any','📡','Connected devices, MQTT, sensors, cloud integration',True,120000),
    ('Embedded Systems','robotics-electronics','professional','🔌','Low-level programming, RTOS, ARM, bare metal',False,60000),
    # Business
    ('Freelancing','business-finance','any','💰','Fiverr, Upwork, client management, pricing',True,300000),
    ('Accounting Basics','business-finance','any','📒','Bookkeeping, financial statements, taxation',False,100000),
    ('Stock Market Investing','business-finance','any','📈','Fundamentals, technical analysis, portfolio',True,200000),
    # Arts
    ('Video Editing','arts-music','any','🎬','Premiere Pro, DaVinci Resolve, storytelling',True,250000),
    ('Music Production','arts-music','any','🎵','DAW, mixing, mastering, FL Studio, Ableton',False,100000),
    ('Photography','arts-music','any','📷','Composition, lighting, editing, Lightroom',False,150000),
    # Health
    ('Basic Medical Sciences','health-medicine','undergraduate','⚕️','Anatomy, physiology, biochemistry for med students',False,80000),
    ('Nutrition & Wellness','health-medicine','any','🥗','Macros, micronutrients, healthy habits',False,120000),
]

class Command(BaseCommand):
    help = 'Seed initial categories and topics'

    def handle(self, *args, **options):
        # Create categories
        cat_map = {}
        for c in CATEGORIES:
            obj, created = Category.objects.get_or_create(slug=c['slug'], defaults=c)
            cat_map[c['slug']] = obj
            if created:
                self.stdout.write(f'Created category: {obj.name}')

        # Create topics
        for t in TOPICS:
            name, cat_slug, level, icon, desc, trending, count = t
            cat = cat_map.get(cat_slug)
            if not cat:
                continue
            slug = slugify(name)
            obj, created = Topic.objects.get_or_create(
                slug=slug,
                defaults={
                    'name': name, 'category': cat, 'level': level,
                    'icon': icon, 'description': desc,
                    'is_trending': trending, 'learner_count': count,
                    'tags': [name.lower(), cat_slug, level]
                }
            )
            if created:
                self.stdout.write(f'Created topic: {obj.name}')

        self.stdout.write(self.style.SUCCESS('✅ Seed data loaded successfully!'))
