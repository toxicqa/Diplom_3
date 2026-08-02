import allure
import time


@allure.epic("UI Stellar Burgers")
@allure.feature("Основная функциональность")
class TestMainFunctionality:

    @allure.story("Навигация")
    @allure.title("Переход по клику на «Конструктор»")
    def test_navigate_to_constructor(self, main_page, driver):
        with allure.step("Переходим в Ленту заказов"):
            main_page.click_order_feed()
            time.sleep(1)
            assert "feed" in driver.current_url

        with allure.step("Кликаем «Конструктор»"):
            main_page.click_constructor()
            time.sleep(1)

        with allure.step("Проверяем, что вернулись на главную"):
            assert "feed" not in driver.current_url
            assert main_page.is_visible(main_page.ORDER_BUTTON) or main_page.is_visible(main_page.CONSTRUCTOR_AREA)

    @allure.story("Навигация")
    @allure.title("Переход по клику на «Лента заказов»")
    def test_navigate_to_order_feed(self, main_page, driver):
        with allure.step("Кликаем «Лента заказов»"):
            main_page.click_order_feed()
            time.sleep(1)

        with allure.step("Проверяем URL"):
            assert "feed" in driver.current_url

    @allure.story("Модальное окно ингредиента")
    @allure.title("При клике на ингредиент появляется всплывающее окно с деталями")
    def test_ingredient_modal_opens(self, main_page):
        with allure.step("Кликаем на первый ингредиент"):
            assert main_page.click_ingredient_by_index(0)

        with allure.step("Проверяем, что модалка открылась"):
            assert main_page.is_modal_open(), "Модальное окно ингредиента не появилось"

    @allure.story("Модальное окно ингредиента")
    @allure.title("Всплывающее окно закрывается кликом по крестику")
    def test_ingredient_modal_closes(self, main_page):
        with allure.step("Открываем модалку"):
            main_page.click_ingredient_by_index(0)
            assert main_page.is_modal_open()

        with allure.step("Закрываем крестиком"):
            main_page.close_modal()
            time.sleep(0.5)

        with allure.step("Проверяем, что модалка закрыта"):
            assert not main_page.is_modal_open(), "Модальное окно не закрылось"

    @allure.story("Счётчик ингредиента")
    @allure.title("При добавлении ингредиента в заказ счётчик увеличивается")
    def test_ingredient_counter_increases(self, main_page, driver):
        ingredients = main_page.get_ingredients()
        assert len(ingredients) > 2, "Недостаточно ингредиентов на странице"

        # Берём не булку (обычно индекс 2+)
        target_index = 2 if len(ingredients) > 2 else 1
        target = ingredients[target_index]

        with allure.step("Запоминаем начальное значение счётчика"):
            initial = main_page.get_counter_value(target)

        with allure.step("Добавляем ингредиент перетаскиванием"):
            main_page.add_ingredient_by_drag_and_drop(target_index)
            time.sleep(1)

        with allure.step("Проверяем, что счётчик увеличился"):
            # После drag-and-drop элемент может обновиться в DOM
            ingredients_after = main_page.get_ingredients()
            if target_index < len(ingredients_after):
                new_count = main_page.get_counter_value(ingredients_after[target_index])
            else:
                new_count = main_page.get_counter_value(target)

            assert new_count > initial, f"Счётчик не увеличился: было {initial}, стало {new_count}"
