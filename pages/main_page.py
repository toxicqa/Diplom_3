from pages.base_page import BasePage
from helpers.urls import BASE_URL
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):
    # Локаторы вынесены в locators/main_page_locators.py,
    # здесь только ссылки на них для удобства использования в методах страницы.
    CONSTRUCTOR_LINK = MainPageLocators.CONSTRUCTOR_LINK
    ORDER_FEED_LINK = MainPageLocators.ORDER_FEED_LINK
    PERSONAL_ACCOUNT = MainPageLocators.PERSONAL_ACCOUNT

    INGREDIENT = MainPageLocators.INGREDIENT
    INGREDIENT_NAME = MainPageLocators.INGREDIENT_NAME
    COUNTER = MainPageLocators.COUNTER

    CONSTRUCTOR_AREA = MainPageLocators.CONSTRUCTOR_AREA
    BUN_TOP = MainPageLocators.BUN_TOP
    ORDER_BUTTON = MainPageLocators.ORDER_BUTTON

    MODAL = MainPageLocators.MODAL
    MODAL_TITLE = MainPageLocators.MODAL_TITLE
    MODAL_CLOSE = MainPageLocators.MODAL_CLOSE

    ORDER_MODAL = MainPageLocators.ORDER_MODAL
    ORDER_NUMBER = MainPageLocators.ORDER_NUMBER
    ORDER_MODAL_CLOSE = MainPageLocators.ORDER_MODAL_CLOSE

    def open(self):
        self.driver.get(BASE_URL)
        self.find(self.CONSTRUCTOR_LINK)  # ждём загрузки

    def click_constructor(self):
        self.click(self.CONSTRUCTOR_LINK)

    def click_order_feed(self):
        self.click(self.ORDER_FEED_LINK)

    def click_personal_account(self):
        self.click(self.PERSONAL_ACCOUNT)

    def get_ingredients(self):
        return self.find_all(self.INGREDIENT)

    def click_ingredient_by_index(self, index=0):
        ingredients = self.get_ingredients()
        if index < len(ingredients):
            ingredients[index].click()
            return True
        return False

    def is_modal_open(self):
        return self.is_visible(self.MODAL)

    def close_modal(self):
        # Пробуем несколько вариантов крестика
        try:
            close_btns = self.driver.find_elements(*self.MODAL_CLOSE)
            for btn in close_btns:
                if btn.is_displayed():
                    btn.click()
                    break
        except Exception:
            # Fallback — клик по оверлею
            self.driver.execute_script(
                "document.querySelector('section[class*=Modal]')?.querySelector('button')?.click()"
            )
        self.is_not_visible(self.MODAL)

    def get_counter_value(self, ingredient_element):
        try:
            counter = ingredient_element.find_element(*self.COUNTER)
            text = counter.text.strip()
            return int(text) if text.isdigit() else 0
        except Exception:
            return 0

    def add_ingredient_by_drag_and_drop(self, index=1):
        """Добавляет ингредиент (не булку) перетаскиванием в конструктор."""
        ingredients = self.get_ingredients()
        if len(ingredients) <= index:
            index = 0
        source = ingredients[index]
        target = self.find(self.CONSTRUCTOR_AREA)
        self.drag_and_drop(source, target)
        return source

    def add_bun_and_filling(self):
        """Добавляет булку + начинку (минимальный заказ)."""
        ingredients = self.get_ingredients()
        # Обычно первые — булки, дальше соусы/начинки
        if len(ingredients) >= 3:
            bun = ingredients[0]
            filling = ingredients[3] if len(ingredients) > 3 else ingredients[2]
            target = self.find(self.CONSTRUCTOR_AREA)
            self.drag_and_drop(bun, target)
            self.drag_and_drop(filling, target)
            return True
        return False

    def click_order_button(self):
        self.click(self.ORDER_BUTTON)

    def get_order_number_from_modal(self):
        """Ждёт появления модалки заказа и возвращает номер."""
        self.find(self.ORDER_MODAL)
        # Номер обычно крупный
        number_el = self.wait.until(
            lambda d: d.find_element(*self.ORDER_NUMBER)
        )
        text = number_el.text.strip()
        # Убираем всё кроме цифр
        digits = "".join(c for c in text if c.isdigit())
        return digits if digits else text

    def close_order_modal(self):
        try:
            self.click(self.ORDER_MODAL_CLOSE)
        except Exception:
            pass
