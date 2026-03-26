from django.contrib.auth.models import User
from projects.models import Project, Task

# Crear usuario prueba
usuario, creado = User.objects.get_or_create(username='testuser')
if creado:
    usuario.set_password('testpassword')
    usuario.save()

# Crear proyectos
proyecto1, _ = Project.objects.get_or_create(name='Proyecto Alpha', owner=usuario)
proyecto2, _ = Project.objects.get_or_create(name='Proyecto Beta', owner=usuario)

# Crear tareas
Task.objects.get_or_create(project=proyecto1, title='Tarea 1', status='todo')
Task.objects.get_or_create(project=proyecto1, title='Tarea 2', status='done')
Task.objects.get_or_create(project=proyecto2, title='Tarea 3', status='todo')

print('Datos iniciales de prueba creados con usuario testuser (contraseña: testpassword)')
