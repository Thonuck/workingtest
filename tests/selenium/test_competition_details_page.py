import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from tests.selenium.pages.authentication_page import AuthenticationPage
from tests.selenium.pages.competition_details_page import CompetitionDetailsPage
from tests.selenium.pages.competitions_page import CompetitionsPage


def open_first_competition(browser, selenium_base_url):
    overview = CompetitionsPage(browser, selenium_base_url).open()
    if not overview.competition_cards:
        pytest.skip("Create a competition to run details-page browser tests.")
    overview.open_first_competition()
    return CompetitionDetailsPage(browser).wait_until_loaded()


def test_competition_details_shows_information_and_public_results_link(
    browser, selenium_base_url
):
    details = open_first_competition(browser, selenium_base_url)

    assert details.title
    assert details.has_link_with_prefix("/react")
    assert details.has_link_with_prefix("/exercises/results/")
    assert not details.has_link_with_prefix("/exercises/wt/")
    assert not details.has_link_with_prefix("/starters/")


def test_admin_can_access_management_handoffs(browser, selenium_base_url):
    AuthenticationPage(browser, selenium_base_url).sign_in_as_admin()
    details = open_first_competition(browser, selenium_base_url)
    competition_id = browser.current_url.rsplit("/", 1)[-1]
    WebDriverWait(browser, 10).until(
        lambda _: details.has_link_with_prefix("/exercises/wt/")
    )

    assert details.has_link(f"/exercises/wt/{competition_id}")
    assert details.has_link(f"/starters/{competition_id}")
