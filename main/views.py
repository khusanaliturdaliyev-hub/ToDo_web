from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin

from .models import *

class HomeView(View):
    def get(self, request):
        if request.user.is_authenticated:
            tasks = Task.objects.filter(user=request.user)
            context = {
                'tasks': tasks,
            }
            return render(request, template_name='home.html', context=context)
        return redirect('login')



class TaskCreateView(LoginRequiredMixin, View):
    login_url = 'login'

    def get(self, request):
        tags = Tag.objects.filter(user=request.user)
        context = {
            'tags': tags,
        }
        return render(request, template_name='task-create.html', context=context)

    def post(self, request):
        task = Task.objects.create(
            title=request.POST.get('title'),
            details=request.POST.get('details'),
            deadline=request.POST.get('deadline') if request.POST.get('deadline') != "" else None,
            completed=True if request.POST.get('status') == "Completed" else False,
            user=request.user,
        )

        keys = request.POST.keys()
        tags = [key for key in keys if key.startswith('tag_')]
        for tag in tags:
            t = get_object_or_404(Tag, id=int(tag[4:]))
            task.tags.add(t)

        tag_name = request.POST.get('tag-name')
        if tag_name:
            tag = Tag.objects.create(name=tag_name, user=request.user)
            task.tags.add(tag)

        task.save()
        return redirect('home')


class TaskUpdateView(LoginRequiredMixin, View):
    login_url = 'login'

    def get(self, request, pk):
        task = get_object_or_404(Task, id=pk)
        if task.user != request.user:
            return redirect('home')
        tags = Tag.objects.filter(user=request.user)
        context = {'task': task, 'tags': tags}
        return render(request, template_name='task-update.html', context=context)

    def post(self, request, pk):
        task = get_object_or_404(Task, id=pk)
        if task.user != request.user:
            return redirect('home')
        task.title = request.POST.get('title')
        task.details = request.POST.get('details')
        deadline = request.POST.get('deadline')
        task.deadline = deadline if deadline else None
        task.completed = True if request.POST.get('status') == 'Completed' else False

        task.tags.clear()
        keys = request.POST.keys()
        for key in keys:
            if key.startswith('tag_'):
                t = get_object_or_404(Tag, id=int(key[4:]))
                task.tags.add(t)

        tag_name = request.POST.get('tag-name')
        if tag_name:
            tag, _ = Tag.objects.get_or_create(name=tag_name, user=request.user)
            task.tags.add(tag)

        task.save()
        return redirect('home')


class TaskDeleteView(View):
    def get(self, request, pk):
        task = get_object_or_404(Task, id=pk, user=request.user)
        task.delete()
        return redirect('home')

    def post(self, request, pk):
        task = get_object_or_404(Task, id=pk, user=request.user)
        task.delete()
        return redirect('home')


class TaskDeleteConfirmationView(View):
    def get(self, request, pk):
        task = get_object_or_404(Task, id=pk, user=request.user)
        context = {
            "task": task,
        }
        return render(request, template_name='task-delete-confirm.html', context=context)