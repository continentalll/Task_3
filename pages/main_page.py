import allure
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage
from config.config import BASE_URL


class MainPage(BasePage):

    @allure.step("Кликнуть по кнопке «Личный кабинет»")
    def click_personal_account_button(self):
        self.click_on_element(MainPageLocators.PERSONAL_ACCOUNT_BUTTON)

    @allure.step("Кликнуть по кнопке «Конструктор»")
    def click_constructor_button(self):
        self.click_on_element(MainPageLocators.CONSTRUCTOR_BUTTON)

    @allure.step("Кликнуть по кнопке «Лента заказов»")
    def click_order_feed_button(self):
        self.click_on_element(MainPageLocators.ORDER_FEED_BUTTON)

    @allure.step("Кликнуть по ингредиенту «Булка»")
    def click_ingredient_bun(self):
        self.click_on_element(MainPageLocators.BURGER_INGREDIENT_BUN)

    @allure.step("Проверить, что открылось всплывающее окно с деталями ингредиента")
    def is_ingredient_popup_opened(self) -> bool:
        return self.is_element_present(
            MainPageLocators.POPUP_INGREDIENT_DETAILS
        )

    @allure.step("Проверить, что всплывающее окно с деталями закрылось")
    def is_ingredient_popup_closed(self) -> bool:
        return self.is_element_absent(MainPageLocators.POPUP_INGREDIENT_DETAILS)

    @allure.step("Закрыть всплывающее окно с деталями ингредиента")
    def close_ingredient_popup(self):
        self.click_on_element(MainPageLocators.POPUP_CLOSE_BUTTON)

    @allure.step("Добавить ингредиент «Булка» в заказ")
    def drag_and_drop_bun_to_basket(self):
        self.drag_and_drop(
            MainPageLocators.BURGER_INGREDIENT_BUN,
            MainPageLocators.BURGER_BASKET
        )

    @allure.step("Получить счётчик ингредиента «Булка»")
    def get_bun_counter(self) -> str:
        return self.get_text_from_element(MainPageLocators.BUN_COUNTER)

    @allure.step("Открыть главную страницу")
    def open_main_page(self):
        self.get_url(f"{BASE_URL}/")

    @allure.step("Проверить, что открыт «Конструктор»")
    def is_constructor_opened(self) -> bool:
        return self.is_element_present(MainPageLocators.CONSTRUCTOR_BUTTON)

    @allure.step("Проверить, что открыта «Лента заказов»")
    def is_order_feed_opened(self) -> bool:
        return self.is_element_present(MainPageLocators.ORDER_FEED_HEADER)

    @allure.step("Проверить, что окно с деталями ингредиента закрылось")
    def is_ingredient_popup_closed(self) -> bool:
        return self.is_element_absent(MainPageLocators.POPUP_INGREDIENT_DETAILS)

    @allure.step("Кликнуть по кнопке «Оформить заказ»")
    def click_order_button(self):
        self.click_on_element(MainPageLocators.ORDER_BUTTON)

    @allure.step("Проверить, что заказ оформлен")
    def is_order_confirmed(self) -> bool:
        return self.is_element_present(MainPageLocators.ORDER_CONFIRMATION)

    @allure.step("Получить номер заказа из попапа")
    def get_order_id_from_popup(self) -> str:
        return self.get_text_from_element(MainPageLocators.ORDER_NUMBER_IN_POPUP).strip()

    @allure.step("Закрыть попап заказа")
    def close_order_popup(self):
        self.click_on_element(MainPageLocators.POPUP_CLOSE_BUTTON)