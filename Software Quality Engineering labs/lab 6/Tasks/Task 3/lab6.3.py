import unittest
from selenium import webdriver
from datetime import datetime

class ScreenshotTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()

    def test_page_title(self):
        self.driver.get("https://www.google.com")

        try:
            assert "Google" in self.driver.title
            print("Test passed")

        except AssertionError:
            time = datetime.now().strftime("%Y%m%d_%H%M%S")
            self.driver.save_screenshot("failure_" + time + ".png")
            print("Screenshot saved")
            raise

    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()
