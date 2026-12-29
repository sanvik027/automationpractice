from pages.base_page import BasePage
from testdata.user_data import get_user_data
class AccountInformationPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        # Account Information Section Locators:
        self.account_information_text = "Enter Account Information"
        self.gender = "input[name='title'][id='id_gender1']"
        self.password ="input[data-qa='password']"
        self.day = "select[data-qa='days']"
        self.month = "select[data-qa='months']"
        self.year = "select[data-qa='years']"
        self.newsletter_checkbox = "input[name='newsletter']"
        self.special_offers_checkbox = "input[name='optin']"
        self.first_name = "input[data-qa='first_name']"
        self.last_name = "input[data-qa='last_name']"
        self.company = "input[data-qa='company']"
        self.address1 = "input[data-qa='address']"
        self.address2 = "input[data-qa='address2']"
        self.country = "select[data-qa='country']"
        self.state = "input[data-qa='state']"
        self.city = "input[data-qa='city']"
        self.zipcode = "input[data-qa='zipcode']"
        self.mobile_number = "input[data-qa='mobile_number']"
        self.create_account_button = "button[data-qa='create-account']"
        self.account_created = "h2[data-qa='account-created']"

    #create account :
    def create_account(self, user_data):
        self.verify_text_visible(self.account_information_text)
        self.click(self.gender)
        self.fill(self.password, user_data["password"])
        self.select_dropdown(self.day, user_data["day"])
        self.select_dropdown(self.month,user_data["month"])

        self.select_dropdown(self.year, user_data["year"])
        self.check_checkbox(self.newsletter_checkbox)
        self.check_checkbox(self.special_offers_checkbox)
        self.fill(self.first_name, user_data["first_name"])
        self.fill(self.last_name, user_data["last_name"])
        self.fill(self.company, user_data["company"])
        self.fill(self.address1, user_data["address1"])
        self.fill(self.address2, user_data["address2"])
        self.select_dropdown(self.country, user_data["country"])
        self.fill(self.state, user_data["state"])
        self.fill(self.city, user_data["city"])
        self.fill(self.zipcode, user_data["zipcode"])
        self.fill(self.mobile_number, user_data["mobile_number"])
        self.click(self.create_account_button)
        self.verify_visibility(self.account_created)





     