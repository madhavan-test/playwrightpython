from .base_page import BasePage
class UI5HomePage(BasePage):
    URL = "https://ui5.sap.com/#/"
    # Selectors for homepage elements
    GET_STARTED_BUTTON = "//bdi[text()='Get Started with UI5']"
    DOWNLOAD_BUTTON = "//bdi[text()='Download']"
    POWERFUL_DEVELOPMENT_SECTION = "//span[text()='Powerful Development Concepts']"
    RESPONSIVE_FEATURE = "//span[text()='Responsive Across Browsers and Devices']"

    def __init__(self, page):
        super().__init__(page)
    def navigate_to_homepage(self):
        self.navigate(self.URL)
        self.page.wait_for_timeout(5000)
    def click_get_started(self):
        self.click(self.GET_STARTED_BUTTON)
    def click_download(self):
        self.click(self.DOWNLOAD_BUTTON)
    def is_get_started_button_visible(self):
        return self.is_visible(self.GET_STARTED_BUTTON)
    def is_download_button_visible(self):
        return self.is_visible(self.DOWNLOAD_BUTTON)
    def is_powerful_development_section_visible(self):
        # Scroll to section first
        self.page.mouse.wheel(0, 500)
        self.page.wait_for_timeout(2000)
        return self.is_visible(self.POWERFUL_DEVELOPMENT_SECTION)
    def is_responsive_feature_visible(self):
        self.page.mouse.wheel(0, 600)
        self.page.wait_for_timeout(2000)
        return self.is_visible(self.RESPONSIVE_FEATURE)
    def get_page_title(self):
        return self.page.title()