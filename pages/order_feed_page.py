import allure
from selenium.common import TimeoutException
from selenium.webdriver.support.wait import WebDriverWait

from config.config import BASE_URL
from locators.order_feed_page_locators import OrderFeedPageLocators
from pages.base_page import BasePage
from pages.main_page import MainPage


class OrderFeedPage(BasePage):

    @allure.step("Открыть ленту заказов")
    def open_order_feed(self):
        self.get_url(f"{BASE_URL}/feed")

    @allure.step("Кликнуть по первому заказу в ленте")
    def click_first_order(self):
        self.click_on_element(OrderFeedPageLocators.FIRST_ORDER)

    @allure.step("Проверить, что открылось всплывающее окно с деталями заказа")
    def is_order_details_popup_opened(self) -> bool:
        return self.is_element_present(OrderFeedPageLocators.ORDER_DETAILS_POPUP)

    @allure.step("Получить счётчик «Выполнено за всё время»")
    def get_total_completed_counter(self) -> str:
        return self.get_text_from_element(
            OrderFeedPageLocators.TOTAL_COMPLETED_COUNTER
        )

    @allure.step("Получить счётчик «Выполнено за сегодня»")
    def get_today_completed_counter(self) -> str:
        return self.get_text_from_element(
            OrderFeedPageLocators.TODAY_COMPLETED_COUNTER
        )

    @staticmethod
    def _normalize(order_number: str) -> str:
        return order_number.lstrip('#').lstrip('0') or '0'

    @allure.step("Проверить, что заказ {order_number} есть в разделе «В работе»")
    def is_order_in_progress(self, order_number: str, timeout: int = 10) -> bool:
        self.open_order_feed()
        normalized = self._normalize(order_number)
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda d: any(
                    self._normalize(el.text) == normalized
                    for el in d.find_elements(
                        *OrderFeedPageLocators.ORDER_IN_PROGRESS_ITEMS
                    )
                )
            )
            return True
        except TimeoutException:
            return False

    @allure.step("Проверить, что заказ {order_number} есть в общей ленте заказов")
    def is_order_in_feed(self, order_number: str, timeout: int = 15) -> bool:
        self.open_order_feed()
        normalized = self._normalize(order_number)
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda d: any(
                    self._normalize(el.text) == normalized
                    for el in d.find_elements(
                        *OrderFeedPageLocators.ORDER_FEED_ITEMS
                    )
                )
            )
            return True
        except TimeoutException:
            return False

    @allure.step("Оформить заказ и получить его номер")
    def place_order_and_get_number(self) -> str:
        main_page = MainPage(self.driver)
        main_page.open_main_page()
        main_page.drag_and_drop_bun_to_basket()
        main_page.click_order_button()

        WebDriverWait(self.driver, 10).until(
            lambda d: main_page.get_order_id_from_popup() != "9999"
        )

        order_id = main_page.get_order_id_from_popup()
        main_page.close_order_popup()
        return order_id

    @allure.step("Оформить заказ (без возврата номера)")
    def place_order(self):
        self.place_order_and_get_number()

    @allure.step("Дождаться обновления счётчиков")
    def wait_for_counter_update(self, timeout: int = 10):
        self.open_order_feed()
        WebDriverWait(self.driver, timeout).until(
            lambda d: (
                self.get_total_completed_counter() != self._last_total_counter
                or self.get_today_completed_counter() != self._last_today_counter
            )
        )

    @allure.step("Запомнить текущие значения счётчиков")
    def remember_counters(self):
        self._last_total_counter = self.get_total_completed_counter()
        self._last_today_counter = self.get_today_completed_counter()