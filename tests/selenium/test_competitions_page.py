from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from tests.selenium.pages.authentication_page import AuthenticationPage
from tests.selenium.pages.competitions_page import CompetitionsPage


def test_competitions_page_loads_and_filters_results(browser, selenium_base_url):
    page = CompetitionsPage(browser, selenium_base_url).open()
    original_cards = page.competition_cards

    if not original_cards:
        assert page.empty_state
        assert "Noch keine Wettbewerbe" in browser.find_element(
            By.TAG_NAME, "main"
        ).text
        return

    first_name = original_cards[0].find_element(
        By.CSS_SELECTOR, "h3"
    ).text
    page.search(first_name)
    WebDriverWait(browser, 10).until(
        lambda _: (
            bool(page.competition_cards)
            and all(
                first_name.lower() in card.text.lower()
                for card in page.competition_cards
            )
        )
    )
    assert all(
        first_name.lower() in card.text.lower()
        for card in page.competition_cards
    )

    page.search("no competition can have this name")
    WebDriverWait(browser, 10).until(lambda _: bool(page.empty_state))
    assert not page.competition_cards
    assert "Keine Treffer" in browser.find_element(By.TAG_NAME, "main").text


def test_competitions_page_limits_create_action_to_admin(browser, selenium_base_url):
    page = CompetitionsPage(browser, selenium_base_url).open()
    assert not page.create_button

    AuthenticationPage(browser, selenium_base_url).sign_in_as_admin()
    page.open()
    WebDriverWait(browser, 10).until(lambda _: bool(page.create_button))
    assert page.create_button
