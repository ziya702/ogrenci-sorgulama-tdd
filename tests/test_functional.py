import unittest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class StudentSearchTest(unittest.TestCase):
    def setUp(self):
        self.browser = webdriver.Chrome()

    def tearDown(self):
        self.browser.quit()

    def search(self, number):
        old_page = self.browser.find_element(By.TAG_NAME, "html")
        box = self.browser.find_element(By.ID, "student-number")
        box.clear()
        box.send_keys(number)
        self.browser.find_element(By.ID, "search-button").click()
        wait = WebDriverWait(self.browser, 10)
        wait.until(EC.staleness_of(old_page))
        wait.until(lambda b: b.execute_script("return document.readyState") == "complete")

    def test_s1_initial_page(self):
        self.browser.get("http://127.0.0.1:8000/")
        body = self.browser.find_element(By.TAG_NAME, "body").text
        self.assertIn("Öğrenci Sorgulama", body)
        self.assertIn("Öğrenci numarası giriniz.", body)
        self.assertEqual(self.browser.find_elements(By.ID, "result-card"), [])

    def test_s2_search_ada(self):
        self.browser.get("http://127.0.0.1:8000/")
        self.search("20260001")
        card = self.browser.find_element(By.ID, "result-card").text
        self.assertIn("Ada Deniz", card)
        self.assertIn("20260001", card)

    def test_s4_unknown_number_browser(self):
        self.browser.get("http://127.0.0.1:8000/")
        self.search("99999999")
        self.assertEqual(self.browser.find_elements(By.ID, "result-card"), [])
        body = self.browser.find_element(By.TAG_NAME, "body").text
        self.assertIn("Öğrenci bulunamadı.", body)

    def test_s7_sequential_searches(self):
        self.browser.get("http://127.0.0.1:8000/")

        self.search("20260001")
        card = self.browser.find_element(By.ID, "result-card").text
        self.assertIn("Ada Deniz", card)
        self.assertIn("20260001", card)

        self.search("20260002")
        card = self.browser.find_element(By.ID, "result-card").text
        self.assertIn("Ege Kaya", card)
        self.assertIn("20260002", card)
        body = self.browser.find_element(By.TAG_NAME, "body").text
        self.assertNotIn("Ada Deniz", body)
        self.assertNotIn("20260001", body)

        self.search("99999999")
        self.assertEqual(self.browser.find_elements(By.ID, "result-card"), [])
        body = self.browser.find_element(By.TAG_NAME, "body").text
        self.assertIn("Öğrenci bulunamadı.", body)
        for previous in ("Ada Deniz", "20260001", "Ege Kaya", "20260002"):
            self.assertNotIn(previous, body)
