class LoginLocator:
    button_close_ads = ("Close", True)  #page.locator("#dismiss-button-element").get_by_text("Close", exact=True)
    home_element = ("heading", "Full-Fledged practice website for Automation Engineers", True) #page.get_by_role("heading", name="Full-Fledged practice website for Automation Engineers", exact=True)
    # button_signup_login = ("a[href='/login']")
    button_signup_login = ("Signup / Login", True) # page.get_by_text("Signup / Login", exact=True)
    banner_login = ("heading", "Login to your account", True) # page.get_by_role("heading", name="Login to your account", exact=True)
    input_email_login = "login-email" # page.get_by_test_id("login-email")
    input_password_login = "login-password" # page.get_by_test_id("login-password")
    button_login = "login-button" # page.get_by_test_id("login-button")
    banner_username = ("Logged in as", True) #page.get_by_text("Logged in as Zefa", exact=True)
    button_delete_account = ("link", "Delete Account", True) #page.get_by_role("link", name="Delete Account", exact=True)
    # banner_account_deleted = 

class LogoutLocator:
	button_logout = ("Logout", True) #page.get_by_role("listitem").filter(has_text="Logout").get_by_text("Logout", exact=True)


