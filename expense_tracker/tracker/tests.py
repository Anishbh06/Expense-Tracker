from datetime import date
from decimal import Decimal

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Expense, Income


class AccessTests(TestCase):
    def test_pages_require_login(self):
        for name in ["dashboard", "expense_tracking", "income_tracking", "recurring_expense"]:
            r = self.client.get(reverse(name))
            self.assertEqual(r.status_code, 302, name)
            self.assertIn("login", r.url, name)


class IsolationTests(TestCase):
    def setUp(self):
        self.alice = User.objects.create_user("alice", password="pw-alice-123")
        self.bob = User.objects.create_user("bob", password="pw-bob-12345")
        self.expense = Expense.objects.create(user=self.alice, amount=Decimal("120.50"), date=date.today())

    def test_user_cannot_edit_or_delete_another_users_expense(self):
        self.client.login(username="bob", password="pw-bob-12345")
        r = self.client.get(reverse("edit_expense", args=[self.expense.pk]))
        self.assertEqual(r.status_code, 404)
        r = self.client.post(reverse("delete_expense", args=[self.expense.pk]))
        self.assertEqual(r.status_code, 404)
        self.assertTrue(Expense.objects.filter(pk=self.expense.pk).exists())

    def test_owner_can_delete_own_expense(self):
        self.client.login(username="alice", password="pw-alice-123")
        self.client.post(reverse("delete_expense", args=[self.expense.pk]))
        self.assertFalse(Expense.objects.filter(pk=self.expense.pk).exists())

    def test_dashboard_loads_for_logged_in_user(self):
        Income.objects.create(user=self.alice, amount=Decimal("1000"), date=date.today())
        self.client.login(username="alice", password="pw-alice-123")
        self.assertEqual(self.client.get(reverse("dashboard")).status_code, 200)
