"""Page Object for the Guru99 Bank login page."""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class LoginPage(BasePage):
    USER_ID = (By.NAME, "uid")
    PASSWORD = (By.NAME, "password")
    LOGIN_BUTTON = (By.NAME, "btnLogin")
    RESET_BUTTON = (By.NAME, "btnReset")

    def open(self, url):
        self.driver.get(url)
        self.wait.until(EC.visibility_of_element_located(self.USER_ID))
        return self

    def is_login_form_displayed(self):
        elements = (
            self.USER_ID,
            self.PASSWORD,
            self.LOGIN_BUTTON,
            self.RESET_BUTTON,
        )
        return all(
            self.wait.until(EC.visibility_of_element_located(locator)).is_displayed()
            for locator in elements
        )

    def login(self, user_id, password):
        user_field = self.wait.until(
            EC.visibility_of_element_located(self.USER_ID)
        )
        user_field.clear()
        user_field.send_keys(user_id)

        password_field = self.driver.find_element(*self.PASSWORD)
        password_field.clear()
        password_field.send_keys(password)

        self.wait.until(EC.element_to_be_clickable(self.LOGIN_BUTTON)).click()
