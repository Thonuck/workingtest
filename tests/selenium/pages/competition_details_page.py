from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as conditions
from selenium.webdriver.support.ui import WebDriverWait


class CompetitionDetailsPage:
    def __init__(self, browser):
        self.browser = browser

    def wait_until_loaded(self):
        WebDriverWait(self.browser, 10).until(
            conditions.visibility_of_element_located(
                (By.CSS_SELECTOR, "main h1")
            )
        )
        return self

    @property
    def title(self):
        return self.browser.find_element(By.CSS_SELECTOR, "main h1").text

    def has_link(self, path):
        return bool(
            self.browser.find_elements(
                By.CSS_SELECTOR, f'a[href="{path}"]'
            )
        )

    def has_link_with_prefix(self, path_prefix):
        return bool(
            self.browser.find_elements(
                By.CSS_SELECTOR, f'a[href^="{path_prefix}"]'
            )
        )
