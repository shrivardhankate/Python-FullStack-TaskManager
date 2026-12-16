
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .models import Task
from django.utils.dateparse import parse_date

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()

    return render(request, 'tasks/register.html', {
        'form': form
    })


@login_required

@login_required
def home(request):

    if request.method == 'POST':

        title = request.POST.get('title', '').strip()
        priority = request.POST.get('priority', 'medium')
        deadline = request.POST.get('deadline', '')

        if priority not in ['low', 'medium', 'high']:
            priority = 'medium'

        try:
            deadline = parse_date(deadline) if deadline else None
        except ValueError:
            deadline = None

        if title and len(title) <= 200:
            Task.objects.create(
                user=request.user,
                title=title,
                priority=priority,
                deadline=deadline
            )

        return redirect('home')

    all_tasks = Task.objects.filter(user=request.user)

    tasks = all_tasks.order_by('-created_at')

    search = request.GET.get('search', '')
    status = request.GET.get('status', 'all')
    priority = request.GET.get('priority', 'all')

    if search:
        tasks = tasks.filter(title__icontains=search)

    if status == 'completed':
        tasks = tasks.filter(completed=True)

    elif status == 'pending':
        tasks = tasks.filter(completed=False)

    if priority in ['low', 'medium', 'high']:
        tasks = tasks.filter(priority=priority)

    context = {
        'tasks': tasks,
        'total': all_tasks.count(),
        'completed': all_tasks.filter(completed=True).count(),
        'pending': all_tasks.filter(completed=False).count(),
        'search': search,
        'status': status,
        'priority': priority,
    }

    return render(request, 'tasks/home.html', context)



@login_required
@require_POST
def complete_task(request, task_id):
    task = get_object_or_404(
        Task, id=task_id, user=request.user
    )
    task.completed = not task.completed
    task.save()
    return redirect('home')


@login_required
@require_POST
def edit_task(request, task_id):
    task = get_object_or_404(
        Task, id=task_id, user=request.user
    )

    title = request.POST.get('title', '').strip()

    if title and len(title) <= 200:
        task.title = title
        task.save()

    return redirect('home')


@login_required
@require_POST
def delete_task(request, task_id):
    task = get_object_or_404(
        Task, id=task_id, user=request.user
    )
    task.delete()
    return redirect('home')
