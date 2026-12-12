
from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework.test import APIClient

from .models import Ticket


class ResolveHubTests(TestCase):

    def setUp(self):

        self.employee = User.objects.create_user(
            username='priya',
            password='TestPass123!'
        )

        self.other_employee = User.objects.create_user(
            username='arun',
            password='TestPass123!'
        )

        self.admin = User.objects.create_user(
            username='it_admin',
            password='TestPass123!',
            is_staff=True
        )

        self.ticket = Ticket.objects.create(
            employee=self.employee,
            department='HR',
            title='Unable to access HR portal',
            description='Access denied error',
            category='Software',
            priority='High'
        )

        self.api = APIClient()

    # Test 1: Default ticket status
    def test_default_ticket_status(self):

        self.assertEqual(self.ticket.status, 'Open')

    # Test 2: Employee login
    def test_employee_login(self):

        result = self.client.login(
            username='priya',
            password='TestPass123!'
        )

        self.assertTrue(result)

    # Test 3: Dashboard requires login
    def test_dashboard_requires_login(self):

        response = self.client.get(reverse('dashboard'))

        self.assertEqual(response.status_code, 302)

    # Test 4: Employee can view own ticket
    def test_employee_view_own_ticket(self):

        self.client.force_login(self.employee)

        response = self.client.get(
            reverse('ticket_detail', args=[self.ticket.id])
        )

        self.assertEqual(response.status_code, 200)

    # Test 5: Employee cannot view another ticket
    def test_employee_cannot_view_other_ticket(self):

        self.client.force_login(self.other_employee)

        response = self.client.get(
            reverse('ticket_detail', args=[self.ticket.id])
        )

        self.assertEqual(response.status_code, 403)

    # Test 6: API requires authentication
    def test_api_requires_authentication(self):

        response = self.api.get('/api/tickets/')

        self.assertEqual(response.status_code, 403)

    # Test 7: Employee API access
    def test_employee_api_access(self):

        self.api.force_authenticate(user=self.employee)

        response = self.api.get('/api/tickets/')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['count'], 1)

    # Test 8: API prevents unauthorized ticket access
    def test_api_ticket_isolation(self):

        self.api.force_authenticate(
            user=self.other_employee
        )

        response = self.api.get(
            f'/api/tickets/{self.ticket.id}/'
        )

        self.assertEqual(response.status_code, 404)

    # Test 9: Create ticket through API
    def test_create_ticket_api(self):

        self.api.force_authenticate(user=self.employee)

        response = self.api.post('/api/tickets/', {
            'department': 'HR',
            'title': 'Printer not working',
            'description': 'Unable to print documents',
            'category': 'Hardware',
            'priority': 'Medium'
        }, format='json')

        self.assertEqual(response.status_code, 201)
        self.assertEqual(Ticket.objects.count(), 2)

    # Test 10: Employee cannot change ticket status
    def test_employee_cannot_change_status(self):

        self.api.force_authenticate(user=self.employee)

        self.api.patch(
            f'/api/tickets/{self.ticket.id}/',
            {'status': 'Resolved'},
            format='json'
        )

        self.ticket.refresh_from_db()

        self.assertEqual(self.ticket.status, 'Open')

    # Test 11: Admin can resolve tickets
    def test_admin_update_status(self):

        self.api.force_authenticate(user=self.admin)

        response = self.api.patch(
            f'/api/tickets/{self.ticket.id}/',
            {
                'status': 'Resolved',
                'resolution_note': 'Access restored'
            },
            format='json'
        )

        self.ticket.refresh_from_db()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.ticket.status, 'Resolved')

    # Test 12: Employee cannot delete resolved ticket
    def test_employee_cannot_delete_resolved_ticket(self):

        self.ticket.status = 'Resolved'
        self.ticket.save()

        self.api.force_authenticate(user=self.employee)

        response = self.api.delete(
            f'/api/tickets/{self.ticket.id}/'
        )

        self.assertEqual(response.status_code, 403)
        self.assertTrue(
            Ticket.objects.filter(id=self.ticket.id).exists()
        )

    # Test 13: Employee can delete own open ticket
    def test_employee_delete_open_ticket(self):

        self.api.force_authenticate(user=self.employee)

        response = self.api.delete(
            f'/api/tickets/{self.ticket.id}/'
        )

        self.assertEqual(response.status_code, 204)
        self.assertFalse(
            Ticket.objects.filter(id=self.ticket.id).exists()
        )
