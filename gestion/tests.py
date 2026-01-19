from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Project, Task
from datetime import date

class ModelTestCase(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='password123')
        self.project = Project.objects.create(
            name='Test Project',
            description='Test Description',
            start_date=date.today(),
            end_date=date.today(),
            owner=self.user
        )

    def test_project_creation(self):
        self.assertEqual(self.project.name, 'Test Project')
        self.assertEqual(self.project.owner.username, 'testuser')

    def test_task_creation(self):
        task = Task.objects.create(
            title='Test Task',
            description='Task Description',
            due_date=date.today(),
            project=self.project
        )
        self.assertEqual(task.project, self.project)
        self.assertEqual(task.status, 'pending')

class ViewTestCase(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='testuser', password='password123')
        self.project = Project.objects.create(
            name='Test Project',
            description='Test Description',
            start_date=date.today(),
            end_date=date.today(),
            owner=self.user
        )

    def test_project_list_redirect_if_not_logged_in(self):
        response = self.client.get(reverse('project-list'))
        self.assertNotEqual(response.status_code, 200)
        # Should redirect to login
        self.assertEqual(response.status_code, 302)

    def test_project_list_logged_in(self):
        self.client.login(username='testuser', password='password123')
        response = self.client.get(reverse('project-list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Project')

    def test_project_create_logged_in(self):
        self.client.login(username='testuser', password='password123')
        response = self.client.post(reverse('project-create'), {
            'name': 'New Project',
            'description': 'New Desc',
            'start_date': date.today(),
            'end_date': date.today()
        })
        self.assertEqual(response.status_code, 302) # Redirects after success
        self.assertTrue(Project.objects.filter(name='New Project').exists())
