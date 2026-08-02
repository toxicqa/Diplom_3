import time
from pages.base_page import BasePage
from helpers.urls import BASE_URL
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):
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
        self.find(self.CONSTRUCTOR_LINK)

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
        try:
            close_btns = self.driver.find_elements(*self.MODAL_CLOSE)
            for btn in close_btns:
                if btn.is_displayed():
                    btn.click()
                    break
        except Exception:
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

    def _js_drag_and_drop(self, source, target):
        """Надёжный drag-and-drop для React."""
        script = """
        function simulateDragDrop(sourceNode, destinationNode) {
            var dataTransfer = new DataTransfer();
            var event = new DragEvent('dragstart', { bubbles: true, cancelable: true, dataTransfer: dataTransfer });
            sourceNode.dispatchEvent(event);
            event = new DragEvent('dragenter', { bubbles: true, cancelable: true, dataTransfer: dataTransfer });
            destinationNode.dispatchEvent(event);
            event = new DragEvent('dragover', { bubbles: true, cancelable: true, dataTransfer: dataTransfer });
            destinationNode.dispatchEvent(event);
            event = new DragEvent('drop', { bubbles: true, cancelable: true, dataTransfer: dataTransfer });
            destinationNode.dispatchEvent(event);
            event = new DragEvent('dragend', { bubbles: true, cancelable: true, dataTransfer: dataTransfer });
            sourceNode.dispatchEvent(event);
        }
        simulateDragDrop(arguments[0], arguments[1]);
        """
        self.driver.execute_script(script, source, target)

    def add_ingredient_by_drag_and_drop(self, index=1):
        ingredients = self.get_ingredients()
        if len(ingredients) <= index:
            index = 0
        source = ingredients[index]
        target = self.find(self.CONSTRUCTOR_AREA)
        self._js_drag_and_drop(source, target)
        return source

    def add_bun_and_filling(self):
        """Добавляет булку + начинку в конструктор."""
        ingredients = self.get_ingredients()
        if len(ingredients) < 4:
            return False
        target = self.find(self.CONSTRUCTOR_AREA)
        self._js_drag_and_drop(ingredients[0], target)
        time.sleep(0.7)
        self._js_drag_and_drop(ingredients[3], target)
        time.sleep(0.7)
        return True

    def click_order_button(self):
        button = self.find_clickable(self.ORDER_BUTTON)
        try:
            button.click()
        except Exception:
            self.driver.execute_script("arguments[0].click();", button)

    def get_order_number_from_modal(self):
        """Ждёт реальный номер заказа (не заглушку 9999)."""
        self.find(self.ORDER_MODAL)

        def _real_number(driver):
            try:
                el = driver.find_element(*self.ORDER_NUMBER)
                text = el.text.strip()
                digits = "".join(c for c in text if c.isdigit())
                if digits and digits != "9999":
                    return digits
            except Exception:
                pass
            return False

        number = self.wait.until(_real_number)
        return number

    def close_order_modal(self):
        try:
            self.click(self.ORDER_MODAL_CLOSE)
        except Exception:
            pass
