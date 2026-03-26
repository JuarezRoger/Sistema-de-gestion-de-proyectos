from django.contrib.auth.models import User
from projects.models import Project, Task

# Crear usuario demo
usuario, creado = User.objects.get_or_create(username='usuario_demo')
if creado:
    usuario.set_password('demo1234')
    usuario.save()

# Crear proyectos para demo
proyecto1, _ = Project.objects.get_or_create(name='Proyecto Demo 1', owner=usuario, defaults={'status': 'in_progress'})
proyecto2, _ = Project.objects.get_or_create(name='Proyecto Demo 2', owner=usuario, defaults={'status': 'planning'})

# Crear tareas para demo
Task.objects.get_or_create(project=proyecto1, title='Tarea 1', status='todo', defaults={'priority': 'medium'})
Task.objects.get_or_create(project=proyecto1, title='Tarea 2', status='done', defaults={'priority': 'high'})
Task.objects.get_or_create(project=proyecto2, title='Tarea 3', status='todo', defaults={'priority': 'low'})
Task.objects.get_or_create(project=proyecto2, title='Tarea 4', status='in_progress', defaults={'priority': 'urgent'})
Task.objects.get_or_create(project=proyecto2, title='Tarea 5', status='done', defaults={'priority': 'high'})

print('Usuario demo creado: usuario_demo / demo1234 con proyectos y tareas.')
