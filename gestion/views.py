from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.views.generic.edit import FormView
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django import forms
from .models import Project, Task

class RegisterView(CreateView):
    template_name = 'registration/register.html'
    form_class = UserCreationForm
    success_url = reverse_lazy('login')

class ProjectListView(LoginRequiredMixin, ListView):
    model = Project
    template_name = 'gestion/project_list.html'
    context_object_name = 'projects'

    def get_queryset(self):
        return Project.objects.filter(owner=self.request.user)

class ProjectCreateView(LoginRequiredMixin, CreateView):
    model = Project
    template_name = 'gestion/project_form.html'
    fields = ['name', 'description', 'start_date', 'end_date']
    success_url = reverse_lazy('project-list')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        # Add basic bootstrap styling and date picker
        for field in form.fields:
            form.fields[field].widget.attrs['class'] = 'form-control'
        form.fields['start_date'].widget = forms.DateInput(attrs={'type': 'date', 'class': 'form-control'})
        form.fields['end_date'].widget = forms.DateInput(attrs={'type': 'date', 'class': 'form-control'})
        return form

class ProjectUpdateView(LoginRequiredMixin, UpdateView):
    model = Project
    template_name = 'gestion/project_form.html'
    fields = ['name', 'description', 'start_date', 'end_date']
    success_url = reverse_lazy('project-list')
    
    def get_queryset(self):
        return Project.objects.filter(owner=self.request.user)

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        for field in form.fields:
            form.fields[field].widget.attrs['class'] = 'form-control'
        form.fields['start_date'].widget = forms.DateInput(attrs={'type': 'date', 'class': 'form-control'})
        form.fields['end_date'].widget = forms.DateInput(attrs={'type': 'date', 'class': 'form-control'})
        return form

class ProjectDeleteView(LoginRequiredMixin, DeleteView):
    model = Project
    template_name = 'gestion/project_confirm_delete.html'
    success_url = reverse_lazy('project-list')

    def get_queryset(self):
        return Project.objects.filter(owner=self.request.user)

# Tareas
class TaskCreateView(LoginRequiredMixin, CreateView):
    model = Task
    template_name = 'gestion/task_form.html'
    fields = ['title', 'description', 'status', 'due_date']
    
    def get_success_url(self):
        return reverse_lazy('project-list')

    def form_valid(self, form):
        project = get_object_or_404(Project, pk=self.kwargs['project_id'], owner=self.request.user)
        form.instance.project = project
        return super().form_valid(form)

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        for field in form.fields:
            form.fields[field].widget.attrs['class'] = 'form-control'
            if field == 'status':
                form.fields[field].widget.attrs['class'] = 'form-select'
        form.fields['due_date'].widget = forms.DateInput(attrs={'type': 'date', 'class': 'form-control'})
        return form
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['project'] = get_object_or_404(Project, pk=self.kwargs['project_id'], owner=self.request.user)
        return context

class TaskUpdateView(LoginRequiredMixin, UpdateView):
    model = Task
    template_name = 'gestion/task_form.html'
    fields = ['title', 'description', 'status', 'due_date']
    success_url = reverse_lazy('project-list')

    def get_queryset(self):
        # Ensure task belongs to a project owned by user
        return Task.objects.filter(project__owner=self.request.user)

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        for field in form.fields:
            form.fields[field].widget.attrs['class'] = 'form-control'
            if field == 'status':
                form.fields[field].widget.attrs['class'] = 'form-select'
        form.fields['due_date'].widget = forms.DateInput(attrs={'type': 'date', 'class': 'form-control'})
        return form

class TaskDeleteView(LoginRequiredMixin, DeleteView):
    model = Task
    template_name = 'gestion/task_confirm_delete.html'
    success_url = reverse_lazy('project-list')

    def get_queryset(self):
        return Task.objects.filter(project__owner=self.request.user)
