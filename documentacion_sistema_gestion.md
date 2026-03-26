# Documentación del Proyecto Sistema de Gestión

## 1. Descripción General

Este proyecto es una aplicación web construida con Django 6.0.3 para la gestión de proyectos, tareas, documentos y equipos. Permite a los usuarios crear y administrar proyectos, asignar tareas, subir documentos asociados, y colaborar en equipos.

## 2. Configuración del Proyecto

- Framework: Django 6.0.3
- Base de Datos: SQLite3 (archivo db.sqlite3)
- Autenticación: Sistema estándar de Django con rutas para login/logout
- Archivos estáticos en `static/`
- Archivos de usuario/media en `media/`
- Uso de Django REST Framework para API con permisos abiertos
- Soporte ASGI y Channels para websockets con backend en memoria

## 3. Modelos Principales

### Team (Equipo)
- Nombre
- Descripción
- Miembros (usuarios)
- Fecha de creación

### Project (Proyecto)
- Nombre
- Descripción
- Propietario (usuario)
- Equipo asociado (opcional)
- Miembros
- Estado (Planning, In Progress, Completed, On Hold)
- Fechas de creación, actualización y plazo

### Task (Tarea)
- Título
- Descripción
- Proyecto asociado
- Usuario asignado (opcional)
- Estado (To Do, In Progress, In Review, Done)
- Prioridad (Low, Medium, High, Urgent)
- Fechas de creación, actualización y vencimiento

### Comment (Comentario)
- Tarea asociada
- Autor
- Contenido
- Fecha de creación

### Document (Documento)
- Proyecto asociado
- Título
- Descripción
- Archivo (almacenado en `documents/{project_id}/`)
- Tipo de archivo (PDF, Imagen, Word, Excel, Otro)
- Usuario que subió
- Fecha de subida y tamaño

## 4. Funcionalidades Principales

### Gestión de Proyectos
- Crear, editar, eliminar proyectos solo por el propietario
- Listar proyectos propios ordenados por fecha
- Estado y progreso basado en tareas completadas

### Gestión de Tareas
- CRUD de tareas vinculadas a proyectos
- Asignación de tareas a miembros del proyecto
- Cambio de estado (pendiente, en progreso, completada, revisión)
- Prioridad definida para cada tarea

### Gestión de Documentos
- Subida, listado, descarga y eliminación
- Control de acceso según propietario del proyecto

### Gestión de Miembros
- Agregar y eliminar miembros en proyectos
- Desasignar tareas si un miembro es eliminado

### Dashboard y Reportes
- Resumen de proyectos y tareas
- Estadísticas por estado y prioridad
- Visualización rápida de proyectos y tareas recientes

## 5. Rutas Web Importantes

- `/` - Dashboard
- `/accounts/login/` y `/accounts/logout/`
- `/projects/` - Lista de proyectos
- `/projects/create/` - Crear proyecto
- `/projects/<id>/` - Detalle de proyecto
- `/projects/<id>/edit/` y `/projects/<id>/delete/` - Editar y eliminar proyecto
- `/projects/<id>/tasks/create/` y rutas para gestionar tareas
- `/projects/<id>/documents/upload/` y rutas para documentos
- `/projects/<id>/members/` - Gestión de miembros
- `/tasks/` - Todas las tareas
- `/reports/` - Reportes y estadísticas

---

Este documento recoge la estructura, modelo y lógica principal del proyecto para facilitar su comprensión, mantenimiento y futura expansión.
