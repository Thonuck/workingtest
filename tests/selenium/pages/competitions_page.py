from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as conditions
from selenium.webdriver.support.ui import WebDriverWait


class CompetitionsPage:
    path = "/react/"

    def __init__(self, browser, base_url):
        self.browser = browser
        self.base_url = base_url.rstrip("/")

    def open(self):
        self.browser.get(f"{self.base_url}{self.path}")
        WebDriverWait(self.browser, 10).until(
            conditions.visibility_of_element_located(
                (By.CSS_SELECTOR, 'section[aria-labelledby="competition-heading"]')
            )
        )
        WebDriverWait(self.browser, 10).until(
            lambda browser: (
                browser.find_elements(By.CSS_SELECTOR, "article.competition-card")
                or browser.find_elements(By.CSS_SELECTOR, ".empty-state")
                or browser.find_elements(By.CSS_SELECTOR, ".feedback-error")
            )
        )
        return self

    @property
    def search_input(self):
        return self.browser.find_element(By.CSS_SELECTOR, 'input[type="search"]')

    @property
    def empty_state(self):
        return self.browser.find_elements(By.CSS_SELECTOR, ".empty-state")

    @property
    def competition_cards(self):
        return self.browser.find_elements(By.CSS_SELECTOR, "article.competition-card")

    @property
    def create_button(self):
        return self.browser.find_elements(
            By.XPATH, "//a[contains(., 'Wettbewerb erstellen')]"
        )

    def search(self, query):
        self.search_input.clear()
        self.search_input.send_keys(query)

    def open_first_competition(self):
        if not self.competition_cards:
            raise AssertionError("There are no competitions to open.")
        self.competition_cards[0].find_element(
            By.CSS_SELECTOR, "h3 a"
        ).click()
