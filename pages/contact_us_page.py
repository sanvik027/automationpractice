from pages.base_page import BasePage
class ContactUsPage(BasePage):
     def __init__(self, page):
         super().__init__(page)
 
         # Contact Us Section
         self.name_input = "input[data-qa='name']"
         self.email_input = "input[data-qa='email']"
         self.subject_input = "input[data-qa='subject']"
         self.message_textarea = "textarea[data-qa='message']"
         self.choose_file_btn = "input[type='file'][name='upload_file']"
         self.submit_btn ="input[data-qa='submit-button']"
         self.success_message = "Success! Your details have been submitted successfully."
         self.success_message_locator = "div.status"
         self.home_link = "div#form-section a"

     def verify_contact_us_page_loaded(self):
            self.verify_text_visible("GET IN TOUCH")

     def fill_contact_us_form(self, name, email, subject, message):
            self.fill(self.name_input, name)
            self.fill(self.email_input, email)
            self.fill(self.subject_input, subject)
            self.fill(self.message_textarea, message)
     def upload_attachment(self, file_path):
            self.upload_file(self.choose_file_btn, file_path)
     def submit_contact_us_form(self):
           self.page.once("dialog", lambda dialog: dialog.accept())
           self.click(self.submit_btn)
     def verify_contact_us_success_message(self):
           self.scroll_to_element(self.success_message_locator)
           self.verify_visibility(self.success_message_locator)
     def navigate_to_home(self):
           self.click(self.home_link)
            
         