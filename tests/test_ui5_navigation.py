import pytest
from pages.ui5_home_page import UI5HomePage
class TestUI5Navigation:
    @pytest.fixture(autouse=True)
    def setup(self, page):
        self.ui5_page = UI5HomePage(page)
        self.ui5_page.navigate_to_homepage()

    def test_get_started_button_clickable(self):

        assert self.ui5_page.is_get_started_button_visible(), "Get Started button not visible"

        # Click the button
        self.ui5_page.click_get_started()
        self.ui5_page.page.wait_for_timeout(6000)

        # Verify navigation occurred
        current_url = self.ui5_page.page.url
        assert current_url != self.ui5_page.URL, "Navigation did not occur after clicking Get Started"
        print("✓ Get Started button is clickable and navigates to new page")
        self.ui5_page.take_screenshot("after_get_started_click")

    def test_download_button_clickable(self):
        """Test that Download button is clickable"""
        assert self.ui5_page.is_download_button_visible(), "Download button not visible"

        # Click the button
        self.ui5_page.click_download()
        self.ui5_page.page.wait_for_timeout(6000)

        # Verify navigation occurred
        current_url = self.ui5_page.page.url
        assert current_url != self.ui5_page.URL, "Navigation did not occur after clicking Download"
        print("✓ Download button is clickable and navigates to new page")
        self.ui5_page.take_screenshot("after_download_click")