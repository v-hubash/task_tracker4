from django.urls import path
from . import views
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path('', views.TaskListView.as_view(), name='task_list'),
    path('login/', views.UserLoginView.as_view(), name='login'),
    path('register/', views.RegisterView.as_view(), name='register'),
    path('logout/', LogoutView.as_view(next_page='login'), name='logout'),

    path('tasks/<int:pk>/', views.TaskDetailView.as_view(), name='task_detail'),
    path('tasks/create', views.TaskCreateView.as_view(), name='task_create'),
    path('tasks/<int:pk>/edit', views.TaskUpdateView.as_view(), name='task_edit'),
    path('tasks/assigned/', views.AssignedTaskListView.as_view(), name='assigned_task_list'),

]