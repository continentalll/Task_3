import allure

from pages.main_page import MainPage


@allure.feature("Основной функционал")
class TestMainFunctionality:

    @allure.title("Переход по клику на «Конструктор»")
    def test_go_to_constructor(self, driver):
        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.click_constructor_button()
        assert main_page.is_constructor_opened()

    @allure.title("Переход по клику на «Лента заказов»")
    def test_go_to_order_feed(self, driver):
        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.click_order_feed_button()
        assert main_page.is_order_feed_opened()

    @allure.title("Клик на ингредиент открывает всплывающее окно")
    def test_ingredient_popup_opens(self, driver):
        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.click_ingredient_bun()
        assert main_page.is_ingredient_popup_opened()

    @allure.title("Всплывающее окно закрывается кликом по крестику")
    def test_ingredient_popup_closes(self, driver):
        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.click_ingredient_bun()
        main_page.close_ingredient_popup()
        assert main_page.is_ingredient_popup_closed()

    @allure.title("Добавление ингредиента увеличивает счётчик")
    def test_ingredient_counter_increases(self, driver):
        main_page = MainPage(driver)
        main_page.open_main_page()
        counter_before = main_page.get_bun_counter()
        main_page.drag_and_drop_bun_to_basket()
        counter_after = main_page.get_bun_counter()
        assert int(counter_after) > int(counter_before)

    @allure.title("Залогиненный пользователь может оформить заказ")
    def test_authorized_user_can_place_order(self, driver, authorized_user):
        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.drag_and_drop_bun_to_basket()
        main_page.click_order_button()
        assert main_page.is_order_confirmed()