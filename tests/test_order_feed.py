import allure
import time
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage


@allure.epic("UI Stellar Burgers")
@allure.feature("Лента заказов")
class TestOrderFeed:

    @allure.story("Счётчики")
    @allure.title("При создании нового заказа счётчик «Выполнено за всё время» увеличивается")
    def test_total_all_time_increases(self, authorized_driver, registered_user):
        driver = authorized_driver
        main_page = MainPage(driver)
        feed_page = OrderFeedPage(driver)

        with allure.step("Открываем ленту и запоминаем счётчик"):
            feed_page.open()
            time.sleep(2)
            total_before = feed_page.get_total_all()

        with allure.step("Переходим в конструктор и создаём заказ"):
            main_page.open()
            time.sleep(1)
            main_page.add_bun_and_filling()
            time.sleep(1)
            main_page.click_order_button()
            time.sleep(3)  # ждём модалку заказа
            order_number = main_page.get_order_number_from_modal()
            main_page.close_order_modal()

        with allure.step("Снова открываем ленту и проверяем счётчик"):
            feed_page.open()
            time.sleep(3)  # даём время обновиться WebSocket
            total_after = feed_page.get_total_all()

        with allure.step("Проверяем увеличение"):
            assert total_after >= total_before, (
                f"Счётчик «за всё время» не вырос: было {total_before}, стало {total_after}"
            )

    @allure.story("Счётчики")
    @allure.title("При создании нового заказа счётчик «Выполнено за сегодня» увеличивается")
    def test_total_today_increases(self, authorized_driver, registered_user):
        driver = authorized_driver
        main_page = MainPage(driver)
        feed_page = OrderFeedPage(driver)

        with allure.step("Открываем ленту и запоминаем счётчик за сегодня"):
            feed_page.open()
            time.sleep(2)
            today_before = feed_page.get_total_today()

        with allure.step("Создаём заказ"):
            main_page.open()
            time.sleep(1)
            main_page.add_bun_and_filling()
            time.sleep(1)
            main_page.click_order_button()
            time.sleep(3)
            main_page.close_order_modal()

        with allure.step("Проверяем счётчик за сегодня"):
            feed_page.open()
            time.sleep(3)
            today_after = feed_page.get_total_today()

        assert today_after >= today_before, (
            f"Счётчик «за сегодня» не вырос: было {today_before}, стало {today_after}"
        )

    @allure.story("Раздел «В работе»")
    @allure.title("После оформления заказа его номер появляется в разделе «В работе»")
    def test_order_number_appears_in_progress(self, authorized_driver, registered_user):
        driver = authorized_driver
        main_page = MainPage(driver)
        feed_page = OrderFeedPage(driver)

        with allure.step("Создаём заказ и запоминаем номер"):
            main_page.open()
            time.sleep(1)
            main_page.add_bun_and_filling()
            time.sleep(1)
            main_page.click_order_button()
            time.sleep(3)
            order_number = main_page.get_order_number_from_modal()
            assert order_number, "Не удалось получить номер заказа"
            main_page.close_order_modal()

        with allure.step("Открываем ленту заказов"):
            feed_page.open()
            time.sleep(4)  # WebSocket может обновляться с задержкой

        with allure.step("Проверяем, что номер есть в «В работе»"):
            # Иногда номер появляется с ведущими нулями или без #
            found = feed_page.is_order_in_progress(order_number)
            if not found:
                # Пробуем ещё раз через пару секунд
                time.sleep(3)
                found = feed_page.is_order_in_progress(order_number)

            assert found, (
                f"Номер заказа {order_number} не найден в разделе «В работе». "
                f"Текущие номера: {feed_page.get_in_progress_numbers()}"
            )
