from playwright.sync_api import expect
from utils.logger import get_logger

class BasePage:
    def __init__(self, page):
        self.page = page
        self.logger = get_logger()

    def click(self, locator):
        self.logger.info(f"Clicking on locator: {locator}")
        self.page.locator(locator).click()

    def fill(self, locator, text):
        self.logger.info(f"Filling locator: {locator}")
        self.page.locator(locator).fill(text)

    def verify_visibility(self, locator):
        self.logger.info(f"Verifying visibility of locator: {locator}")
        expect(self.page.locator(locator)).to_be_visible()

    def verify_text_visible(self, text):
        self.logger.info(f"Verifying text visible: {text}")

        expect(
            self.page.get_by_text(text)
        ).to_be_visible()

    def select_dropdown(self, locator, option):
        self.logger.info(f"Selecting option: {option} from locator: {locator}")
        self.page.locator(locator).select_option(option)

    def check_checkbox(self,locator):
        self.logger.info(f"Checking checkbox: {locator}")
        self.page.locator(locator).check()

    def get_text(self,locator):
        self.logger.info(f"Getting text from locator: {locator}")
        return self.page.locator(locator).text_content()

    def upload_file(self,locator,file_path):
        self.logger.info(f"Uploading file: {file_path} to locator: {locator}")
        self.page.locator(locator).set_input_files(file_path)

    def scroll_to_element(self, locator):

        self.logger.info(
        f"Scrolling to locator: {locator}"
    )

        self.page.locator(
        locator
    ).scroll_into_view_if_needed()

    def get_locator_count(self,locator):
        
         count = self.page.locator(locator).count()
         self.logger.info(f"Getting count of locator: {locator} - Count: {count}")
         return count

    def get_all_texts(self, locator):

        texts = self.page.locator(
        locator
     ).all_text_contents()

        self.logger.info(
        f"Retrieved {len(texts)} items"
    )

        return texts

    def hover_over_element(self, locator):
        self.logger.info(f"Hovering over locator: {locator}")
        self.page.locator(locator).hover()