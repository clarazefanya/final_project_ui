from playwright.sync_api import expect

from pages.auth_page import LogoutPage

# Test Case 4: Logout User
def test_logout_user(login):
    # fixture login (step 1-8)
    logout = LogoutPage(login)
    # 9. Click 'Logout' button
    logout.click_button_logout()
    # 10. Verify that user is navigated to login page
    expect(login).to_have_url("https://automationexercise.com/login")
    expect(logout.verify_login_page()).to_be_visible()
    
    