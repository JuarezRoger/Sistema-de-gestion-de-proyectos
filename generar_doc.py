from docx import Document

doc = Document()

doc.add_heading('Documentación del Proyecto Sistema de Gestión', level=1)

doc.add_heading('1. Descripción General', level=2)
doc.add_paragraph('Este proyecto es una aplicación web construida con Django 6.0.3 para la gestión de proyectos, tareas, documentos y equipos. Permite a los usuarios crear y administrar proyectos, asignar tareas, subir documentos asociados, y colaborar en equipos.')

doc.add_heading('2. Configuración del Proyecto', level=2)
doc.add_paragraph(
'- Framework: Django 6.0.3\n- Base de Datos: SQLite3 (archivo db.sqlite3)\n- Autenticación: Sistema estándar de Django con rutas para login/logout\n- Archivos estáticos en static/\n- Archivos de usuario/media en media/\n- Uso de Django REST Framework para API con permisos abiertos\n- Soporte ASGI y Channels para websockets con backend en memoria'
)

doc.add_heading('3. Modelos Principales', level=2)
doc.add_heading('Team (Equipo)', level=3)
doc.add_paragraph('- Nombre\n- Descripción\n- Miembros (usuarios)\n- Fecha de creación')

doc.add_heading('Project (Proyecto)', level=3)
doc.add_paragraph('- Nombre\n- Descripción\n- Propietario (usuario)\n- Equipo asociado (opcional)\n- Miembros\n- Estado (Planning, In Progress, Completed, On Hold)\n- Fechas de creación, actualización y plazo')

doc.add_heading('Task (Tarea)', level=3)
doc.add_paragraph(
'- Título\n- Descripción\n- Proyecto asociado\n- Usuario asignado (opcional)\n- Estado (To Do, In Progress, In Review, Done)\n- Prioridad (Low, Medium, High, Urgent)\n- Fechas de creación, actualización y vencimiento'
)

doc.add_heading('Comment (Comentario)', level=3)
doc.add_paragraph('- Tarea asociada\n- Autor\n- Contenido\n- Fecha de creación')

doc.add_heading('Document (Documento)', level=3)
doc.add_paragraph(
'- Proyecto asociado\n- Título\n- Descripción\n- Archivo (almacenado en documents/{project_id}/)\n- Tipo de archivo (PDF, Imagen, Word, Excel, Otro)\n- Usuario que subió\n- Fecha de subida y tamaño'
)

doc.add_heading('4. Funcionalidades Principales', level=2)
doc.add_heading('Gestión de Proyectos', level=3)
doc.add_paragraph(
'- Crear, editar, eliminar proyectos solo por el propietario\n- Listar proyectos propios ordenados por fecha\n- Estado y progreso basado en tareas completadas'
)

doc.add_heading('Gestión de Tareas', level=3)
doc.add_paragraph(
'- CRUD de tareas vinculadas a proyectos\n- Asignación de tareas a miembros del proyecto\n- Cambio de estado (pendiente, en progreso, completada, revisión)\n- Prioridad definida para cada tarea'
)

doc.add_heading('Gestión de Documentos', level=3)
doc.add_paragraph(
'- Subida, listado, descarga y eliminación\n- Control de acceso según propietario del proyecto'
)

doc.add_heading('Gestión de Miembros', level=3)
doc.add_paragraph(
'- Agregar y eliminar miembros en proyectos\n- Desasignar tareas si un miembro es eliminado'
)

doc.add_heading('Dashboard y Reportes', level=3)
doc.add_paragraph(
'- Resumen de proyectos y tareas\n- Estadísticas por estado y prioridad\n- Visualización rápida de proyectos y tareas recientes'
)

doc.add_heading('5. Rutas Web Importantes', level=2)
doc.add_paragraph(
'- / - Dashboard\n- /accounts/login/ y /accounts/logout/\n- /projects/ - Lista de proyectos\n- /projects/create/ - Crear proyecto\n- /projects/<id>/ - Detalle de proyecto\n- /projects/<id>/edit/ y /projects/<id>/delete/ - Editar y eliminar proyecto\n- /projects/<id>/tasks/create/ y rutas para gestionar tareas\n- /projects/<id>/documents/upload/ y rutas para documentos\n- /projects/<id>/members/ - Gestión de miembros\n- /tasks/ - Todas las tareas\n- /reports/ - Reportes y estadísticas'
)

doc.add_paragraph('\n---\n\nEste documento recoge la estructura, modelo y lógica principal del proyecto para facilitar su comprensión, mantenimiento y futura expansión.')

doc.save('C:/Proyectos web/Sistema_Gestion/Documentacion_Sistema_Gestion.docx')
