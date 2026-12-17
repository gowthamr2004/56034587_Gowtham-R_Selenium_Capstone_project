"""TC-1 and TC-2: Guru99 Bank login page checks."""
from pages.login_page import LoginPage
from utils.config_reader import get_config


def test_tc01_validate_login_page_title(driver):
    login_page = LoginPage(driver)
    login_page.open(get_config("application", "url"))
    assert login_page.get_page_title() == get_config("pages", "login_title")


def test_tc02_validate_login_page_elements(driver):
    login_page = LoginPage(driver)
    login_page.open(get_config("application", "url"))
    assert login_page.is_login_form_displayed(), (
        "Expected UserID, Password, LOGIN and RESET elements to be displayed."
    )
