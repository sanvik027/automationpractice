from pages.cart_page import CartPage
from utils.email_generator import generate_email


def test_subscription_in_cart_page(home_page):
    cart_page = CartPage(home_page.page)

    home_page.click_cart_link()
    cart_page.verify_cart_page_loaded()
    cart_page.verify_subscription_section_visible()
    cart_page.subscribe_with_email(generate_email())
    cart_page.verify_subscription_success_message()
