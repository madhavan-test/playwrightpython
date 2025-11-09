import pytest
from pages.ui5_home_page import UI5HomePage
class TestUI5HomePage:
    @pytest.fixture(autouse=True)
    def setup(self, page):
        self.ui5_page = UI5HomePage(page)
        self.ui5_page.navigate_to_homepage()
    def test_get_started_button_visible(self):
        """Test that Get Started with UI5 button is visible"""
        assert self.ui5_page.is_get_started_button_visible(), "Get Started button not visible"
        print("✓ Get Started with UI5 button is visible")
        self.ui5_page.take_screenshot("get_started_button")
    def test_download_button_visible(self):
        """Test that Download button is visible"""
        assert self.ui5_page.is_download_button_visible(), "Download button not visible"
        print("✓ Download button is visible")
        self.ui5_page.take_screenshot("download_button")
    def test_powerful_development_section_visible(self):
        """Test that Powerful Development Concepts section is visible"""
        assert self.ui5_page.is_powerful_development_section_visible(), "Powerful Development section not visible"
        print("✓ Powerful Development Concepts section is visible")
        self.ui5_page.take_screenshot("development_section")
    def test_responsive_feature_visible(self):
        """Test that Responsive feature is visible"""
        assert self.ui5_page.is_responsive_feature_visible(), "Responsive feature not visible"
        print("✓ Responsive Across Browsers and Devices feature is visible")
        self.ui5_page.take_screenshot("responsive_feature")
    def test_all_homepage_elements(self):
        """Test all required homepage elements in one test"""
        # Test Get Started button
        assert self.ui5_page.is_get_started_button_visible(), "Get Started button not found"
        print("✓ Get Started with UI5 button is visible")
        # Test Download button
        assert self.ui5_page.is_download_button_visible(), "Download button not found"
        print("✓ Download button is visible")
        # Test Powerful Development Concepts section
        assert self.ui5_page.is_powerful_development_section_visible(), "Development section not found"
        print("✓ Powerful Development Concepts section is visible")
        # Test Responsive feature
        assert self.ui5_page.is_responsive_feature_visible(), "Responsive feature not found"
        print("✓ Responsive Across Browsers and Devices feature is visible")
        self.ui5_page.take_screenshot("all_homepage_elements")
        print("✓ All homepage elements test completed successfully")