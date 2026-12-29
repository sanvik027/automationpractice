
from utils.config import Config
from testdata.contact_us_data import get_contact_us_data

def test_home_page_subscription_section(home_page):

    home_page.verify_subscriptions_home_page()
    home_page_data = get_contact_us_data()
    home_page.enter_email_for_subscription(home_page_data["email"])
    
