import os
from io import BytesIO
from django.http import HttpResponse, FileResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from datetime import datetime

from projects.models import Project, Task, Document, Comment
from projects.forms import ProjectForm, TaskForm, DocumentForm


# ── Dashboard ──────────────────────────────────────────────────────────────────

@login_required
def dashboard(request):
    projects = Project.objects.filter(owner=request.user)
    tasks = Task.objects.filter(project__owner=request.user)

    context = {
        'total_projects': projects.count(),
        'completed_projects': projects.filter(status='completed').count(),
        'in_progress_projects': projects.filter(status='in_progress').count(),
        'pending_tasks': tasks.exclude(status='done').count(),
        'recent_projects': projects.order_by('-created_at')[:5],
        'recent_tasks': tasks.order_by('-created_at')[:5],
    }
    return render(request, 'projects/dashboard.html', context)


# ── Projects ───────────────────────────────────────────────────────────────────

@login_required
def project_list(request):
    projects = Project.objects.filter(owner=request.user).order_by('-created_at')
    return render(request, 'projects/project_list.html', {'projects': projects})


@login_required
def project_create(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST)
        if form.is_valid():
            project = form.save(commit=False)
            project.owner = request.user
            project.save()
            form.save_m2m()
            messages.success(request, 'Proyecto creado correctamente.')
            return redirect('project_detail', project_id=project.id)
    else:
        form = ProjectForm()
    return render(request, 'projects/project_form.html', {'form': form, 'action': 'Crear'})


@login_required
def project_detail(request, project_id):
    project = get_object_or_404(Project, id=project_id, owner=request.user)
    tasks = project.tasks.all().order_by('-created_at')
    documents = project.documents.all().order_by('-created_at')

    total_tasks = tasks.count()
    completed_tasks = tasks.filter(status='done').count()
    progress = round((completed_tasks / total_tasks) * 100) if total_tasks > 0 else 0

    context = {
        'project': project,
        'tasks': tasks,
        'documents': documents,
        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'progress': progress,
    }
    return render(request, 'projects/project_detail.html', context)


@login_required
def project_edit(request, project_id):
    project = get_object_or_404(Project, id=project_id, owner=request.user)
    if request.method == 'POST':
        form = ProjectForm(request.POST, instance=project)
        if form.is_valid():
            form.save()
            messages.success(request, 'Proyecto actualizado correctamente.')
            return redirect('project_detail', project_id=project.id)
    else:
        form = ProjectForm(instance=project)
    return render(request, 'projects/project_form.html', {'form': form, 'action': 'Editar', 'project': project})


@login_required
def project_delete(request, project_id):
    project = get_object_or_404(Project, id=project_id, owner=request.user)
    if request.method == 'POST':
        project.delete()
        messages.success(request, 'Proyecto eliminado correctamente.')
        return redirect('project_list')
    return render(request, 'projects/project_confirm_delete.html', {'project': project})


@login_required
def project_members(request, project_id):
    project = get_object_or_404(Project, id=project_id, owner=request.user)

    if request.method == 'POST':
        user_id = request.POST.get('user_id')
        action = request.POST.get('action')
        user = get_object_or_404(User, id=user_id)

        if action == 'add':
            project.members.add(user)
            messages.success(request, f'{user.username} agregado al proyecto.')
        elif action == 'remove':
            project.members.remove(user)
            Task.objects.filter(project=project, assigned_to=user).update(assigned_to=None)
            messages.success(request, f'{user.username} eliminado del proyecto.')
        return redirect('project_members', project_id=project.id)

    current_member_ids = list(project.members.values_list('id', flat=True))
    current_member_ids.append(project.owner.id)
    all_users = User.objects.exclude(id__in=current_member_ids).order_by('username')

    return render(request, 'projects/project_members.html', {
        'project': project,
        'all_users': all_users,
    })


# ── Tasks ──────────────────────────────────────────────────────────────────────

@login_required
def all_tasks(request):
    tasks = Task.objects.filter(project__owner=request.user).order_by('-created_at')
    return render(request, 'projects/all_tasks.html', {'tasks': tasks})


@login_required
def task_create(request, project_id):
    project = get_object_or_404(Project, id=project_id, owner=request.user)
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.project = project
            task.save()
            messages.success(request, 'Tarea creada correctamente.')
            return redirect('project_detail', project_id=project.id)
    else:
        form = TaskForm()
    return render(request, 'projects/task_form.html', {'form': form, 'project': project, 'action': 'Crear'})


@login_required
def task_detail(request, task_id):
    task = get_object_or_404(Task, id=task_id, project__owner=request.user)
    return render(request, 'projects/task_detail.html', {'task': task})


@login_required
def task_edit(request, task_id):
    task = get_object_or_404(Task, id=task_id, project__owner=request.user)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.success(request, 'Tarea actualizada correctamente.')
            return redirect('task_detail', task_id=task.id)
    else:
        form = TaskForm(instance=task)
    return render(request, 'projects/task_form.html', {'form': form, 'project': task.project, 'action': 'Editar'})


@login_required
def task_delete(request, task_id):
    task = get_object_or_404(Task, id=task_id, project__owner=request.user)
    project_id = task.project.id
    if request.method == 'POST':
        task.delete()
        messages.success(request, 'Tarea eliminada correctamente.')
        return redirect('project_detail', project_id=project_id)
    return render(request, 'projects/task_confirm_delete.html', {'task': task})


@login_required
def task_assign(request, task_id):
    task = get_object_or_404(Task, id=task_id, project__owner=request.user)
    if request.method == 'POST':
        user_id = request.POST.get('user_id')
        if user_id:
            task.assigned_to = get_object_or_404(User, id=user_id)
        else:
            task.assigned_to = None
        task.save()
        messages.success(request, 'Tarea asignada correctamente.')
        return redirect('task_detail', task_id=task.id)

    members = list(task.project.members.all())
    if task.project.owner not in members:
        members.insert(0, task.project.owner)

    return render(request, 'projects/task_assign.html', {'task': task, 'members': members})


@login_required
def task_toggle_complete(request, task_id):
    if request.method == 'POST':
        task = get_object_or_404(Task, id=task_id, project__owner=request.user)
        task.status = 'todo' if task.status == 'done' else 'done'
        task.save()
    return redirect(request.META.get('HTTP_REFERER', 'dashboard'))


# ── Documents ──────────────────────────────────────────────────────────────────

@login_required
def document_list(request, project_id):
    project = get_object_or_404(Project, id=project_id, owner=request.user)
    documents = project.documents.all().order_by('-created_at')
    return render(request, 'projects/document_list.html', {'project': project, 'documents': documents})


@login_required
def document_create(request, project_id):
    project = get_object_or_404(Project, id=project_id, owner=request.user)
    if request.method == 'POST':
        form = DocumentForm(request.POST, request.FILES)
        if form.is_valid():
            doc = form.save(commit=False)
            doc.project = project
            doc.uploaded_by = request.user
            doc.save()
            messages.success(request, 'Documento subido correctamente.')
            return redirect('project_detail', project_id=project.id)
    else:
        form = DocumentForm()
    return render(request, 'projects/document_form.html', {'form': form, 'project': project})


@login_required
def document_download(request, document_id):
    doc = get_object_or_404(Document, id=document_id, project__owner=request.user)
    file_path = doc.file.path
    response = FileResponse(open(file_path, 'rb'))
    response['Content-Disposition'] = f'attachment; filename="{os.path.basename(file_path)}"'
    return response


@login_required
def document_delete(request, document_id):
    doc = get_object_or_404(Document, id=document_id, project__owner=request.user)
    project_id = doc.project.id
    if request.method == 'POST':
        doc.file.delete(save=False)
        doc.delete()
        messages.success(request, 'Documento eliminado correctamente.')
        return redirect('project_detail', project_id=project_id)
    return render(request, 'projects/document_confirm_delete.html', {'document': doc})


# ── AI Agent ───────────────────────────────────────────────────────────────────

@login_required
def ai_agent(request):
    response = None
    if request.method == 'POST':
        response = 'El agente IA aún no está configurado. Por favor, añade una OPENAI_API_KEY válida en el archivo .env.'
    return render(request, 'ai_agent.html', {'response': response})


# ── Reports ────────────────────────────────────────────────────────────────────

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
