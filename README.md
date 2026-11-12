# Sistema de Gestión de Proyectos

> *Django web app for team project management: projects, tasks, documents, members and PDF reports.*

Aplicación web para que un equipo gestione sus proyectos: crear proyectos, asignar tareas con prioridad y estado, subir documentos, administrar miembros y generar reportes en PDF.

## Funcionalidades

- **Dashboard** con el resumen de proyectos y tareas, con gráficos en Chart.js.
- **Proyectos**: crear, editar y eliminar; estados (planificación, en progreso, completado, en pausa) y miembros.
- **Tareas**: asignación a usuarios, prioridades (baja a urgente), estados tipo kanban (por hacer, en progreso, revisión, hecho) y comentarios.
- **Documentos** por proyecto: subida, descarga y eliminación.
- **Reportes** exportables a PDF (ReportLab).
- Autenticación de usuarios, modo oscuro y una página preparada para un agente de IA.

## Tecnologías

Python · Django · Django REST Framework · Django Channels · Celery · ReportLab · SQLite · Chart.js

## Modelo de datos

`Team` ↔ `User` · `Project` (dueño, equipo, miembros) → `Task` (asignado, prioridad, estado) → `Comment` · `Project` → `Document`

## Cómo ejecutarlo

```bash
git clone https://github.com/JuarezRoger/Sistema-de-gestion-de-proyectos.git
cd Sistema-de-gestion-de-proyectos
python -m venv venv
venv\Scripts\activate            # Linux/macOS: source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python crear_usuario_demo.py     # usuario: usuario_demo / contraseña: demo1234
python crear_datos_prueba.py     # proyectos y tareas de ejemplo
python manage.py runserver
```

Luego abre http://127.0.0.1:8000/ e inicia sesión con el usuario demo.

En producción, define la variable de entorno `DJANGO_SECRET_KEY`.

## Autor

**Roger de Jesús Juárez Mejía**: [LinkedIn](https://www.linkedin.com/in/roger-juárez-8a3370236)
