from pages.base_page import BasePage
from helpers.urls import BASE_URL
from locators.login_page_locators import LoginPageLocators


class LoginPage(BasePage):
    EMAIL_INPUT = LoginPageLocators.EMAIL_INPUT
    PASSWORD_INPUT = LoginPageLocators.PASSWORD_INPUT
    LOGIN_BUTTON = LoginPageLocators.LOGIN_BUTTON
    REGISTER_LINK = LoginPageLocators.REGISTER_LINK

    def open(self):
        self.driver.get(f"{BASE_URL}/login")

    def login(self, email, password):
        email_field = self.find(self.EMAIL_INPUT)
        email_field.clear()
        email_field.send_keys(email)

        password_field = self.find(self.PASSWORD_INPUT)
        password_field.clear()
        password_field.send_keys(password)

        button = self.find_clickable(self.LOGIN_BUTTON)
        try:
            button.click()
        except Exception:
            # Firefox: оверлей модалки может перехватывать клик
            self.driver.execute_script("arguments[0].click();", button)
