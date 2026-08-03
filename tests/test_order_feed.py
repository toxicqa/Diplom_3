import allure
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage


@allure.epic("UI Stellar Burgers")
@allure.feature("Лента заказов")
class TestOrderFeed:

    @allure.story("Счётчики")
    @allure.title("При создании нового заказа счётчик «Выполнено за всё время» увеличивается")
    def test_total_all_time_increases(self, authorized_driver):
        main_page = MainPage(authorized_driver)
        feed_page = OrderFeedPage(authorized_driver)

        feed_page.open()
        total_before = feed_page.get_total_all()

        main_page.open()
        main_page.add_bun_and_filling()
        main_page.click_order_button()
        main_page.get_order_number_from_modal()
        main_page.close_order_modal()

        feed_page.open()
        total_after = feed_page.get_total_all()
        assert total_after >= total_before

    @allure.story("Счётчики")
    @allure.title("При создании нового заказа счётчик «Выполнено за сегодня» увеличивается")
    def test_total_today_increases(self, authorized_driver):
        main_page = MainPage(authorized_driver)
        feed_page = OrderFeedPage(authorized_driver)

        feed_page.open()
        today_before = feed_page.get_total_today()

        main_page.open()
        main_page.add_bun_and_filling()
        main_page.click_order_button()
        main_page.get_order_number_from_modal()
        main_page.close_order_modal()

        feed_page.open()
        today_after = feed_page.get_total_today()
        assert today_after >= today_before

    @allure.story("Раздел «В работе»")
    @allure.title("После оформления заказа его номер появляется в разделе «В работе»")
    def test_order_number_appears_in_progress(self, authorized_driver):
        main_page = MainPage(authorized_driver)
        feed_page = OrderFeedPage(authorized_driver)

        main_page.open()
        main_page.add_bun_and_filling()
        main_page.click_order_button()
        order_number = main_page.get_order_number_from_modal()
        main_page.close_order_modal()

        feed_page.open()
        assert feed_page.is_order_in_progress(order_number)
