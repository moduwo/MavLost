import unittest
from selenium import webdriver

class MavLostSeleniumTests(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()

    def test_homepage_loads(self):
        self.driver.get("http://127.0.0.1:8000/")
        self.assertIn("MavLost", self.driver.title)

    def test_login_page(self):
        self.driver.get("http://127.0.0.1:8000/accounts/login")
        username = self.driver.find_element("name", "username")
        password = self.driver.find_element("name", "password")

        self.assertTrue(username.is_displayed())
        self.assertTrue(password.is_displayed())
        
    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()
