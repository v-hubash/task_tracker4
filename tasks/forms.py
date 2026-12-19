from django import forms
from .models import Task, Comment

from django.contrib.auth.forms import AuthenticationForm, UserCreationForm


class CustomAuthenticationForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs.update({
                'class': 'form-control form-control-sm border-0 bg-light p-2 rounded-2'
            })


class CustomUserCreationForm(UserCreationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs.update({
                'class': 'form-control form-control-sm border-0 bg-light p-2 rounded-2'
            })


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'status', 'priority',
                  'deadline', 'attachments', 'executors']

        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control form-control-sm border-0 bg-light p-2 rounded-2'}),
            'description': forms.Textarea(attrs={'class': 'form-control form-control-sm border-0 bg-light p-2 rounded-2', 'rows': 4}),
            'status': forms.Select(attrs={'class': 'form-select form-select-sm border-0 bg-light p-2 rounded-2'}),
            'priority': forms.Select(attrs={'class': 'form-select form-select-sm border-0 bg-light p-2 rounded-2'}),
            'deadline': forms.DateTimeInput(attrs={'class': 'form-control form-control-sm border-0 bg-light p-2 rounded-2', 'type': 'datetime-local'}),
            'attachments': forms.ClearableFileInput(attrs={'class': 'form-control form-control-sm border-0 bg-light p-2 rounded-2'}),
            'executors': forms.SelectMultiple(attrs={'class': 'form-select form-select-sm border-0 bg-light p-2 rounded-2', 'size': '3'}),
        }
