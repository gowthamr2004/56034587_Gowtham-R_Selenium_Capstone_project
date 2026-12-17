"""Shared pytest fixtures and browser command-line option."""
import pytest
from utils.config_reader import get_config
from utils.driver_factory import create_driver


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default=None,
        choices=("chrome", "edge"),
        help="Browser to use: chrome or edge (overrides config.ini).",
    )


@pytest.fixture
def driver(request):
    browser = request.config.getoption("--browser") or get_config("browser", "name")
    web_driver = create_driver(browser)
    yield web_driver
    web_driver.quit()
