from playwright.sync_api import Page

class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.timeout = 30000

    def navigate(self, url):
        self.page.goto(url, wait_until="load", timeout=60000)

    def wait_for_selector(self, selector, timeout=None):
        timeout = timeout or self.timeout
        return self.page.wait_for_selector(selector, timeout=timeout)

    def click(self, selector):
        self.wait_for_selector(selector)
        self.page.click(selector)

    def fill(self, selector, text):
        self.wait_for_selector(selector)
        self.page.fill(selector, text)

    def get_text(self, selector):
        self.wait_for_selector(selector)
        return self.page.text_content(selector)

    def take_screenshot(self, name):
        self.page.screenshot(path=f"screenshots/{name}.png")

    def is_visible(self, selector):
        return self.page.is_visible(selector)