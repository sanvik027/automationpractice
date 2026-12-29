from pages.base_page import BasePage


class CartPage(BasePage):
    def __init__(self, page):
        super().__init__(page)

        self.subscription_header = "#footer h2"
        self.subscription_email_input = "#susbscribe_email"
        self.subscribe_button = "#subscribe"
        self.subscription_success_message = "#success-subscribe"

    def verify_cart_page_loaded(self):
        self.logger.info("Verifying Cart page loaded")
        assert "/view_cart" in self.page.url
        self.verify_text_visible("Shopping Cart")

    def verify_subscription_section_visible(self):
        self.logger.info("Verifying Subscription section is visible on the Cart page")
        self.scroll_to_element(self.subscription_header)
        self.verify_visibility(self.subscription_header)

    def subscribe_with_email(self, email):
        self.logger.info("Submitting Cart page subscription")
        self.scroll_to_element(self.subscription_email_input)
        self.fill(self.subscription_email_input, email)
        self.click(self.subscribe_button)

    def verify_subscription_success_message(self):
        self.verify_visibility(self.subscription_success_message)
        self.verify_text_visible("You have been successfully subscribed!")
