from pages.account_information import AccountInformationPage
from pages.home_page import HomePage
from pages.auth_page import AuthPage
from utils.config import Config
from testdata.user_data import get_user_data
from utils.secrets import Secrets
def test_signup(page):
    home_page = HomePage(page)
    auth_page = AuthPage(page)
    account_info_page = AccountInformationPage(page)
    home_page.navigate(Config.BASE_URL)
    user_data = get_user_data()
    home_page.verify_home_page_loaded()
    home_page.click_signup_login()
    auth_page.verify_user_signup_section_visible()
    auth_page.signup(user_data["name"], user_data["email"])
    account_info_page.create_account(user_data)

def test_signup_with_duplicate_email(page):
    home_page = HomePage(page)
    auth_page = AuthPage(page)
    user_data = get_user_data()
    home_page.navigate(Config.BASE_URL)
    home_page.verify_home_page_loaded()
    home_page.click_signup_login()
    auth_page.verify_user_signup_section_visible()
    auth_page.signup(user_data["name"], Secrets.EMAIL)
    auth_page.verify_duplicate_email_error()
  

    