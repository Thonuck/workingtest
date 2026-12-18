import os

import pytest
from selenium import webdriver
from selenium.common.exceptions import WebDriverException


@pytest.fixture
def selenium_base_url():
    base_url = os.environ.get("SELENIUM_BASE_URL")
    if not base_url:
        pytest.skip("Set SELENIUM_BASE_URL to run browser integration tests.")
    return base_url.rstrip("/")


@pytest.fixture
def browser(selenium_base_url):
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    try:
        driver = webdriver.Chrome(options=options)
    except WebDriverException as error:
        pytest.skip(f"Chrome WebDriver is unavailable: {error}")
    driver.set_window_size(1440, 1000)
    yield driver
    driver.quit()
