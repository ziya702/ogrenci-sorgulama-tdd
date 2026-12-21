import unittest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait


class StudentSearchTest(unittest.TestCase):
    def setUp(self):
        self.browser = webdriver.Chrome()

    def tearDown(self):
        self.browser.quit()

    def test_s1_initial_page(self):
        self.browser.get("http://127.0.0.1:8000/")
        body = self.browser.find_element(By.TAG_NAME, "body").text
        self.assertIn("Öğrenci Sorgulama", body)
        self.assertIn("Öğrenci numarası giriniz.", body)
        self.assertEqual(self.browser.find_elements(By.ID, "result-card"), [])
