"""TC-3, TC-4 and TC-5: login and manager home page checks."""
from pages.login_page import LoginPage
from pages.home_page import HomePage
from utils.config_reader import get_config
from utils.excel_reader import read_credentials


def login_using_excel_credentials(driver):
    user_id, password = read_credentials()
    login_page = LoginPage(driver)
    login_page.open(get_config("application", "url"))
    login_page.login(user_id, password)
    return HomePage(driver).wait_until_loaded()


def test_tc03_successful_login_using_excel_data(driver):
    home_page = login_using_excel_credentials(driver)
    assert home_page.get_page_title() == get_config("pages", "home_title")


def test_tc04_validate_manager_home_page_title(driver):
    home_page = login_using_excel_credentials(driver)
    assert home_page.get_page_title() == get_config("pages", "home_title")


def test_tc05_validate_home_page_links(driver):
    home_page = login_using_excel_credentials(driver)
    assert home_page.are_required_links_displayed(), (
        "Manager and/or New Customer link is missing from the home page."
    )
