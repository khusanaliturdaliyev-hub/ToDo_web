from django.shortcuts import render, redirect
from django.contrib import messages
from django.views import View
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from main.models import Tag, Task

class RegisterView(View):
    def get(self, request):
        return render(request, template_name='register.html')

    def post(self, request):
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        re_password = request.POST.get('repeat-password')

        if User.objects.filter(username=username).exists():
            messages.error(request, message='Username already exists!')
            return self.get(request)

        elif User.objects.filter(email=email).exists():
            messages.error(request, message='Email already exists!')
            return self.get(request)

        elif password != re_password:
            messages.error(request, message='Passwords do not match!')
            return self.get(request)

        User.objects.create_user(
            username=username,
            password=password,
            email=email,
        )

        return redirect('login')



class LoginView(View):
    def get(self, request):
        return render(request, template_name='login.html')

    def post(self, request):
        user = authenticate(
            username=request.POST.get('username'),
            password=request.POST.get('password')
        )

        if user:
            login(request, user)
            return redirect('home')

        messages.error(request, message='Username or password is incorrect!')
        return redirect('login')


def logout_view(request):
    logout(request)
    return redirect('login')


class ProfileView(View):
    def get(self, request):
        if not request.user.is_authenticated:
            return redirect('login')
        
        tasks = Task.objects.filter(user=request.user)
        total_tasks = tasks.count()
        completed_tasks = tasks.filter(completed=True).count()
        tag_count = Tag.objects.filter(user=request.user).count()
        
        efficiency = 0
        if total_tasks > 0:
            efficiency = int((completed_tasks / total_tasks) * 100)
            
        context = {
            'total_tasks': total_tasks,
            'completed_tasks': completed_tasks,
            'tag_count': tag_count,
            'efficiency': efficiency,
        }
        return render(request, template_name='profile.html', context=context)