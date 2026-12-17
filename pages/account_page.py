import allure

from config.config import BASE_URL
from locators.account_page_locators import AccountPageLocators
from pages.base_page import BasePage
from selenium.common import TimeoutException
from selenium.webdriver.support.wait import WebDriverWait


class AccountPage(BasePage):

    @allure.step("Открыть страницу личного кабинета")
    def open_account_page(self):
        self.get_url(f"{BASE_URL}/account")

    @allure.step("Кликнуть по вкладке «История заказов»")
    def click_order_history_tab(self):
        self.click_on_element(AccountPageLocators.ORDER_HISTORY_TAB)

    @allure.step("Кликнуть по кнопке «Выход»")
    def click_logout_button(self):
        self.click_on_element(AccountPageLocators.LOGOUT_BUTTON)

    @allure.step("Проверить, что открыт личный кабинет")
    def is_account_page_opened(self) -> bool:
        return self.is_element_present(AccountPageLocators.PROFILE_TAB)

    @allure.step("Проверить, что открыта «История заказов»")
    def is_order_history_opened(self, timeout: int = 5) -> bool:
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda d: "order-history" in d.current_url
            )
            return self.is_element_present(
                AccountPageLocators.ORDER_HISTORY_CONTAINER, timeout
            )
        except TimeoutException:
            return False

    @allure.step("Проверить, что выход выполнен (переход на страницу входа)")
    def is_logout_successful(self) -> bool:
        return self.is_element_present(AccountPageLocators.ACCOUNT_HEADER)