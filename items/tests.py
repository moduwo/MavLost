from django.test import TestCase
from django.contrib.auth import get_user_model
from datetime import date

from .models import Item

User = get_user_model()


class ItemModelTest(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="teststudent",
            password="testpassword123"
        )

    # Test 1: Create a lost item
    def test_create_lost_item(self):
        item = Item.objects.create(
            created_by=self.user,
            name="Pink Backpack",
            description="Pink backpack with textbooks.",
            report_type="lost",
            location="Stedman Cafe",
            date_lost_or_found=date.today()
        )

        self.assertEqual(item.name, "Pink Backpack")
        self.assertEqual(item.report_type, "lost")
        self.assertEqual(item.created_by, self.user)

    # Test 2: Create a found item
    def test_create_found_item(self):
        item = Item.objects.create(
            created_by=self.user,
            name="Water Bottle",
            description="Blue water bottle.",
            report_type="found",
            location="Library",
            date_lost_or_found=date.today()
        )

        self.assertEqual(item.report_type, "found")

    # Test 3: Verify default item status
    def test_default_item_status(self):
        item = Item.objects.create(
            created_by=self.user,
            name="Laptop",
            description="Silver laptop.",
            report_type="lost",
            location="Student Center",
            date_lost_or_found=date.today()
        )

        self.assertEqual(item.status, "open")

    # Test 4: Verify optional time can be empty
    def test_item_time_is_optional(self):
        item = Item.objects.create(
            created_by=self.user,
            name="Keys",
            description="Set of keys.",
            report_type="found",
            location="Parking Lot",
            date_lost_or_found=date.today()
        )

        self.assertIsNone(item.time_lost_or_found)

    # Test 5: Verify item string representation
    def test_item_string_representation(self):
        item = Item.objects.create(
            created_by=self.user,
            name="Pink Backpack",
            description="Pink backpack.",
            report_type="lost",
            location="Library",
            date_lost_or_found=date.today()
        )

        self.assertEqual(str(item), "Pink Backpack")

    
    # Test 6: Verify item description is saved correctly
    def test_item_description(self):
        item = Item.objects.create(
            created_by=self.user,
            name="Student ID",
            description="UNO student identification card.",
            report_type="lost",
            location="Library",
            date_lost_or_found=date.today()
        )

        self.assertEqual(
            item.description,
            "UNO student identification card."
        )

    # Test 7: Verify item location is saved correctly
    def test_item_location(self):
        item = Item.objects.create(
            created_by=self.user,
            name="Phone",
            description="Black phone.",
            report_type="found",
            location="Stedman Cafe",
            date_lost_or_found=date.today()
        )

        self.assertEqual(item.location, "Stedman Cafe")

    # Test 8: Verify item date is saved correctly
    def test_item_date(self):
        today = date.today()

        item = Item.objects.create(
            created_by=self.user,
            name="Notebook",
            description="Blue notebook.",
            report_type="lost",
            location="Library",
            date_lost_or_found=today
        )

        self.assertEqual(item.date_lost_or_found, today)

