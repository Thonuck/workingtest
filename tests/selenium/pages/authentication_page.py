from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as conditions
from selenium.webdriver.support.ui import WebDriverWait


class AuthenticationPage:
    def __init__(self, browser, base_url):
        self.browser = browser
        self.base_url = base_url.rstrip("/")

    def sign_in_as_admin(self):
        self.browser.get(f"{self.base_url}/users/login")
        self.browser.find_element(By.NAME, "username").send_keys("admin")
        self.browser.find_element(By.NAME, "password").send_keys("admin")
        self.browser.find_element(
            By.CSS_SELECTOR, 'button[type="submit"]'
        ).click()
        WebDriverWait(self.browser, 10).until(
            conditions.presence_of_element_located(
                (By.CSS_SELECTOR, 'a[href="/users/logout"]')
            )
        )
