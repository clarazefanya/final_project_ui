from pages.auth_page import LoginPage
from data.auth_data import LOGIN_DATA
from utils.config import URL_PROD
from playwright.sync_api import expect

# Test Case 2: Login User with correct email and password
def test_login_user_with_correct_email_and_password(page):
    # 1. Launch browser
    login = LoginPage(page)
    # 2. Navigate to url
    page.goto(URL_PROD)
    # 3. Verify that home page is visible successfully
    # jika muncul ads, klik button close ads terlebih dahulu
    login.close_ads_if_visible()
    expect(login.verify_home_page()).to_be_visible()
    # 4. Click on 'Signup / Login' button
    login.click_button_signup_login()
    # 5. Verify 'Login to your account' is visible
    login.close_ads_if_visible()
    expect(login.verify_login_page()).to_be_visible()
    # 6. Enter correct email address and password
    login.fill_email(LOGIN_DATA["valid_user"]["email"])
    login.fill_password(LOGIN_DATA["valid_user"]["password"])
    # 7. Click 'login' button
    login.click_button_login()
    # 8. Verify that 'Logged in as username' is visible
    login.close_ads_if_visible()
    expect(login.verify_logged_in(LOGIN_DATA["valid_user"]["username"])).to_be_visible()

# Test Case 3: Login User with incorrect email and password
def test_login_user_with_correct_email_incorrect_password(page):
    # 1. Launch browser
    login = LoginPage(page)
    # 2. Navigate to url
    page.goto(URL_PROD)
    # 3. Verify that home page is visible successfully
    login.close_ads_if_visible()
    expect(login.verify_home_page()).to_be_visible()
    # 4. Click on 'Signup / Login' button
    login.click_button_signup_login()
    # 5. Verify 'Login to your account' is visible
    login.close_ads_if_visible()
    expect(login.verify_login_page()).to_be_visible()
    # 6. Enter incorrect email address and password
    login.fill_email(LOGIN_DATA["valid_email_invalid_password"]["email"])
    login.fill_password(LOGIN_DATA["valid_email_invalid_password"]["password"])
    # 7. Click 'login' button
    login.click_button_login()
    # 8. Verify error 'Your email or password is incorrect!' is visible
    expect(login.error_message()).to_be_visible()
    
def test_login_user_with_incorrect_email_correct_password(page):
    # 1. Launch browser
    login = LoginPage(page)
    # 2. Navigate to url
    page.goto(URL_PROD)
    # 3. Verify that home page is visible successfully
    login.close_ads_if_visible()
    expect(login.verify_home_page()).to_be_visible()
    # 4. Click on 'Signup / Login' button
    login.click_button_signup_login()
    # 5. Verify 'Login to your account' is visible
    login.close_ads_if_visible()
    expect(login.verify_login_page()).to_be_visible()
    # 6. Enter incorrect email address and password
    login.fill_email(LOGIN_DATA["invalid_email_valid_password"]["email"])
    login.fill_password(LOGIN_DATA["invalid_email_valid_password"]["password"])
    # 7. Click 'login' button
    login.click_button_login()
    # 8. Verify error 'Your email or password is incorrect!' is visible
    expect(login.error_message()).to_be_visible()