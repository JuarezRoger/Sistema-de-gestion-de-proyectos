from io import BytesIO
from django.http import HttpResponse
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from django.contrib.auth.decorators import login_required
from projects.models import Project, Task
from datetime import datetime
from django.shortcuts import render

@login_required
def reports(request):
    projects = Project.objects.filter(owner=request.user)
    tasks = Task.objects.filter(project__owner=request.user)

    total_tasks = tasks.count()
    completed_tasks = tasks.filter(status='done').count()

    project_status_counts = {
        'planning': projects.filter(status='planning').count(),
        'in_progress': projects.filter(status='in_progress').count(),
        'completed': projects.filter(status='completed').count(),
        'on_hold': projects.filter(status='on_hold').count(),
    }

    task_by_status = {
        'todo': tasks.filter(status='todo').count(),
        'in_progress': tasks.filter(status='in_progress').count(),
        'review': tasks.filter(status='review').count(),
        'done': tasks.filter(status='done').count(),
    }

    return render(request, 'projects/reports.html', {
        'project_status_counts': project_status_counts,
        'task_by_status': task_by_status,
        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
    })

@login_required
def download_report_pdf(request):
    projects = Project.objects.filter(owner=request.user)
    tasks = Task.objects.filter(project__owner=request.user)

    start_date_str = request.GET.get('start_date')
    end_date_str = request.GET.get('end_date')

    if start_date_str:
        try:
            start_date = datetime.strptime(start_date_str, '%Y-%m-%d')
            projects = projects.filter(created_at__gte=start_date)
            tasks = tasks.filter(created_at__gte=start_date)
        except ValueError:
            pass
    if end_date_str:
        try:
            end_date = datetime.strptime(end_date_str, '%Y-%m-%d')
            projects = projects.filter(created_at__lte=end_date)
            tasks = tasks.filter(created_at__lte=end_date)
        except ValueError:
            pass

    # Contar estados
    project_status_counts = {
        'Planning': projects.filter(status='planning').count(),
        'In Progress': projects.filter(status='in_progress').count(),
        'Completed': projects.filter(status='completed').count(),
        'On Hold': projects.filter(status='on_hold').count(),
    }

    task_by_status = {
        'To Do': tasks.filter(status='todo').count(),
        'In Progress': tasks.filter(status='in_progress').count(),
        'Review': tasks.filter(status='review').count(),
        'Done': tasks.filter(status='done').count(),
    }

    buffer = BytesIO()
    p = canvas.Canvas(buffer, pagesize=letter)
    width, height = letter
    y = height - 50

    p.setFont('Helvetica-Bold', 16)
    p.drawString(50, y, 'Reporte de Proyectos y Tareas')
    y -= 30

    if start_date_str or end_date_str:
        p.setFont('Helvetica', 10)
        p.drawString(50, y, f'Filtrado por fechas: {start_date_str or ""} - {end_date_str or ""}')
        y -= 20

    p.setFont('Helvetica-Bold', 14)
    p.drawString(50, y, 'Proyectos por Estado')
    y -= 20

    p.setFont('Helvetica', 12)
    for estado, cantidad in project_status_counts.items():
        p.drawString(60, y, f'{estado}: {cantidad}')
        p.rect(150, y - 10, cantidad * 15, 15, fill=1)
        y -= 25

    y -= 10
    p.setFont('Helvetica-Bold', 14)
    p.drawString(50, y, 'Tareas por Estado')
    y -= 20

    p.setFont('Helvetica', 12)
    for estado, cantidad in task_by_status.items():
        p.drawString(60, y, f'{estado}: {cantidad}')
        p.rect(150, y - 10, cantidad * 15, 15, fill=1)
        y -= 25

    p.showPage()
    p.save()

    pdf = buffer.getvalue()
    buffer.close()

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="reporte_proyectos.pdf"'
    response.write(pdf)
    return response

    projects = Project.objects.filter(owner=request.user)
    tasks = Task.objects.filter(project__owner=request.user)
    
    start_date_str = request.GET.get('start_date')
    end_date_str = request.GET.get('end_date')
    
    from datetime import datetime
    if start_date_str:
        try:
            start_date = datetime.strptime(start_date_str, '%Y-%m-%d')
            projects = projects.filter(created_at__gte=start_date)
            tasks = tasks.filter(created_at__gte=start_date)
        except ValueError:
            pass
    if end_date_str:
        try:
            end_date = datetime.strptime(end_date_str, '%Y-%m-%d')
            projects = projects.filter(created_at__lte=end_date)
            tasks = tasks.filter(created_at__lte=end_date)
        except ValueError:
            pass

    # Preparar datos para gráficos
    project_status_counts = {
        'Planning': projects.filter(status='planning').count(),
        'In Progress': projects.filter(status='in_progress').count(),
        'Completed': projects.filter(status='completed').count(),
        'On Hold': projects.filter(status='on_hold').count(),
    }

    task_by_status = {
        'To Do': tasks.filter(status='todo').count(),
        'In Progress': tasks.filter(status='in_progress').count(),
        'Review': tasks.filter(status='review').count(),
        'Done': tasks.filter(status='done').count(),
    }

    # Renderizar plantilla HTML para pdf
    html_string = render_to_string('projects/report_pdf_template.html', {
        'project_status_counts': project_status_counts,
        'task_by_status': task_by_status,
        'start_date': start_date_str,
        'end_date': end_date_str,
    })

    # Generar pdf
    pdf_file = weasyprint.HTML(string=html_string).write_pdf()

    response = HttpResponse(pdf_file, content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="reporte_proyectos.pdf"'
    return response
