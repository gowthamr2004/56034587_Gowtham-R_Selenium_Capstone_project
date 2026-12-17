"""Common page functionality."""
from selenium.webdriver.support.ui import WebDriverWait
from utils.config_reader import get_int_config


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(
            driver, get_int_config("wait", "explicit_wait_seconds")
        )

    def get_page_title(self):
        return self.driver.title
