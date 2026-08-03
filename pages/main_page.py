from pages.base_page import BasePage
from helpers.urls import BASE_URL
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):
    CONSTRUCTOR_LINK = MainPageLocators.CONSTRUCTOR_LINK
    ORDER_FEED_LINK = MainPageLocators.ORDER_FEED_LINK
    PERSONAL_ACCOUNT = MainPageLocators.PERSONAL_ACCOUNT
    INGREDIENT = MainPageLocators.INGREDIENT
    COUNTER = MainPageLocators.COUNTER
    CONSTRUCTOR_AREA = MainPageLocators.CONSTRUCTOR_AREA
    ORDER_BUTTON = MainPageLocators.ORDER_BUTTON
    MODAL = MainPageLocators.MODAL
    MODAL_CLOSE = MainPageLocators.MODAL_CLOSE
    ORDER_MODAL = MainPageLocators.ORDER_MODAL
    ORDER_NUMBER = MainPageLocators.ORDER_NUMBER
    ORDER_MODAL_CLOSE = MainPageLocators.ORDER_MODAL_CLOSE

    def open(self):
        self.open_url(BASE_URL)
        self.find(self.CONSTRUCTOR_LINK)
        self.remove_modal_overlays()

    def click_constructor(self):
        self.remove_modal_overlays()
        self.click_with_js_fallback(self.CONSTRUCTOR_LINK)
        self.wait_for_url_contains("stellarburgers")

    def click_order_feed(self):
        self.remove_modal_overlays()
        self.click_with_js_fallback(self.ORDER_FEED_LINK)
        self.wait_for_url_contains("feed")

    def is_on_constructor(self):
        return not self.url_contains("feed")

    def is_on_feed(self):
        return self.url_contains("feed")

    def get_ingredients(self):
        return self.find_all(self.INGREDIENT)

    def click_ingredient_by_index(self, index=0):
        ingredients = self.get_ingredients()
        ingredients[index].click()

    def is_modal_open(self):
        return self.is_visible(self.MODAL)

    def close_modal(self):
        close_btns = self.find_elements(self.MODAL_CLOSE)
        for btn in close_btns:
            if btn.is_displayed():
                try:
                    btn.click()
                except Exception:
                    self.js_click(btn)
                break
        self.is_not_visible(self.MODAL)

    def get_counter_value_by_index(self, index):
        ingredients = self.get_ingredients()
        try:
            counter = ingredients[index].find_element(*self.COUNTER)
            text = counter.text.strip()
            return int(text) if text.isdigit() else 0
        except Exception:
            return 0

    def _js_drag_and_drop(self, source, target):
        script = """
        function simulateDragDrop(sourceNode, destinationNode) {
            var dataTransfer = new DataTransfer();
            ['dragstart','dragenter','dragover','drop','dragend'].forEach(function(type) {
                var event = new DragEvent(type, { bubbles: true, cancelable: true, dataTransfer: dataTransfer });
                (type === 'dragstart' || type === 'dragend' ? sourceNode : destinationNode).dispatchEvent(event);
            });
        }
        simulateDragDrop(arguments[0], arguments[1]);
        """
        self.execute_script(script, source, target)

    def add_ingredient_by_drag_and_drop(self, index=1):
        ingredients = self.get_ingredients()
        target = self.find(self.CONSTRUCTOR_AREA)
        initial = self.get_counter_value_by_index(index)
        self._js_drag_and_drop(ingredients[index], target)
        self.wait_until(lambda d: self.get_counter_value_by_index(index) > initial)

    def add_bun_and_filling(self):
        ingredients = self.get_ingredients()
        target = self.find(self.CONSTRUCTOR_AREA)
        self._js_drag_and_drop(ingredients[0], target)
        self.wait_until(lambda d: self.get_counter_value_by_index(0) > 0)
        self._js_drag_and_drop(ingredients[3], target)
        self.wait_until(lambda d: self.get_counter_value_by_index(3) > 0)

    def click_order_button(self):
        button = self.find(self.ORDER_BUTTON)
        self.js_click(button)

    def get_order_number_from_modal(self):
        self.find(self.ORDER_MODAL)

        def _real_number(driver):
            try:
                el = driver.find_element(*self.ORDER_NUMBER)
                digits = "".join(c for c in el.text.strip() if c.isdigit())
                if digits and digits != "9999":
                    return digits
            except Exception:
                pass
            return False

        return self.wait_until(_real_number)

    def close_order_modal(self):
        try:
            self.click_with_js_fallback(self.ORDER_MODAL_CLOSE)
        except Exception:
            pass
