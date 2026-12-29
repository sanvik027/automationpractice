from pages.base_page import BasePage
from utils.secrets import Secrets

class AuthPage(BasePage):
    def __init__(self, page):
        super().__init__(page)

      

        # Login Section
        self.email = "input[data-qa='login-email']"
        self.password = "input[data-qa='login-password']"
        self.login_button = "button[data-qa='login-button']"

        # Signup Section
        self.signup_name = "input[data-qa='signup-name']"
        self.signup_email = "input[data-qa='signup-email']"
        self.signup_button = "button[data-qa='signup-button']"
        self.signup_duplicate_email_error = "input[name='form_type'][value='signup']"

        # Logout Section
        self.logout_button = "a[href='/logout']"
        

    def verify_login_section_visible(self):
            self.verify_text_visible("Login to your account")

    def verify_user_signup_section_visible(self):
          self.verify_text_visible("New User Signup!")
        
    def login(self, email, password):

        self.fill(self.email, email)

        self.fill(self.password, password)

        self.click(self.login_button)

    def verify_user_logged_in(self):

            self.verify_text_visible("Logged in as")

    def verify_invalid_login_message(self):
         self.verify_text_visible("Your email or password is incorrect!")

    def signup(self, name, email):

        self.fill(self.signup_name, name)

        self.fill(self.signup_email, email)

        self.click(self.signup_button)

    def verify_duplicate_email_error(self):
         self.verify_text_visible("Email Address already exist!")

   

    def logout(self):
        self.click(self.logout_button)
         

    