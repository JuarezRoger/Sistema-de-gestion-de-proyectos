from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from projects.models import Project, Task, Team
from datetime import date, timedelta


class Command(BaseCommand):
    def create_additional_users(self):
        user_data = [
            {'username': 'ana', 'email': 'ana@example.com', 'first_name': 'Ana', 'last_name': 'Lopez', 'password': 'ana123'},
            {'username': 'juan', 'email': 'juan@example.com', 'first_name': 'Juan', 'last_name': 'Perez', 'password': 'juan123'},
            {'username': 'maria', 'email': 'maria@example.com', 'first_name': 'Maria', 'last_name': 'Gomez', 'password': 'maria123'},
            {'username': 'luis', 'email': 'luis@example.com', 'first_name': 'Luis', 'last_name': 'Martinez', 'password': 'luis123'},
            {'username': 'carla', 'email': 'carla@example.com', 'first_name': 'Carla', 'last_name': 'Diaz', 'password': 'carla123'},
            {'username': 'pablo', 'email': 'pablo@example.com', 'first_name': 'Pablo', 'last_name': 'Santana', 'password': 'pablo123'},
            {'username': 'sofia', 'email': 'sofia@example.com', 'first_name': 'Sofía', 'last_name': 'Fernandez', 'password': 'sofia123'},
            {'username': 'mauro', 'email': 'mauro@example.com', 'first_name': 'Mauro', 'last_name': 'Rossi', 'password': 'mauro123'},
            {'username': 'laura', 'email': 'laura@example.com', 'first_name': 'Laura', 'last_name': 'Vega', 'password': 'laura123'},
            {'username': 'jose', 'email': 'jose@example.com', 'first_name': 'José', 'last_name': 'Ramirez', 'password': 'jose123'},
        ]
        users = []
        for data in user_data:
            user, created = User.objects.get_or_create(username=data['username'], defaults={
                'email': data['email'],
                'first_name': data['first_name'],
                'last_name': data['last_name']
            })
            if created:
                user.set_password(data['password'])
                user.save()
                self.stdout.write(self.style.SUCCESS(f"Usuario creado: {data['username']} / {data['password']}"))
            users.append(user)
        return users

    def create_additional_projects(self, owner, team1, team2, users):
        from datetime import date, timedelta
        projects = []
        extra_projects = [
            {
                'name': 'Integración con API externa',
                'description': 'Integrar el sistema con varias APIs externas',
                'status': 'planning',
                'deadline': date.today() + timedelta(days=40),
                'team': team1
            },
            {
                'name': 'Automatización de informes',
                'description': 'Crear sistema de generación automática de reportes',
                'status': 'in_progress',
                'deadline': date.today() + timedelta(days=20),
                'team': team2
            },
            {
                'name': 'Migración a la nube',
                'description': 'Migrar infraestructura a AWS y GCP',
                'status': 'on_hold',
                'deadline': date.today() + timedelta(days=90),
                'team': team1
            },
            {
                'name': 'Optimización de base de datos',
                'description': 'Mejorar consultas y arquitectura de datos',
                'status': 'in_progress',
                'deadline': date.today() + timedelta(days=25),
                'team': team2
            },
            {
                'name': 'Capacitación de usuarios',
                'description': 'Entrenar usuarios en nuevas funcionalidades',
                'status': 'planning',
                'deadline': date.today() + timedelta(days=10),
                'team': team1
            },
            {
                'name': 'Estrategia de marketing',
                'description': 'Desarrollar estrategias de marketing digital',
                'status': 'in_progress',
                'deadline': date.today() + timedelta(days=50),
                'team': team2
            },
            {
                'name': 'Revisión de código',
                'description': 'Revisar y aprobar pull requests',
                'status': 'todo',
                'deadline': date.today() + timedelta(days=15),
                'team': team1
            },
            {
                'name': 'Gestión de calidad',
                'description': 'Implementar control de calidad y testing',
                'status': 'planning',
                'deadline': date.today() + timedelta(days=35),
                'team': team2
            },
            {
                'name': 'Soporte técnico',
                'description': 'Atender tickets y problemas técnicos',
                'status': 'in_progress',
                'deadline': date.today() + timedelta(days=5),
                'team': team1
            },
            {
                'name': 'Análisis de competencia',
                'description': 'Estudiar ofertas y posicionamiento de competidores',
                'status': 'done',
                'deadline': date.today() + timedelta(days=5),
                'team': team2
            },
            {
                'name': 'Actualización de software',
                'description': 'Actualizar dependencias y librerías',
                'status': 'todo',
                'deadline': date.today() + timedelta(days=40),
                'team': team1
            },
            {
                'name': 'Planificación anual',
                'description': 'Definir metas y objetivos para el año',
                'status': 'planning',
                'deadline': date.today() + timedelta(days=100),
                'team': team2
            },
            {
                'name': 'Auditoría de seguridad',
                'description': 'Realizar auditorías de seguridad internas',
                'status': 'on_hold',
                'deadline': date.today() + timedelta(days=70),
                'team': team1
            },
            {
                'name': 'Desarrollo de chatbot',
                'description': 'Crear un chatbot para atención al cliente',
                'status': 'in_progress',
                'deadline': date.today() + timedelta(days=30),
                'team': team2
            },
            {
                'name': 'Optimización de hosting',
                'description': 'Mejorar desempeño y costos de hosting',
                'status': 'todo',
                'deadline': date.today() + timedelta(days=80),
                'team': team1
            },
            {
                'name': 'Actualización de sitio web',
                'description': 'Agregar nuevas secciones y contenido',
                'status': 'planning',
                'deadline': date.today() + timedelta(days=45),
                'team': team2
            },
            {
                'name': 'Capacitación avanzada',
                'description': 'Cursos avanzados para equipo técnico',
                'status': 'done',
                'deadline': date.today() + timedelta(days=3),
                'team': team1
            },
            {
                'name': 'Integración con CRM',
                'description': 'Conectar el sistema con herramientas de CRM externas',
                'status': 'planning',
                'deadline': date.today() + timedelta(days=60),
                'team': team2
            },
            {
                'name': 'Automatización de backups',
                'description': 'Crear scripts para respaldos automáticos',
                'status': 'in_progress',
                'deadline': date.today() + timedelta(days=20),
                'team': team1
            }
        ]
        for p in extra_projects:
            project = Project.objects.get_or_create(name=p['name'], owner=owner, defaults={
                'description': p['description'],
                'status': p['status'],
                'deadline': p['deadline'],
                'team': p['team']
            })[0]
            projects.append(project)
        return projects

    def create_additional_tasks(self, projects, users):
        from datetime import date, timedelta
        import random
        task_examples = [
            {
                'title': 'Diseñar esquema de base de datos',
                'description': 'Diagramar la estructura y relaciones',
                'status': 'todo',
                'priority': 'high',
                'due_date_offset': 15
            },
            {
                'title': 'Realizar pruebas unitarias',
                'description': 'Escribir y ejecutar tests para funcionalidades',
                'status': 'in_progress',
                'priority': 'medium',
                'due_date_offset': 10
            },
            {
                'title': 'Documentar API',
                'description': 'Crear documentación de endpoints y uso',
                'status': 'todo',
                'priority': 'low',
                'due_date_offset': 30
            },
            {
                'title': 'Refactorizar código',
                'description': 'Mejorar calidad y mantenimiento del código',
                'status': 'in_progress',
                'priority': 'medium',
                'due_date_offset': 20
            },
            {
                'title': 'Implementar nuevas funcionalidades',
                'description': 'Agregar características solicitadas por el cliente',
                'status': 'todo',
                'priority': 'high',
                'due_date_offset': 25
            },
        ]
        for project in projects:
            for task_data in task_examples:
                assigned_to = random.choice(users)
                Task.objects.get_or_create(
                    title=task_data['title'],
                    project=project,
                    defaults={
                        'description': task_data['description'],
                        'status': task_data['status'],
                        'priority': task_data['priority'],
                        'assigned_to': assigned_to,
                        'due_date': date.today() + timedelta(days=task_data['due_date_offset']),
                    }
                )

        for project in projects:
            for task_data in task_examples:
                Task.objects.get_or_create(
                    title=task_data['title'],
                    project=project,
                    defaults={
                        'description': task_data['description'],
                        'status': task_data['status'],
                        'priority': task_data['priority'],
                        'assigned_to': assigned_to,
                        'due_date': date.today() + timedelta(days=task_data['due_date_offset']),
                    }
                )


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

        additional_users = self.create_additional_users()

        extra_projects = self.create_additional_projects(user, team1, team2, additional_users)

        self.create_additional_tasks(extra_projects, additional_users)

        self.stdout.write(self.style.SUCCESS('Datos de ejemplo creados exitosamente!'))
        self.stdout.write('  - Usuario: demo / demo123')
        self.stdout.write('  - Proyectos: %d' % Project.objects.count())
        self.stdout.write('  - Tareas: %d' % Task.objects.count())
        self.stdout.write('  - Equipos: %d\n' % Team.objects.count())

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
