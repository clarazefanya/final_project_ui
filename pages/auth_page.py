from locators.auth_locator import LoginLocator, LogoutLocator

class LoginPage:
	# init browser
    def __init__(self, page):
        self.page = page
    
    # close ads jika ada
    def close_ads_if_visible(self):
        close_button = self.page.locator("#card").get_by_text(LoginLocator.button_close_ads[0], exact=LoginLocator.button_close_ads[1])
        if close_button.count() > 0:
            close_button.click()

    # Verify home page
    def verify_home_page(self):
        return self.page.get_by_role(LoginLocator.home_element[0], name=LoginLocator.home_element[1], exact=LoginLocator.home_element[2])
    
    # Click on 'Signup / Login' button
    def click_button_signup_login(self):
        self.page.get_by_text(LoginLocator.button_signup_login[0], exact= LoginLocator.button_signup_login[1]).click()	

    # Verify 'Login to your account'   
    def verify_login_page(self):
        return self.page.get_by_role(LoginLocator.banner_login[0], name=LoginLocator.banner_login[1], exact=LoginLocator.banner_login[2])
    
    # Enter email address
    def fill_email(self, email):
     self.page.get_by_test_id(LoginLocator.input_email_login).fill(email)
    
    # Enter password
    def fill_password(self, password):
        self.page.get_by_test_id(LoginLocator.input_password_login).fill(password)
        
    # click login button            
    def click_button_login(self):
        self.page.get_by_test_id(LoginLocator.button_login).click()
        
    # Verify 'Logged in as username'
    def verify_logged_in(self, username):
        return self.page.get_by_text(f"{LoginLocator.banner_username[0]} {username}", exact=LoginLocator.banner_username[1])
    
    # Verify error 'Your email or password is incorrect!'   
    def error_message(self):
        return self.page.get_by_text("Your email or password is incorrect!")
    
    # Click 'Delete Account' button
    def click_button_delete_account(self):
        self.page.get_by_role(LoginLocator.button_delete_account[0], name=LoginLocator.button_delete_account[1], exact=LoginLocator.button_delete_account[2]).click()
      
    # Verify 'ACCOUNT DELETED!'   
    def verify_account_deleted(self):
        return self.page.get_by_text("ACCOUNT DELETED!")


class LogoutPage:
	# init browser
    def __init__(self, page):
        self.page = page
        
    # Click 'Logout' button
    def click_button_logout(self):
        self.page.get_by_role("listitem").filter(has_text="Logout").get_by_text(LogoutLocator.button_logout[0], exact=LogoutLocator.button_logout[1]).click()
    
    # Verify that user is navigated to login page
    def verify_login_page(self):
        return self.page.get_by_role(LoginLocator.banner_login[0], name=LoginLocator.banner_login[1], exact=LoginLocator.banner_login[2])
