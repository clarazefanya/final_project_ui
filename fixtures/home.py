from playwright.sync_api import expect
import pytest

from fixtures import login
from pages.auth_page import LoginPage
from utils.config import URL_PROD


@pytest.fixture
def home(page):
    home = LoginPage(page)
    page.goto(URL_PROD)
    home.close_ads_if_visible()
    expect(home.verify_home_page()).to_be_visible()

    return page