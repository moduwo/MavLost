from django.contrib.auth import get_user_model
from django.contrib.staticfiles.testing import StaticLiveServerTestCase
from django.urls import reverse

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait


User = get_user_model()


class MavLostSeleniumTests(StaticLiveServerTestCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()

        options = webdriver.EdgeOptions()
        options.add_argument("--headless")

        cls.browser = webdriver.Edge(options=options)
        cls.wait = WebDriverWait(cls.browser, 10)

    @classmethod
    def tearDownClass(cls):
        cls.browser.quit()
        super().tearDownClass()

    def setUp(self):
        self.user = User.objects.create_user(
            username="teststudent",
            password="testpassword123"
        )

    # Test 1: Homepage loads
    def test_homepage_loads(self):
        self.browser.get(self.live_server_url)

        heading = self.browser.find_element(
            By.TAG_NAME, "h1"
        )

        self.assertEqual(
            heading.text,
            "Welcome to MavLost"
        )

    # Test 2: Student can log in
    def test_student_login(self):
        self.browser.get(
            self.live_server_url + reverse("login")
        )

        self.browser.find_element(
            By.NAME, "username"
        ).send_keys("teststudent")

        self.browser.find_element(
            By.NAME, "password"
        ).send_keys("testpassword123")

        self.browser.find_element(
            By.CSS_SELECTOR,
            "button[type='submit']"
        ).click()

        # Wait until login form disappears
        self.wait.until(
            lambda driver: not driver.find_elements(
                By.NAME, "password"
            )
        )

        # Visit a page requiring authentication
        self.browser.get(
            self.live_server_url + reverse("create_item")
        )

        # Verify that the student can access the report form
        self.assertTrue(
            self.browser.find_elements(By.NAME, "name"),
            "Student could not access the report form after logging in."
        )
