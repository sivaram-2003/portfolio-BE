"""
Seed Roles Command
==================
This command creates initial professional roles and associates existing
skills, projects, and experiences with them.

Usage:
    python manage.py seed_roles

What it does:
    1. Creates professional roles (Mobile Developer, Full Stack, etc.)
    2. Associates existing skills with appropriate roles
    3. Associates existing projects with appropriate roles
    4. Associates existing experiences with appropriate roles
"""

from django.core.management.base import BaseCommand
from apps.roles.models import Role, RoleSkill, RoleProject, RoleExperience
from apps.skills.models import Skill
from apps.projects.models import Project
from apps.experience.models import Experience


class Command(BaseCommand):
    help = 'Seeds the database with professional roles and associations'

    def handle(self, *args, **options):
        self.stdout.write('🎭 Starting to seed roles...\n')
        
        self.create_roles()
        self.associate_skills()
        self.associate_projects()
        self.associate_experiences()
        
        self.stdout.write(self.style.SUCCESS('\n✅ All roles seeded successfully!'))
        self.stdout.write('\n📌 You can now:')
        self.stdout.write('   1. Visit: http://localhost:8000/admin/roles/')
        self.stdout.write('   2. API: http://localhost:8000/api/roles/')
        self.stdout.write('   3. Full profile: http://localhost:8000/api/roles/mobile-developer/full-profile/')

    def create_roles(self):
        """Create professional roles."""
        self.stdout.write('🎯 Creating Roles...')
        
        roles_data = [
            {
                'slug': 'mobile-developer',
                'name': 'Mobile Developer',
                'title': 'Mobile Application Developer',
                'tagline': 'Building seamless cross-platform experiences with Flutter & React Native',
                'description': '''Specialized in developing high-performance mobile applications for both Android and iOS platforms using Flutter and React Native. Expert in clean architecture, state management, and delivering pixel-perfect UIs with smooth animations.''',
                'theme_color': '#8B5CF6',  # Purple
                'icon': 'mobile',
                'is_active': True,
                'is_default': True,
                'display_order': 0,
                'experience_start_date': '2023-12-01',
                'bio_override': '''Hybrid Mobile App Developer with expertise in Flutter & React Native. Building scalable cross-platform applications with clean architecture, optimized performance, and intuitive user experiences.''',
            },
            {
                'slug': 'fullstack-developer',
                'name': 'Full Stack Developer',
                'title': 'Full Stack Web Developer',
                'tagline': 'End-to-end web solutions from database to deployment',
                'description': '''Full stack developer with experience in building complete web applications. Proficient in modern frontend frameworks, backend APIs, database design, and cloud deployment.''',
                'theme_color': '#06B6D4',  # Cyan
                'icon': 'code',
                'is_active': True,
                'is_default': False,
                'display_order': 1,
                'experience_start_date': '2023-12-01',
                'bio_override': '''Full Stack Developer building modern web applications with React, Django, and cloud technologies. Focused on scalable architecture and clean code practices.''',
            },
            {
                'slug': 'react-native-developer',
                'name': 'React Native Developer',
                'title': 'React Native Specialist',
                'tagline': 'Native performance with JavaScript elegance',
                'description': '''Specialized React Native developer focused on building production-grade mobile applications with native modules, optimal performance, and excellent developer experience.''',
                'theme_color': '#61DAFB',  # React blue
                'icon': 'react',
                'is_active': True,
                'is_default': False,
                'display_order': 2,
                'experience_start_date': '2023-12-01',
                'bio_override': '''React Native specialist with deep expertise in building cross-platform mobile apps. Experienced with Redux, native modules, and performance optimization.''',
            },
            {
                'slug': 'flutter-developer',
                'name': 'Flutter Developer',
                'title': 'Flutter & Dart Specialist',
                'tagline': 'Beautiful apps, one codebase',
                'description': '''Expert Flutter developer creating beautiful, natively compiled applications from a single codebase. Deep knowledge of Dart, state management patterns, and Flutter ecosystem.''',
                'theme_color': '#02569B',  # Flutter blue
                'icon': 'flutter',
                'is_active': True,
                'is_default': False,
                'display_order': 3,
                'experience_start_date': '2023-12-01',
                'bio_override': '''Flutter & Dart specialist crafting beautiful, high-performance cross-platform applications. Expert in Bloc, Clean Architecture, and Flutter best practices.''',
            },
        ]
        
        for role_data in roles_data:
            Role.objects.update_or_create(
                slug=role_data['slug'],
                defaults=role_data
            )
        
        self.stdout.write(self.style.SUCCESS(f'   ✓ {len(roles_data)} roles created'))

    def associate_skills(self):
        """Associate skills with roles."""
        self.stdout.write('🛠️ Associating Skills...')
        
        # Define which skills belong to which roles
        # Format: role_slug -> list of (skill_name, is_primary, proficiency_override)
        role_skills = {
            'mobile-developer': [
                ('Flutter', True, None),
                ('React Native', True, None),
                ('Dart', True, None),
                ('JavaScript', False, None),
                ('Bloc', True, None),
                ('Provider', False, None),
                ('Riverpod', False, None),
                ('GetX', False, None),
                ('Redux Toolkit', False, None),
                ('Clean Architecture', True, None),
                ('MVVM', False, None),
                ('REST APIs', True, None),
                ('SQLite', False, None),
                ('Firebase Authentication', False, None),
                ('Firebase Cloud Messaging (FCM)', True, None),
                ('Payment Gateway (Razorpay)', False, None),
                ('Google Maps', False, None),
                ('Android Studio', False, None),
                ('Xcode', False, None),
                ('Git & GitHub', False, None),
                ('Play Store Deployment', False, None),
                ('App Store Deployment', False, None),
            ],
            'fullstack-developer': [
                ('JavaScript', True, None),
                ('HTML', True, None),
                ('CSS', True, None),
                ('React Native', False, 3),  # Lower proficiency for web context
                ('REST APIs', True, None),
                ('GraphQL', False, None),
                ('SQLite', False, None),
                ('Firebase Authentication', False, None),
                ('Cloud Firestore', False, None),
                ('Git & GitHub', True, None),
            ],
            'react-native-developer': [
                ('React Native', True, None),
                ('JavaScript', True, None),
                ('Redux Toolkit', True, None),
                ('REST APIs', True, None),
                ('Clean Architecture', True, None),
                ('MVVM', False, None),
                ('Firebase Cloud Messaging (FCM)', False, None),
                ('Payment Gateway (Razorpay)', False, None),
                ('Google Maps', False, None),
                ('WebSockets', False, None),
                ('Android Studio', False, None),
                ('Xcode', False, None),
                ('Git & GitHub', False, None),
                ('Play Store Deployment', False, None),
                ('App Store Deployment', False, None),
            ],
            'flutter-developer': [
                ('Flutter', True, None),
                ('Dart', True, None),
                ('Bloc', True, None),
                ('Provider', True, None),
                ('Riverpod', False, None),
                ('GetX', False, None),
                ('Clean Architecture', True, None),
                ('MVVM', False, None),
                ('REST APIs', True, None),
                ('SQLite', False, None),
                ('Firebase Authentication', False, None),
                ('Firebase Cloud Messaging (FCM)', False, None),
                ('Payment Gateway (Razorpay)', False, None),
                ('Google Maps', False, None),
                ('Android Studio', False, None),
                ('Git & GitHub', False, None),
                ('Play Store Deployment', False, None),
                ('App Store Deployment', False, None),
            ],
        }
        
        total_associations = 0
        
        for role_slug, skills in role_skills.items():
            try:
                role = Role.objects.get(slug=role_slug)
            except Role.DoesNotExist:
                self.stdout.write(self.style.WARNING(f'   ⚠ Role {role_slug} not found, skipping'))
                continue
            
            order = 0
            for skill_name, is_primary, proficiency_override in skills:
                try:
                    skill = Skill.objects.get(name=skill_name)
                    RoleSkill.objects.update_or_create(
                        role=role,
                        skill=skill,
                        defaults={
                            'is_primary': is_primary,
                            'is_visible': True,
                            'display_order': order,
                            'proficiency_override': proficiency_override,
                        }
                    )
                    total_associations += 1
                    order += 1
                except Skill.DoesNotExist:
                    self.stdout.write(self.style.WARNING(f'   ⚠ Skill "{skill_name}" not found'))
        
        self.stdout.write(self.style.SUCCESS(f'   ✓ {total_associations} skill associations created'))

    def associate_projects(self):
        """Associate projects with roles."""
        self.stdout.write('📁 Associating Projects...')
        
        # Define project-role associations
        # Format: project_slug -> list of (role_slug, is_featured, contribution_note)
        project_roles = {
            'srilalitha-enterprises': [
                ('mobile-developer', True, 'Architected React Native monorepo for multiple mobile apps including Hub Operations, Warehouse Management, and Delivery Partner platforms'),
                ('react-native-developer', True, 'Built scalable React Native applications with Melos monorepo, real-time WebSocket tracking, and Firebase integrations'),
            ],
            'wheelsmart': [
                ('mobile-developer', True, 'Developed full mobile application with AI-powered vehicle comparison and Razorpay payment integration'),
                ('react-native-developer', True, 'Built React Native app with clean architecture, offline SQLite support, and advanced state management'),
            ],
            'nivaas': [
                ('mobile-developer', True, 'Created cross-platform community management app with role-based access and payment integration'),
                ('react-native-developer', True, 'Implemented secure React Native application with Firebase FCM and Razorpay integration'),
            ],
            'oquis-pms': [
                ('mobile-developer', False, 'Developed project management mobile app with role-based dashboards and analytics'),
                ('react-native-developer', False, 'Built React Native PMS with optimized state management and REST API integration'),
                ('fullstack-developer', False, 'Contributed to API integration and analytics modules'),
            ],
        }
        
        total_associations = 0
        
        for project_slug, roles in project_roles.items():
            try:
                project = Project.objects.get(slug=project_slug)
            except Project.DoesNotExist:
                self.stdout.write(self.style.WARNING(f'   ⚠ Project {project_slug} not found, skipping'))
                continue
            
            order = 0
            for role_slug, is_featured, contribution_note in roles:
                try:
                    role = Role.objects.get(slug=role_slug)
                    RoleProject.objects.update_or_create(
                        role=role,
                        project=project,
                        defaults={
                            'is_featured': is_featured,
                            'is_visible': True,
                            'display_order': order,
                            'contribution_note': contribution_note,
                        }
                    )
                    total_associations += 1
                    order += 1
                except Role.DoesNotExist:
                    self.stdout.write(self.style.WARNING(f'   ⚠ Role "{role_slug}" not found'))
        
        self.stdout.write(self.style.SUCCESS(f'   ✓ {total_associations} project associations created'))

    def associate_experiences(self):
        """Associate experiences with roles."""
        self.stdout.write('💼 Associating Experiences...')
        
        # Define experience-role associations
        # Format: (company, role) -> list of (role_slug, relevance_note)
        experience_roles = {
            ('Absolin Software Solutions LLP', 'Mobile Application Developer'): [
                ('mobile-developer', 'Primary role - developing React Native applications with clean architecture'),
                ('react-native-developer', 'Specialized React Native development with Redux and team leadership'),
            ],
            ('Juvarya Technologies Private Limited', 'Mobile Application Developer'): [
                ('mobile-developer', 'Built mobile apps using both React Native and Flutter'),
                ('react-native-developer', 'React Native development with Redux and GetX state management'),
                ('flutter-developer', 'Flutter development with Bloc and Riverpod state management'),
            ],
        }
        
        total_associations = 0
        
        for (company, exp_role), roles in experience_roles.items():
            try:
                experience = Experience.objects.get(company=company, role=exp_role)
            except Experience.DoesNotExist:
                self.stdout.write(self.style.WARNING(f'   ⚠ Experience at {company} not found, skipping'))
                continue
            
            order = 0
            for role_slug, relevance_note in roles:
                try:
                    role = Role.objects.get(slug=role_slug)
                    RoleExperience.objects.update_or_create(
                        role=role,
                        experience=experience,
                        defaults={
                            'is_visible': True,
                            'display_order': order,
                            'relevance_note': relevance_note,
                        }
                    )
                    total_associations += 1
                    order += 1
                except Role.DoesNotExist:
                    self.stdout.write(self.style.WARNING(f'   ⚠ Role "{role_slug}" not found'))
        
        self.stdout.write(self.style.SUCCESS(f'   ✓ {total_associations} experience associations created'))
