
from testdata.contact_us_data import get_contact_us_data
from pages.contact_us_page import ContactUsPage
from utils.config import Config
def test_contact_us_form_submission(home_page):
    contact_us_page = ContactUsPage(home_page.page)
  

    # Click on the "Contact Us" link
    home_page.click_contact_us_link()

    # Verify that the "Contact Us" page is loaded
    contact_us_page.verify_contact_us_page_loaded()

    # Fill out the contact form with test data
    contact_us_data = get_contact_us_data()
    contact_us_page.fill_contact_us_form(
        name=contact_us_data["name"],
        email=contact_us_data["email"],
        subject=contact_us_data["subject"],
        message=contact_us_data["message"]
    )

    # upload the attachment
    contact_us_page.upload_attachment( "test_files/samplefile.txt")
    # submit button click
    contact_us_page.submit_contact_us_form()
    # verify success message
    contact_us_page.verify_contact_us_success_message()
    # Navigate back to the home page
    contact_us_page.navigate_to_home()
    # verify that the home page is loaded
    home_page.verify_home_page_loaded()