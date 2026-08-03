from selenium.webdriver.common.by import By


class MainPageLocators:
    # Навигация
    CONSTRUCTOR_LINK = (By.XPATH, "//p[text()='Конструктор']/ancestor::a")
    ORDER_FEED_LINK = (By.XPATH, "//p[contains(text(),'Лента')]/ancestor::a")
    PERSONAL_ACCOUNT = (By.XPATH, "//p[text()='Личный Кабинет']/ancestor::a")

    # Ингредиенты
    INGREDIENT = (By.XPATH, "//a[contains(@href, '/ingredient/')]")
    INGREDIENT_NAME = (By.XPATH, ".//p[contains(@class, 'name') or contains(@class, 'text')]")
    COUNTER = (By.XPATH, ".//p[contains(@class, 'counter') or contains(@class, 'Counter')]")

    # Конструктор (корзина)
    CONSTRUCTOR_AREA = (By.XPATH, "//ul[contains(@class, 'BurgerConstructor') or contains(@class, 'constructor')]")
    BUN_TOP = (By.XPATH, "//div[contains(@class, 'constructor-element_pos_top') or contains(text(), 'верх')]")
    ORDER_BUTTON = (By.XPATH, "//button[contains(text(), 'Оформить заказ') or contains(text(), 'оформить')]")

    # Модалка ингредиента
    MODAL = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened') or contains(@class, 'modal_opened')]")
    MODAL_TITLE = (By.XPATH, "//h2[contains(text(), 'Детали') or contains(@class, 'title')]")
    MODAL_CLOSE = (By.XPATH, "//button[contains(@class, 'Modal_modal__close') or contains(@class, 'close') or @type='button'][1]")

    # Модалка заказа
    ORDER_MODAL = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]")
    ORDER_NUMBER = (By.XPATH, "//h2[contains(@class, 'title') or contains(@class, 'digits') or contains(@class, 'number')]")
    ORDER_MODAL_CLOSE = (By.XPATH, "//button[contains(@class, 'Modal_modal__close') or contains(@class, 'close')]")
