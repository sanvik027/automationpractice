
from utils.config import Config

def test_test_case_page_navigation(home_page):
    home_page.click_test_cases_link()
    home_page.verify_test_cases_page_loaded()
    
    