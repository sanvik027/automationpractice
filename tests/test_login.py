
from pages.auth_page import AuthPage
from utils.secrets import Secrets
from utils.yaml_reader import read_yaml
import pytest
LOGIN_DATA = read_yaml("testdata", "login_data.yaml")["login_data"]
@pytest.mark.parametrize(
        "login_data",
        LOGIN_DATA,
        ids =[data["scenario"] for data in LOGIN_DATA]
)
def test_login_logout(home_page,login_data):
    auth_page = AuthPage(home_page.page)
    home_page.click_signup_login()
    auth_page.verify_login_section_visible()

    email =(Secrets.EMAIL if login_data["email"] == "valid" else login_data["email"])
    password =(Secrets.PASSWORD if login_data["password"] == "valid" else login_data["password"])
    
    auth_page.login(email,password)
    if login_data["expected"]:
        auth_page.verify_user_logged_in()
        auth_page.logout()
        auth_page.verify_login_section_visible()


    else:
        auth_page.verify_invalid_login_message()
        



