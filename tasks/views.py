from django.shortcuts import render, redirect
from django.urls import reverse_lazy

from tasks.forms import TaskForm, CustomUserCreationForm, CustomAuthenticationForm
from .models import Task, Comment
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
# Create your views here.
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.forms import UserCreationForm
from .mixins import UserHasAccessMixin

class UserLoginView(LoginView):
    template_name = 'login.html'
    next_page = reverse_lazy('task_list')
    form_class = CustomAuthenticationForm


class RegisterView(CreateView):
    template_name = 'register.html'
    form_class = CustomUserCreationForm
    success_url = reverse_lazy('login')


class TaskListView(LoginRequiredMixin,  ListView):
    model = Task
    template_name = 'task_list.html'
    context_object_name = 'tasks'

    def get_queryset(self):
        task_list = Task.objects.filter(author=self.request.user)
        return task_list


class AssignedTaskListView(TaskListView):
    def get_queryset(self):
        task_list = Task.objects.filter(assigned_to=self.request.user)
        return task_list


class TaskDetailView( UserHasAccessMixin, DetailView):
    model = Task
    template_name = 'task_detail.html'
    context_object_name = 'task'

    def post(self, request, *args, **kwargs):
        task = self.get_object()
        content = request.POST.get('content')
        if content:
            task.comments.create(author=self.request.user, content=content)
        return redirect('task_detail', task.id)


class TaskCreateView(LoginRequiredMixin, CreateView):
    model = Task
    template_name = 'task_create.html'
    success_url = reverse_lazy('task_list')
    form_class = TaskForm

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


class TaskUpdateView( UserHasAccessMixin, UpdateView):
    model = Task
    template_name = 'task_edit.html'
    success_url = reverse_lazy('task_list')
    form_class = TaskForm
