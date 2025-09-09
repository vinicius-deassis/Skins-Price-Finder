import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.options import Options

class TestSelenium(unittest.TestCase):
    @classmethod
    def setUpClass(self):
        self.options = Options()
        self.options.add_argument("--headless")
        self.driver = webdriver.Firefox(options=self.options)

    @classmethod
    def tearDownClass(self):
        self.driver.quit()

    def test_openSteamMarket(self):
        self.driver.get('https://steamcommunity.com/market/search?appid=730')
        requests_fail = self.driver.find_elements(By.ID, 'message')
        self.assertEqual(len(requests_fail),0,'Too many requests')
