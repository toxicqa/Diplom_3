from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException


class BasePage:
    def __init__(self, driver, timeout=15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        self.actions = ActionChains(driver)

    def open_url(self, url):
        self.driver.get(url)

    def find(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_all(self, locator):
        self.wait.until(EC.presence_of_element_located(locator))
        return self.driver.find_elements(*locator)

    def find_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def click(self, locator):
        self.find_clickable(locator).click()

    def js_click(self, element):
        self.driver.execute_script("arguments[0].click();", element)

    def click_with_js_fallback(self, locator):
        element = self.find_clickable(locator)
        try:
            element.click()
        except Exception:
            self.js_click(element)

    def get_text(self, locator):
        return self.find(locator).text

    def is_visible(self, locator, timeout=5):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def is_not_visible(self, locator, timeout=5):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.invisibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def send_keys(self, locator, text):
        field = self.find(locator)
        field.clear()
        field.send_keys(text)

    def execute_script(self, script, *args):
        return self.driver.execute_script(script, *args)

    def wait_for_url_contains(self, text, timeout=10):
        WebDriverWait(self.driver, timeout).until(EC.url_contains(text))

    def url_contains(self, text):
        return text in self.driver.current_url

    def remove_modal_overlays(self):
        self.execute_script(
            "document.querySelectorAll('[class*=\"Modal_modal_overlay\"]').forEach(e => e.remove());"
        )

    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    def wait_until(self, condition, timeout=15):
        return WebDriverWait(self.driver, timeout).until(condition)
