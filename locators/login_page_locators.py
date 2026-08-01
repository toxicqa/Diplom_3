from selenium.webdriver.common.by import By


class LoginPageLocators:
    EMAIL_INPUT = (By.XPATH, "//input[@type='text' or @name='name' or @placeholder='E-mail']")
    PASSWORD_INPUT = (By.XPATH, "//input[@type='password' or @name='Пароль' or @placeholder='Пароль']")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти' or contains(text(), 'Войти')]")
    REGISTER_LINK = (By.XPATH, "//a[contains(@href, '/register') or text()='Зарегистрироваться']")
