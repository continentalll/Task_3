import allure

from config.config import BASE_URL
from locators.login_page_locators import LoginPageLocators
from pages.base_page import BasePage


class LoginPage(BasePage):

    @allure.step("Открыть страницу входа")
    def open_login_page(self):
        self.get_url(f"{BASE_URL}/login")

    @allure.step("Кликнуть по ссылке «Восстановить пароль»")
    def click_recovery_password_button(self):
        self.click_on_element(LoginPageLocators.RECOVERY_PASSWORD_LINK)

    @allure.step("Ввести email: {email}")
    def enter_email(self, email: str):
        self.fill_input(LoginPageLocators.EMAIL_INPUT, email)

    @allure.step("Ввести пароль")
    def enter_password(self, password: str):
        self.fill_input(LoginPageLocators.PASSWORD_INPUT, password)

    @allure.step("Кликнуть по кнопке «Войти»")
    def click_login_button(self):
        self.click_on_element(LoginPageLocators.LOGIN_BUTTON)

    @allure.step("Проверить, что открыта страница входа")
    def is_login_page_opened(self) -> bool:
        return self.is_element_present(LoginPageLocators.LOGIN_HEADER)