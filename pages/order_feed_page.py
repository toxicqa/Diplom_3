from pages.base_page import BasePage
from helpers.urls import BASE_URL
from locators.order_feed_locators import OrderFeedPageLocators


class OrderFeedPage(BasePage):
    TOTAL_ALL = OrderFeedPageLocators.TOTAL_ALL
    TOTAL_TODAY = OrderFeedPageLocators.TOTAL_TODAY
    ORDER_NUMBERS = OrderFeedPageLocators.ORDER_NUMBERS

    def open(self):
        self.open_url(f"{BASE_URL}/feed")
        self.find(self.TOTAL_ALL)

    def get_total_all(self):
        text = self.get_text(self.TOTAL_ALL).replace(" ", "").replace("\xa0", "")
        return int(text) if text.isdigit() else 0

    def get_total_today(self):
        text = self.get_text(self.TOTAL_TODAY).replace(" ", "").replace("\xa0", "")
        return int(text) if text.isdigit() else 0

    def get_in_progress_numbers(self):
        elements = self.find_all(self.ORDER_NUMBERS)
        numbers = []
        for el in elements:
            text = el.text.strip().replace("#", "").replace(" ", "")
            if text.isdigit():
                numbers.append(text)
        return numbers

    def is_order_in_progress(self, order_number):
        order_str = str(order_number).lstrip("0") or "0"

        def _check(driver):
            numbers = self.get_in_progress_numbers()
            for num in numbers:
                num_clean = str(num).lstrip("0") or "0"
                if order_str == num_clean or order_str in num or num in order_str:
                    return True
            return False

        try:
            return self.wait_until(_check, timeout=15)
        except Exception:
            return False
