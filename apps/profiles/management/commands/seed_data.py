"""
Seed Data Command
=================
This command populates the database with initial data for the portfolio.

Usage:
    python manage.py seed_data

What it does:
    1. Creates or updates your Profile
    2. Adds your Skills (categorized)
    3. Adds your Work Experience
    4. Adds your Education
    5. Adds your Projects
"""

from django.core.management.base import BaseCommand
from apps.profiles.models import Profile
from apps.skills.models import SkillCategory, Skill
from apps.experience.models import Experience, Education
from apps.projects.models import Project


class Command(BaseCommand):
    help = 'Seeds the database with portfolio data for Battala Sivaram'

    def handle(self, *args, **options):
        self.stdout.write('🌱 Starting to seed data...\n')
        
        self.create_profile()
        self.create_skills()
        self.create_experience()
        self.create_education()
        self.create_projects()
        
        self.stdout.write(self.style.SUCCESS('\n✅ All seed data created successfully!'))
        self.stdout.write('\n📌 You can now:')
        self.stdout.write('   1. Run: py manage.py runserver')
        self.stdout.write('   2. Visit: http://localhost:8000/admin')
        self.stdout.write('   3. Login with: admin / admin123')

    def create_profile(self):
        """Create or update the main profile."""
        self.stdout.write('👤 Creating Profile...')
        
        profile, created = Profile.objects.update_or_create(
            id=1,
            defaults={
                'full_name': 'Battala Sivaram',
                'title': 'Mobile Application Developer | Flutter & React Native',
                'bio': '''Hybrid Mobile App Developer with 3 years of experience designing, developing, and delivering scalable cross-platform mobile applications for Android and iOS using Flutter & React Native.

Strong expertise in Clean Architecture, MVC, MVVM, Providers, Bloc/Cubit, REST API integration, offline-first applications, testing, debugging, and performance optimization.

Proven experience owning the complete application lifecycle from requirement analysis and architecture design to development, deployment, production support, and continuous enhancement.

Experienced in collaborating with UI/UX designers, backend developers, QA teams, and cross-functional stakeholders to deliver intuitive, responsive, and high-quality mobile applications.

Strong understanding of SDLC, release management, application security, and building production-grade applications aligned with industry best practices.

📍 Open to Remote, Hybrid, Onsite opportunities
⏰ Notice Period: Immediate - 30 days''',
                'email': 'battalasiva2003@gmail.com',
                'phone': '9491839431',
                'location': 'Srikakulam, Andhra Pradesh, 532459',
                'github_url': 'https://github.com/sivaram',
                'linkedin_url': 'https://linkedin.com/in/battala-sivaram-53a78923a',
            }
        )
        
        status = 'Created' if created else 'Updated'
        self.stdout.write(self.style.SUCCESS(f'   ✓ Profile {status}'))

    def create_skills(self):
        """Create skill categories and skills."""
        self.stdout.write('🛠️ Creating Skills...')
        
        skills_data = {
            'Development': [
                ('Flutter', 5),
                ('React Native', 5),
                ('Dart', 5),
                ('JavaScript', 4),
                ('HTML', 4),
                ('CSS', 4),
            ],
            'State Management': [
                ('Bloc', 5),
                ('Provider', 5),
                ('Riverpod', 4),
                ('GetX', 4),
                ('Redux Toolkit', 4),
            ],
            'Architecture': [
                ('Clean Architecture', 5),
                ('MVC', 4),
                ('MVVM', 5),
                ('SOLID Principles', 4),
                ('Design Patterns', 4),
            ],
            'API & Data': [
                ('REST APIs', 5),
                ('GraphQL', 3),
                ('SQLite', 4),
                ('Axios', 4),
            ],
            'Firebase & Services': [
                ('Firebase Authentication', 5),
                ('Cloud Firestore', 4),
                ('Firebase Cloud Messaging (FCM)', 5),
                ('Firebase Storage', 4),
            ],
            'Platform & Integrations': [
                ('Payment Gateway (Razorpay)', 5),
                ('Google Maps', 5),
                ('WebSockets', 4),
                ('TensorFlow Lite', 3),
                ('Google ML Kit', 3),
                ('Native Integrations (Kotlin/Java/Swift)', 4),
            ],
            'Development Tools': [
                ('Android Studio', 5),
                ('Xcode', 4),
                ('Git & GitHub', 5),
                ('Gradle', 4),
                ('CocoaPods', 4),
                ('BrowserStack', 4),
            ],
            'Build & Release': [
                ('CI/CD', 4),
                ('Codemagic', 4),
                ('Bitrise', 4),
                ('Play Store Deployment', 5),
                ('App Store Deployment', 5),
            ],
        }
        
        order = 0
        for category_name, skills in skills_data.items():
            category, _ = SkillCategory.objects.update_or_create(
                name=category_name,
                defaults={'order': order}
            )
            order += 1
            
            skill_order = 0
            for skill_name, proficiency in skills:
                Skill.objects.update_or_create(
                    name=skill_name,
                    category=category,
                    defaults={
                        'proficiency': proficiency,
                        'order': skill_order
                    }
                )
                skill_order += 1
        
        total_skills = sum(len(skills) for skills in skills_data.values())
        self.stdout.write(self.style.SUCCESS(f'   ✓ {len(skills_data)} categories, {total_skills} skills created'))

    def create_experience(self):
        """Create work experience entries."""
        self.stdout.write('💼 Creating Experience...')
        
        experiences = [
            {
                'company': 'Absolin Software Solutions LLP',
                'role': 'Mobile Application Developer',
                'location': 'Visakhapatnam, India',
                'start_date': '2025-06-01',
                'end_date': None,
                'is_current': True,
                'description': '''• Developed scalable mobile applications using React Native with clean architecture and efficient state management
• Integrated REST APIs and handled complex business logic for production systems
• Improved app performance and stability through optimization and bug fixing
• Managed deployments and handled live production issues ensuring high availability
• Led a team of 3–4 developers, improving delivery speed and code quality''',
                'technologies': 'React Native, Redux, REST APIs, Clean Architecture, Team Leadership',
                'order': 0,
            },
            {
                'company': 'Juvarya Technologies Private Limited',
                'role': 'Mobile Application Developer',
                'location': 'Visakhapatnam, India',
                'start_date': '2023-12-01',
                'end_date': '2025-06-01',
                'is_current': False,
                'description': '''• Built scalable Mobile applications using React Native & Flutter
• Developed reusable and modular component architecture, reducing development time
• Implemented state management solutions using Redux, GetX, Bloc, and Riverpod
• Integrated REST APIs and optimized data handling for better performance
• Enhanced application performance by optimizing rendering and reducing load time''',
                'technologies': 'React Native, Flutter, Redux, GetX, Bloc, Riverpod, REST APIs',
                'order': 1,
            },
        ]
        
        for exp_data in experiences:
            Experience.objects.update_or_create(
                company=exp_data['company'],
                role=exp_data['role'],
                defaults=exp_data
            )
        
        self.stdout.write(self.style.SUCCESS(f'   ✓ {len(experiences)} experiences created'))

    def create_education(self):
        """Create education entries."""
        self.stdout.write('🎓 Creating Education...')
        
        education_list = [
            {
                'institution': 'Aditya Institute Of Technology And Management (AITAM) - JNTUK',
                'degree': 'Bachelor of Technology (B.Tech)',
                'field_of_study': 'Computer Science / Information Technology',
                'start_date': '2020-06-01',
                'end_date': '2024-05-01',
                'description': 'CGPA: 8.98',
                'order': 0,
            },
            {
                'institution': 'Board Of Intermediate Education AP',
                'degree': 'Intermediate (12th)',
                'field_of_study': 'MPC (Maths, Physics, Chemistry)',
                'start_date': '2018-06-01',
                'end_date': '2020-05-01',
                'description': 'CGPA: 9.63',
                'order': 1,
            },
            {
                'institution': 'Board of Secondary Education AP',
                'degree': 'SSC (10th)',
                'field_of_study': 'General',
                'start_date': '2017-06-01',
                'end_date': '2018-05-01',
                'description': 'CGPA: 9.2',
                'order': 2,
            },
        ]
        
        for edu_data in education_list:
            Education.objects.update_or_create(
                institution=edu_data['institution'],
                degree=edu_data['degree'],
                defaults=edu_data
            )
        
        self.stdout.write(self.style.SUCCESS(f'   ✓ {len(education_list)} education entries created'))

    def create_projects(self):
        """Create portfolio projects."""
        self.stdout.write('📁 Creating Projects...')
        
        projects = [
            {
                'title': 'Srilalitha Enterprises',
                'slug': 'srilalitha-enterprises',
                'short_description': 'Multi-platform logistics system with Hub Operations, Warehouse Management, and Delivery Partner applications.',
                'description': '''A comprehensive logistics and operations management system built with React Native, featuring multiple interconnected applications.

Key Features & Achievements:
• Architected and maintained a Melos Monorepo to manage multiple React Native applications for Hub Operations, Warehouse Management, and Delivery Partner platforms with shared reusable modules, improving code maintainability and development efficiency.

• Optimized service request allocation by implementing real-time location tracking using Google Maps, Geolocation, and WebSocket communication, enabling nearest-hub assignment, live delivery tracking, and faster operational response.

• Built an intelligent ticket management system with priority-based workflows, status tracking, due dates, attachments, and automated request routing to improve issue resolution efficiency.

• Enhanced application performance by optimizing widget rendering, API communication, reusable components, and state management, reducing code duplication and improving overall application responsiveness.

• Integrated Firebase Cloud Messaging (FCM) to deliver real-time notifications for order updates, inventory movements, delivery status, and operational alerts, improving communication across hubs and delivery teams.

• Managed end-to-end production lifecycle including Play Store deployments, live production support, bug fixing, performance tuning, and continuous application enhancements to ensure high availability and stability.''',
                'tech_stack': 'React Native, Melos Monorepo, Google Maps, WebSocket, Firebase FCM, REST APIs, Redux',
                'live_url': '',
                'github_url': '',
                'status': 'completed',
                'is_featured': True,
                'order': 0,
            },
            {
                'title': 'Wheelsmart',
                'slug': 'wheelsmart',
                'short_description': 'AI-powered vehicle comparison and insights application with secure payment integration.',
                'description': '''A scalable React Native application for vehicle comparison, price alerts, and real-time automotive insights.

Key Features & Achievements:
• Designed and developed scalable React Native application with clean architecture, advanced state management, and responsive user interfaces with consistent user experience across multiple devices and platforms.

• Integrated REST APIs, implementing features such as vehicle comparison, price alerts, and real-time insights.

• Implemented secure Razorpay payment gateway with transaction validation, payment verification, error handling, and reliable transaction flow, ensuring seamless and secure payment processing for end users.

• Developed an advanced bike comparison engine with real-time vehicle insights, intelligent price alerts, and AI-driven recommendations, improving comparison accuracy and reducing user decision-making time by approximately 20%.

• Implemented offline support using SQLite for local data storage and synchronization, improving application reliability in low-network conditions.

• Managed end-to-end application lifecycle including deployment to Play Store/App Store, production support, bug fixing, and performance optimization.''',
                'tech_stack': 'React Native, Clean Architecture, Razorpay, SQLite, REST APIs, AI/ML Recommendations',
                'live_url': '',
                'github_url': '',
                'status': 'completed',
                'is_featured': True,
                'order': 1,
            },
            {
                'title': 'Nivaas',
                'slug': 'nivaas',
                'short_description': 'Community management application for apartment complexes with payment integration and role-based access.',
                'description': '''A scalable cross-platform community management application using React Native, delivering a seamless user experience across Android and iOS platforms.

Key Features & Achievements:
• Developed a scalable cross-platform community management application using React Native, delivering a seamless user experience across Android and iOS platforms with responsive and high-performance UI.

• Designed and implemented secure role-based access for Admins, Owners, Tenants, and Family Members, enabling personalized workflows and enhanced data security.

• Built apartment onboarding, tenant verification, maintenance management, and resident data modules, streamlining community operations and improving administrative efficiency.

• Implemented Razorpay payment integration for maintenance charges and prepaid meter billing, including automated unit consumption calculations, dynamic tariff configurations, payment verification, receipts, and transaction tracking.

• Integrated Firebase Cloud Messaging (FCM), real-time notifications, and centralized announcements to improve resident engagement and communication efficiency.

• Enhanced application performance by optimizing widget rendering, API communication, image loading, and Bloc state management, reducing screen load times by approximately 30% and improving overall application responsiveness.''',
                'tech_stack': 'React Native, Bloc, Firebase FCM, Razorpay, Role-Based Access Control, REST APIs',
                'live_url': '',
                'github_url': '',
                'status': 'completed',
                'is_featured': True,
                'order': 2,
            },
            {
                'title': 'Oquis PMS',
                'slug': 'oquis-pms',
                'short_description': 'Project Management System with task management, progress tracking, and team collaboration features.',
                'description': '''A cross-platform Project Management System using React Native, enabling project planning, task management, progress tracking, and team collaboration.

Key Features & Achievements:
• Developed a cross-platform Project Management System using React Native, enabling project planning, task management, progress tracking, and team collaboration across mobile platforms.

• Implemented secure role-based access control and customized dashboards for Admins, Managers, and Developers, improving workflow visibility and access management.

• Enhanced application responsiveness by optimizing API communication, state management, and dashboard rendering, reducing screen load times and improving overall productivity for end users.

• Integrated REST APIs, analytics, and reporting modules to provide real-time project insights, team performance metrics, and data-driven decision making.

• Optimized application performance through efficient state management and API handling, reducing screen load times and improving overall responsiveness and user experience.

• Managed deployment, production support, bug fixes, and continuous performance enhancements, ensuring application stability and scalability in production environments.''',
                'tech_stack': 'React Native, Role-Based Access, REST APIs, Analytics, State Management',
                'live_url': '',
                'github_url': '',
                'status': 'completed',
                'is_featured': False,
                'order': 3,
            },
        ]
        
        for project_data in projects:
            Project.objects.update_or_create(
                slug=project_data['slug'],
                defaults=project_data
            )
        
        self.stdout.write(self.style.SUCCESS(f'   ✓ {len(projects)} projects created'))
