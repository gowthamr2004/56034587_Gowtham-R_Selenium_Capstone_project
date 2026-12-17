"""Page Object for the Guru99 Bank Manager home page."""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class HomePage(BasePage):
    MANAGER_LINK = (By.LINK_TEXT, "Manager")
    NEW_CUSTOMER_LINK = (By.LINK_TEXT, "New Customer")

    def wait_until_loaded(self):
        self.wait.until(EC.title_is("Guru99 Bank Manager HomePage"))
        return self

    def are_required_links_displayed(self):
        manager = self.wait.until(
            EC.visibility_of_element_located(self.MANAGER_LINK)
        )
        new_customer = self.wait.until(
            EC.visibility_of_element_located(self.NEW_CUSTOMER_LINK)
        )
        return manager.is_displayed() and new_customer.is_displayed()
