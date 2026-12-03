from django.shortcuts import get_object_or_404, redirect, render
from .models import Task


# Create your views here.
def home(request):
    tasks = Task.objects.all().order_by('-created_at')
    return render(request, 'tasks/home.html', {'tasks': tasks})


def add_task(request):
    if request.method == 'POST':
        title = (request.POST.get('title') or '').strip()
        description = (request.POST.get('description') or '').strip()
        if title:
            Task.objects.create(title=title, description=description)
    return redirect('home')


def edit_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    if request.method == 'POST':
        title = (request.POST.get('title') or '').strip()
        description = (request.POST.get('description') or '').strip()
        if title:
            task.title = title
            task.description = description
            task.save()
        return redirect('home')
    return render(request, 'tasks/edit_task.html', {'task': task})


def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    if request.method == 'POST':
        task.delete()
    return redirect('home')


def complete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    if request.method == 'POST':
        task.completed = not task.completed
        task.save()
    return redirect('home')