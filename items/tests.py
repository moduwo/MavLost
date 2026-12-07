from django.test import TestCase
from django.urls import reverse
from .models import Item
from django.contrib.auth.models import User
from datetime import date
# Create your tests here.
class MavLostTests(TestCase):
    def test_homepage_loads(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)

    def test_hompage_template(self):
        response = self.client.get(reverse("home"))
        self.assertTemplateUsed(response, "items/home.html")

    def test_create_item(self):
        user = User.objects.create_user(
            username="teststudent",
            password="testpassword123"
        )

        item = Item.objects.create(
            name="Lost Backpack",
            description="Black backback",
            report_type="lost",
            location="Mammel Hall",
            date_lost_or_found=date(2026, 12, 1),
            created_by=user
            )
        
        saved_item = Item.objects.get(pk=item.pk)
        self.assertEqual(saved_item.name, "Lost Backpack")

    def test_default_item_status(self):
        user = User.objects.create_user(
            username="teststudent",
            password="testpassword123"
        )

        item = Item.objects.create(
            name="Lost Backpack",
            description="Black backback",
            report_type="lost",
            location="Mammel Hall",
            date_lost_or_found=date(2026, 12, 1),
            created_by=user
            )
        
        
        self.assertEqual(item.status, "open")

    def test_item_ownership(self):
        user = User.objects.create_user(
            username="teststudent",
            password="testpassword123"
        )

        item = Item.objects.create(
            name="Lost Backpack",
            description="Black backback",
            report_type="lost",
            location="Mammel Hall",
            date_lost_or_found=date(2026, 12, 1),
            created_by=user
            )
        
        saved_item = Item.objects.get(pk=item.pk)
        self.assertEqual(saved_item.created_by, user)

    def test_unauthorized_user_report(self):
        response = self.client.get(reverse("create_item"))
        self.assertEqual(response.status_code, 302)

    def test_user_can_report_items(self):
        user = User.objects.create_user(
            username="teststudent",
            password="testpassword123"
        )

        self.client.force_login(user)

        response = self.client.post(
            reverse("create_item"),
            {
                "name": "Lost Backpack",
                "description": "Black backpack with notebooks",
                "report_type": "lost",
                "location": "UNO Library",
                "date_lost_or_found": "2026-12-01",
            }
        )

        self.assertTrue(
            Item.objects.filter(
                name="Lost Backpack",
                created_by=user
            ).exists()
        )

    def test_lost_item_search(self):
        user = User.objects.create_user(
            username="teststudent",
            password="testpassword123"
        )

        self.client.force_login(user)

        Item.objects.create(
            name="Lost Backpack",
            description="Black backback",
            report_type="lost",
            location="Mammel Hall",
            date_lost_or_found=date(2026, 12, 1),
            created_by=user
            )
        Item.objects.create(
            name="Found Phone",
            description="IPhone 16, black case",
            report_type="found",
            location="Library",
            date_lost_or_found=date(2026, 12, 2),
            created_by=user
            )

        response = self.client.get(
            reverse("item_list"),
            {"q": "Backpack"}
        )
        self.assertContains(response, "Lost Backpack")
        self.assertNotContains(response, "Found Phone")

    def test_filter_lost_items(self):
        user = User.objects.create_user(
            username="teststudent",
            password="testpassword123"
        )

        self.client.force_login(user)

        Item.objects.create(
            name="Lost Backpack",
            description="Black backback",
            report_type="lost",
            location="Mammel Hall",
            date_lost_or_found=date(2026, 12, 1),
            created_by=user
            )
        Item.objects.create(
            name="Found Phone",
            description="IPhone 16, black case",
            report_type="found",
            location="Library",
            date_lost_or_found=date(2026, 12, 2),
            created_by=user
            )

        response = self.client.get(
            reverse("item_list"),
            {"report_type": "lost"}
        )
        self.assertContains(response, "Lost Backpack")
        self.assertNotContains(response, "Found Phone")