from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
import json

from .models import Task


# ── Auth Views ────────────────────────────────────────────────────────────────

def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    error = None
    if request.method == 'POST':
        user = authenticate(
            request,
            username=request.POST.get('username'),
            password=request.POST.get('password'),
        )
        if user:
            login(request, user)
            return redirect('dashboard')
        error = 'Invalid username or password.'
    return render(request, 'tasks/login.html', {'error': error})


def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    error = None
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email    = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        confirm  = request.POST.get('confirm_password', '')

        if User.objects.filter(username=username).exists():
            error = 'Username already taken.'
        elif len(password) < 6:
            error = 'Password must be at least 6 characters.'
        elif password != confirm:
            error = 'Passwords do not match.'
        else:
            user = User.objects.create_user(username=username, email=email, password=password)
            login(request, user)
            return redirect('dashboard')
    return render(request, 'tasks/register.html', {'error': error})


def logout_view(request):
    logout(request)
    return redirect('login')


# ── Dashboard ─────────────────────────────────────────────────────────────────

@login_required
def dashboard(request):
    tasks = Task.objects.filter(user=request.user)
    stats = {
        'total':       tasks.count(),
        'todo':        tasks.filter(status='todo').count(),
        'in_progress': tasks.filter(status='in_progress').count(),
        'done':        tasks.filter(status='done').count(),
        'high':        tasks.filter(priority='high').count(),
    }
    filter_status   = request.GET.get('status', '')
    filter_priority = request.GET.get('priority', '')
    if filter_status:
        tasks = tasks.filter(status=filter_status)
    if filter_priority:
        tasks = tasks.filter(priority=filter_priority)

    return render(request, 'tasks/dashboard.html', {
        'tasks':            tasks,
        'stats':            stats,
        'filter_status':    filter_status,
        'filter_priority':  filter_priority,
    })


# ── Task CRUD ─────────────────────────────────────────────────────────────────

@login_required
def task_create(request):
    if request.method == 'POST':
        Task.objects.create(
            user        = request.user,
            title       = request.POST.get('title', '').strip(),
            description = request.POST.get('description', '').strip(),
            priority    = request.POST.get('priority', 'medium'),
            status      = request.POST.get('status', 'todo'),
            due_date    = request.POST.get('due_date') or None,
        )
        return redirect('dashboard')
    return redirect('dashboard')


@login_required
def task_update_status(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        data = json.loads(request.body)
        task.status = data.get('status', task.status)
        task.save()
        return JsonResponse({'ok': True, 'status': task.status})
    return JsonResponse({'ok': False}, status=400)


@login_required
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        task.delete()
        return redirect('dashboard')
    return redirect('dashboard')


@login_required
def task_edit(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        task.title       = request.POST.get('title', task.title).strip()
        task.description = request.POST.get('description', '').strip()
        task.priority    = request.POST.get('priority', task.priority)
        task.status      = request.POST.get('status', task.status)
        task.due_date    = request.POST.get('due_date') or None
        task.save()
        return redirect('dashboard')
    return render(request, 'tasks/edit_task.html', {'task': task})
