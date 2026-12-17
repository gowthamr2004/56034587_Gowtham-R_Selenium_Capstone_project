"""Create and close Selenium browser instances."""
from selenium import webdriver


def create_driver(browser_name: str):
    browser = browser_name.strip().lower()

    if browser == "chrome":
        options = webdriver.ChromeOptions()
        options.add_argument("--start-maximized")
        return webdriver.Chrome(options=options)

    if browser == "edge":
        options = webdriver.EdgeOptions()
        options.add_argument("--start-maximized")
        return webdriver.Edge(options=options)

    raise ValueError(
        f"Unsupported browser '{browser_name}'. Choose 'chrome' or 'edge'."
    )
