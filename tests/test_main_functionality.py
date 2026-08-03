import allure


@allure.epic("UI Stellar Burgers")
@allure.feature("Основная функциональность")
class TestMainFunctionality:

    @allure.story("Навигация")
    @allure.title("Переход по клику на «Конструктор»")
    def test_navigate_to_constructor(self, main_page):
        main_page.click_order_feed()
        main_page.click_constructor()
        assert main_page.is_on_constructor()

    @allure.story("Навигация")
    @allure.title("Переход по клику на «Лента заказов»")
    def test_navigate_to_order_feed(self, main_page):
        main_page.click_order_feed()
        assert main_page.is_on_feed()

    @allure.story("Модальное окно ингредиента")
    @allure.title("При клике на ингредиент появляется всплывающее окно с деталями")
    def test_ingredient_modal_opens(self, main_page):
        main_page.click_ingredient_by_index(0)
        assert main_page.is_modal_open()

    @allure.story("Модальное окно ингредиента")
    @allure.title("Всплывающее окно закрывается кликом по крестику")
    def test_ingredient_modal_closes(self, main_page):
        main_page.click_ingredient_by_index(0)
        main_page.close_modal()
        assert not main_page.is_modal_open()

    @allure.story("Счётчик ингредиента")
    @allure.title("При добавлении ингредиента в заказ счётчик увеличивается")
    def test_ingredient_counter_increases(self, main_page):
        target_index = 2
        initial = main_page.get_counter_value_by_index(target_index)
        main_page.add_ingredient_by_drag_and_drop(target_index)
        new_count = main_page.get_counter_value_by_index(target_index)
        assert new_count > initial
