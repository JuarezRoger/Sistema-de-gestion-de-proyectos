from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse, FileResponse, HttpResponseNotFound
from django.conf import settings
import os
from .models import Project, Task, Team, Document
from .forms import ProjectForm, TaskForm, DocumentForm

import openai
import os

@login_required
# Vista para la página del agente IA
def ai_agent(request):
    response_text = ""
    if request.method == "POST":
        question = request.POST.get("question")
        if question:
            # Construir prompt incluyendo resúmenes simples de proyectos y tareas
            projects = Project.objects.filter(owner=request.user)
            tasks = Task.objects.filter(project__owner=request.user)
            project_summary = ", ".join([p.name for p in projects]) or "sin proyectos"
            task_summary = ", ".join([t.title for t in tasks]) or "sin tareas"
            prompt = (
                f"Eres un asistente inteligente que ayuda con los proyectos y tareas. "
                f"El usuario tiene estos proyectos: {project_summary}. "
                f"Y estas tareas: {task_summary}. "
                f"Responde la pregunta: {question}"
            )
            openai.api_key = os.getenv('OPENAI_API_KEY')
            try:
                completion = openai.ChatCompletion.create(
                    model="gpt-4",
                    messages=[{"role": "user", "content": prompt}],
                    max_tokens=512,
                    temperature=0.7
                )
                response_text = completion.choices[0].message.content
            except Exception as e:
                response_text = f"Error consultando la API de OpenAI: {str(e)}"
    return render(request, "ai_agent.html", {"response": response_text})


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
            messages.success(request, 'Proyecto creado exitosamente.')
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
    progress = round((completed_tasks / total_tasks * 100) if total_tasks > 0 else 0)
    return render(request, 'projects/project_detail.html', {
        'project': project, 
        'tasks': tasks,
        'documents': documents,
        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'progress': progress
    })


@login_required
def project_edit(request, project_id):
    project = get_object_or_404(Project, id=project_id, owner=request.user)
    if request.method == 'POST':
        form = ProjectForm(request.POST, instance=project)
        if form.is_valid():
            form.save()
            messages.success(request, 'Proyecto actualizado exitosamente.')
            return redirect('project_detail', project_id=project.id)
    else:
        form = ProjectForm(instance=project)
    return render(request, 'projects/project_form.html', {'form': form, 'action': 'Editar'})


@login_required
def project_delete(request, project_id):
    project = get_object_or_404(Project, id=project_id, owner=request.user)
    if request.method == 'POST':
        project.delete()
        messages.success(request, 'Proyecto eliminado exitosamente.')
        return redirect('project_list')
    return render(request, 'projects/project_confirm_delete.html', {'project': project})


@login_required
def task_detail(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    return render(request, 'projects/task_detail.html', {'task': task})


@login_required
def task_create(request, project_id):
    project = get_object_or_404(Project, id=project_id, owner=request.user)
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.project = project
            task.save()
            messages.success(request, 'Tarea creada exitosamente.')
            return redirect('project_detail', project_id=project.id)
    else:
        form = TaskForm()
    return render(request, 'projects/task_form.html', {'form': form, 'action': 'Crear', 'project': project})


@login_required
def task_edit(request, task_id):
    task = get_object_or_404(Task, id=task_id, project__owner=request.user)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.success(request, 'Tarea actualizada exitosamente.')
            return redirect('task_detail', task_id=task.id)
    else:
        form = TaskForm(instance=task)
    return render(request, 'projects/task_form.html', {'form': form, 'action': 'Editar', 'project': task.project})


@login_required
def task_delete(request, task_id):
    task = get_object_or_404(Task, id=task_id, project__owner=request.user)
    project_id = task.project.id
    if request.method == 'POST':
        task.delete()
        messages.success(request, 'Tarea eliminada exitosamente.')
        return redirect('project_detail', project_id=project_id)
    return render(request, 'projects/task_confirm_delete.html', {'task': task})


@login_required
def task_assign(request, task_id):
    task = get_object_or_404(Task, id=task_id, project__owner=request.user)
    project = task.project
    members = project.members.all()
    if request.method == 'POST':
        user_id = request.POST.get('assigned_to')
        if user_id:
            from django.contrib.auth.models import User
            user = get_object_or_404(User, id=user_id)
            if user in members or user == project.owner:
                task.assigned_to = user
                task.save()
                messages.success(request, f'Tarea asignada a {user.username}.')
            else:
                messages.error(request, 'El usuario no es miembro del proyecto.')
        return redirect('task_detail', task_id=task.id)
    return render(request, 'projects/task_assign.html', {'task': task, 'members': members})


@login_required
def project_members(request, project_id):
    project = get_object_or_404(Project, id=project_id, owner=request.user)
    from django.contrib.auth.models import User
    all_users = User.objects.exclude(id=project.owner.id).order_by('username')
    if request.method == 'POST':
        user_id = request.POST.get('user_id')
        action = request.POST.get('action')
        if user_id:
            user = get_object_or_404(User, id=user_id)
            if action == 'add':
                project.members.add(user)
                messages.success(request, f'{user.username} agregado al proyecto.')
            elif action == 'remove':
                project.members.remove(user)
                project.tasks.filter(assigned_to=user).update(assigned_to=None)
                messages.success(request, f'{user.username} eliminado del proyecto.')
        return redirect('project_members', project_id=project.id)
    return render(request, 'projects/project_members.html', {'project': project, 'all_users': all_users})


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
            document = form.save(commit=False)
            document.project = project
            document.uploaded_by = request.user
            document.save()
            messages.success(request, 'Documento subido exitosamente.')
            return redirect('document_list', project_id=project.id)
    else:
        form = DocumentForm()
    return render(request, 'projects/document_form.html', {'form': form, 'project': project})


@login_required
def document_delete(request, document_id):
    document = get_object_or_404(Document, id=document_id, project__owner=request.user)
    project_id = document.project.id
    if request.method == 'POST':
        if document.file:
            try:
                os.remove(document.file.path)
            except:
                pass
        document.delete()
        messages.success(request, 'Documento eliminado exitosamente.')
        return redirect('document_list', project_id=project_id)
    return render(request, 'projects/document_confirm_delete.html', {'document': document})


@login_required
def document_download(request, document_id):
    document = get_object_or_404(Document, id=document_id, project__owner=request.user)
    if not document.file:
        return HttpResponseNotFound('Archivo no encontrado')
    return FileResponse(document.file.open(), as_attachment=True, filename=document.file.name.split('/')[-1])


@login_required
def dashboard(request):
    projects = Project.objects.filter(owner=request.user)
    total_projects = projects.count()
    completed_projects = projects.filter(status='completed').count()
    in_progress_projects = projects.filter(status='in_progress').count()
    
    tasks = Task.objects.filter(project__owner=request.user)
    total_tasks = tasks.count()
    pending_tasks = tasks.filter(status='todo').count()
    completed_tasks = tasks.filter(status='done').count()
    
    recent_projects = projects.order_by('-created_at')[:5]
    recent_tasks = tasks.order_by('-created_at')[:5]
    
    return render(request, 'projects/dashboard.html', {
        'total_projects': total_projects,
        'completed_projects': completed_projects,
        'in_progress_projects': in_progress_projects,
        'total_tasks': total_tasks,
        'pending_tasks': pending_tasks,
        'completed_tasks': completed_tasks,
        'recent_projects': recent_projects,
        'recent_tasks': recent_tasks,
    })


@login_required
def all_tasks(request):
    tasks = Task.objects.filter(project__owner=request.user).order_by('-created_at')
    return render(request, 'projects/all_tasks.html', {'tasks': tasks})


@login_required
def task_toggle_complete(request, task_id):
    task = get_object_or_404(Task, id=task_id, project__owner=request.user)
    if request.method == 'POST':
        if task.status == 'done':
            task.status = 'todo'
            messages.success(request, 'Tarea marcada como pendiente.')
        else:
            task.status = 'done'
            messages.success(request, '¡Tarea completada!')
        task.save()
    return redirect('project_detail', project_id=task.project.id)


@login_required
def reports(request):
    projects = Project.objects.filter(owner=request.user)
    tasks = Task.objects.filter(project__owner=request.user)
    
    total_tasks = tasks.count()
    completed_tasks = tasks.filter(status='done').count()
    progress_percentage = round((completed_tasks / total_tasks * 100) if total_tasks > 0 else 0)
    
    project_stats = []
    for project in projects:
        total = project.tasks.count()
        done = project.tasks.filter(status='done').count()
        percentage = round((done / total * 100) if total > 0 else 0)
        project_stats.append({
            'name': project.name,
            'total': total,
            'done': done,
            'percentage': percentage
        })
    
    task_by_status = {
        'todo': tasks.filter(status='todo').count(),
        'in_progress': tasks.filter(status='in_progress').count(),
        'review': tasks.filter(status='review').count(),
        'done': tasks.filter(status='done').count(),
    }
    
    task_by_priority = {
        'low': tasks.filter(priority='low').count(),
        'medium': tasks.filter(priority='medium').count(),
        'high': tasks.filter(priority='high').count(),
        'urgent': tasks.filter(priority='urgent').count(),
    }
    
    project_status_counts = {
        'planning': projects.filter(status='planning').count(),
        'in_progress': projects.filter(status='in_progress').count(),
        'completed': projects.filter(status='completed').count(),
        'on_hold': projects.filter(status='on_hold').count(),
    }
    
    return render(request, 'projects/reports.html', {
        'total_projects': projects.count(),
        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'progress_percentage': progress_percentage,
        'project_stats': project_stats,
        'task_by_status': task_by_status,
        'task_by_priority': task_by_priority,
        'project_status_counts': project_status_counts,
    })
