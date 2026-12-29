from playwright.sync_api import expect
from pages.base_page import BasePage
class HomePage(BasePage):
    def __init__(self, page):
         super().__init__(page)
           # Hyperlinks
         self.contact_us_link = "a[href='/contact_us']"
         self.signup_login_link = "a[href='/login']"
         self.cart_link = "li a[href='/view_cart']"
         self.test_cases_link ="li a[href='/test_cases']"
         self.products_link = "a[href='/products']"
         self.subscription_header = "h2:has-text('SUBSCRIPTION')"
         self.subscription_email_input = "input[type='email'][id='susbscribe_email']"
         self.arrow_btn= "button#subscribe"

    def navigate(self,url):
        self.page.goto(url,wait_until="domcontentloaded",timeout=60000)

    def verify_home_page_loaded(self):
        self.verify_text_visible("Home")

    def click_signup_login(self):
        self.click(self.signup_login_link)

    def click_cart_link(self):
        self.click(self.cart_link)

    def click_contact_us_link(self):
             self.click(self.contact_us_link)

    def click_test_cases_link(self):
        self.click(self.test_cases_link)

    def verify_test_cases_page_loaded(self):

     self.logger.info(
        "Verifying Test Cases page loaded"
     )

     assert "/test_cases" in self.page.url

    def click_products_links(self):
        self.click(self.products_link)

    def verify_subscriptions_home_page(self):
        self.logger.info(
            "Verifying Subscriptions section is visible on the Home page"
        )
        self.scroll_to_element(self.subscription_header)
        self.verify_visibility(self.subscription_header)
    def enter_email_for_subscription(self,email):
        self.logger.info(
            f"Entering email for subscription: {email}"
        )
        self.scroll_to_element(self.subscription_email_input)
        self.fill(self.subscription_email_input,email)
        self.click(self.arrow_btn)