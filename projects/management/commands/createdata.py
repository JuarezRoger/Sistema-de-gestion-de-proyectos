from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from projects.models import Project, Task, Team
from datetime import date, timedelta


class Command(BaseCommand):
    help = 'Crea datos de ejemplo para el sistema'

    def handle(self, *args, **options):
        user, created = User.objects.get_or_create(
            username='demo',
            defaults={
                'email': 'demo@taskflow.com',
                'first_name': 'Usuario',
                'last_name': 'Demo'
            }
        )
        if created:
            user.set_password('demo123')
            user.save()
            self.stdout.write(self.style.SUCCESS(f'Usuario demo creado: demo / demo123'))

        team1 = Team.objects.get_or_create(name='Equipo de Desarrollo')[0]
        team1.description = 'Equipo principal de desarrollo'
        team1.members.add(user)
        team1.save()

        team2 = Team.objects.get_or_create(name='Diseño UX')[0]
        team2.description = 'Equipo de diseño y experiencia de usuario'
        team2.save()

        project1 = Project.objects.get_or_create(
            name='Sistema de Gestión de Proyectos',
            owner=user,
            defaults={
                'description': 'Desarrollo de un sistema completo para gestionar proyectos, tareas y documentación con Django.',
                'status': 'in_progress',
                'deadline': date.today() + timedelta(days=30),
                'team': team1
            }
        )[0]

        project2 = Project.objects.get_or_create(
            name='Aplicación Móvil',
            owner=user,
            defaults={
                'description': 'Desarrollo de aplicación móvil para iOS y Android con React Native.',
                'status': 'planning',
                'deadline': date.today() + timedelta(days=60),
                'team': team2
            }
        )[0]

        project3 = Project.objects.get_or_create(
            name='Rediseño Website Corporativo',
            owner=user,
            defaults={
                'description': 'Rediseño completo del sitio web corporativo con enfoque en conversión.',
                'status': 'completed',
                'deadline': date.today() - timedelta(days=5),
                'team': team2
            }
        )[0]

        project4 = Project.objects.get_or_create(
            name='Implementación CRM',
            owner=user,
            defaults={
                'description': 'Implementación y personalización de sistema CRM para el equipo de ventas.',
                'status': 'on_hold',
                'deadline': date.today() + timedelta(days=45),
                'team': team1
            }
        )[0]

        Task.objects.get_or_create(
            title='Configurar entorno de desarrollo',
            project=project1,
            defaults={
                'description': 'Instalar Django, DRF y dependencias necesarias',
                'status': 'done',
                'priority': 'high',
                'assigned_to': user,
                'due_date': date.today() - timedelta(days=10)
            }
        )

        Task.objects.get_or_create(
            title='Crear modelos de base de datos',
            project=project1,
            defaults={
                'description': 'Diseñar e implementar modelos User, Project, Task, Comment, Team',
                'status': 'done',
                'priority': 'high',
                'assigned_to': user,
                'due_date': date.today() - timedelta(days=8)
            }
        )

        Task.objects.get_or_create(
            title='Desarrollar API REST',
            project=project1,
            defaults={
                'description': 'Crear endpoints para proyectos, tareas y documentos',
                'status': 'in_progress',
                'priority': 'high',
                'assigned_to': user,
                'due_date': date.today() + timedelta(days=5)
            }
        )

        Task.objects.get_or_create(
            title='Implementar sistema de archivos',
            project=project1,
            defaults={
                'description': 'Permitir subir PDFs, imágenes, documentos Word y Excel',
                'status': 'todo',
                'priority': 'medium',
                'due_date': date.today() + timedelta(days=10)
            }
        )

        Task.objects.get_or_create(
            title='Crear dashboard con estadísticas',
            project=project1,
            defaults={
                'description': 'Mostrar gráficos y métricas del proyecto',
                'status': 'todo',
                'priority': 'medium',
                'due_date': date.today() + timedelta(days=15)
            }
        )

        Task.objects.get_or_create(
            title='Diseñar prototipos',
            project=project2,
            defaults={
                'description': 'Crear wireframes y prototipos de alta fidelidad',
                'status': 'in_progress',
                'priority': 'high',
                'assigned_to': user,
                'due_date': date.today() + timedelta(days=7)
            }
        )

        Task.objects.get_or_create(
            title='Investigar tecnologías',
            project=project2,
            defaults={
                'description': 'Evaluar React Native vs Flutter vs Ionic',
                'status': 'done',
                'priority': 'medium',
                'due_date': date.today() - timedelta(days=3)
            }
        )

        Task.objects.get_or_create(
            title='Reunión con stakeholders',
            project=project2,
            defaults={
                'description': 'Definir requisitos y expectativas del cliente',
                'status': 'todo',
                'priority': 'urgent',
                'due_date': date.today() + timedelta(days=2)
            }
        )

        Task.objects.get_or_create(
            title='Diseñar layout principal',
            project=project3,
            defaults={
                'description': 'Crear estructura y navegación del sitio',
                'status': 'done',
                'priority': 'high',
                'assigned_to': user,
                'due_date': date.today() - timedelta(days=20)
            }
        )

        Task.objects.get_or_create(
            title='Desarrollar páginas interiores',
            project=project3,
            defaults={
                'description': 'Implementar todas las páginas del sitio',
                'status': 'done',
                'priority': 'high',
                'due_date': date.today() - timedelta(days=10)
            }
        )

        Task.objects.get_or_create(
            title='Optimización SEO',
            project=project3,
            defaults={
                'description': 'Mejorar posicionamiento en buscadores',
                'status': 'done',
                'priority': 'medium',
                'due_date': date.today() - timedelta(days=5)
            }
        )

        Task.objects.get_or_create(
            title='Evaluar opciones CRM',
            project=project4,
            defaults={
                'description': 'Comparar Salesforce, HubSpot y Pipedrive',
                'status': 'done',
                'priority': 'high',
                'assigned_to': user,
                'due_date': date.today() - timedelta(days=15)
            }
        )

        Task.objects.get_or_create(
            title='Capacitación del equipo',
            project=project4,
            defaults={
                'description': 'Preparar materiales y entrenar usuarios',
                'status': 'todo',
                'priority': 'medium',
                'due_date': date.today() + timedelta(days=30)
            }
        )

        self.stdout.write(self.style.SUCCESS('Datos de ejemplo creados exitosamente!'))
        self.stdout.write('  - Usuario: demo / demo123')
        self.stdout.write('  - Proyectos: %d' % Project.objects.count())
        self.stdout.write('  - Tareas: %d' % Task.objects.count())
        self.stdout.write('  - Equipos: %d\n' % Team.objects.count())
