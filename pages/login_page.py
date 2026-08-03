from pages.base_page import BasePage
from helpers.urls import BASE_URL
from locators.login_page_locators import LoginPageLocators


class LoginPage(BasePage):
    EMAIL_INPUT = LoginPageLocators.EMAIL_INPUT
    PASSWORD_INPUT = LoginPageLocators.PASSWORD_INPUT
    LOGIN_BUTTON = LoginPageLocators.LOGIN_BUTTON
    REGISTER_LINK = LoginPageLocators.REGISTER_LINK

    def open(self):
        self.open_url(f"{BASE_URL}/login")

    def login(self, email, password):
        self.send_keys(self.EMAIL_INPUT, email)
        self.send_keys(self.PASSWORD_INPUT, password)
        self.click_with_js_fallback(self.LOGIN_BUTTON)
