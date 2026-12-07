from playwright.sync_api import expect
import pytest

from data.auth_data import LOGIN_DATA
from pages.auth_page import LoginPage
from utils.config import URL_PROD

@pytest.fixture
def login(home):
    login = LoginPage(home)
    login.click_button_signup_login()
    login.close_ads_if_visible()
    expect(login.verify_login_page()).to_be_visible()
    login.fill_email(LOGIN_DATA["valid_user"]["email"])
    login.fill_password(LOGIN_DATA["valid_user"]["password"])
    login.click_button_login()
    login.close_ads_if_visible()
    expect(login.verify_logged_in(LOGIN_DATA["valid_user"]["username"])).to_be_visible()
    return home