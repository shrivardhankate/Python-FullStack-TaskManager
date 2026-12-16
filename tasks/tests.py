
from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from .models import Task


class TaskManagerTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='TestPassword@123'
        )

        self.other_user = User.objects.create_user(
            username='otheruser',
            password='OtherPassword@123'
        )

        self.task = Task.objects.create(
            title='Learn Django',
            user=self.user
        )

    def test_login_required(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 302)

    def test_dashboard(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)

    def test_create_task(self):
        self.client.force_login(self.user)

        self.client.post(reverse('home'), {
            'title': 'Learn Python',
            'priority': 'high'
        })

        self.assertTrue(
            Task.objects.filter(
                title='Learn Python',
                user=self.user
            ).exists()
        )

    def test_complete_task(self):
        self.client.force_login(self.user)

        self.client.post(
            reverse('complete_task', args=[self.task.id])
        )

        self.task.refresh_from_db()
        self.assertTrue(self.task.completed)

    def test_edit_task(self):
        self.client.force_login(self.user)

        self.client.post(
            reverse('edit_task', args=[self.task.id]),
            {'title': 'Updated Task'}
        )

        self.task.refresh_from_db()
        self.assertEqual(self.task.title, 'Updated Task')

    def test_delete_task(self):
        self.client.force_login(self.user)

        self.client.post(
            reverse('delete_task', args=[self.task.id])
        )

        self.assertFalse(
            Task.objects.filter(id=self.task.id).exists()
        )

    def test_unauthorized_delete(self):
        self.client.force_login(self.other_user)

        response = self.client.post(
            reverse('delete_task', args=[self.task.id])
        )

        self.assertEqual(response.status_code, 404)
        self.assertTrue(
            Task.objects.filter(id=self.task.id).exists()
        )

    def test_private_tasks(self):
        self.client.force_login(self.other_user)

        response = self.client.get(reverse('home'))

        self.assertNotContains(response, 'Learn Django')

    def test_api_authentication(self):
        response = self.client.get('/api/tasks/')
        self.assertIn(response.status_code, [401, 403])

    def test_api_unauthorized_access(self):
        self.client.force_login(self.other_user)

        response = self.client.get(
            f'/api/tasks/{self.task.id}/'
        )

        self.assertEqual(response.status_code, 404)
