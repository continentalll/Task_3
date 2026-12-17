import allure

from config.config import BASE_URL
from locators.password_recovery_locators import PasswordRecoveryLocators
from pages.base_page import BasePage
from selenium.common import TimeoutException
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class PasswordRecoveryPage(BasePage):

    @allure.step("Открыть страницу восстановления пароля")
    def open_recovery_page(self):
        self.get_url(f"{BASE_URL}/forgot-password")

    @allure.step("Ввести email: {email}")
    def enter_email(self, email: str):
        self.fill_input(PasswordRecoveryLocators.EMAIL_INPUT, email)

    @allure.step("Кликнуть по кнопке «Восстановить»")
    def click_recover_button(self):
        self.click_on_element(PasswordRecoveryLocators.RECOVER_BUTTON)

    @allure.step("Кликнуть по иконке «показать/скрыть пароль»")
    def click_show_password_button(self):
        self.click_on_element(PasswordRecoveryLocators.SHOW_PASSWORD_BUTTON)

    @allure.step("Проверить, что открыта страница восстановления пароля")
    def is_recovery_page_opened(self) -> bool:
        return self.is_element_present(PasswordRecoveryLocators.RECOVERY_HEADER)

    @allure.step("Проверить, что отображается сообщение «Письмо отправлено»")
    def is_code_sent_message_displayed(self) -> bool:
        try:
            WebDriverWait(self.driver, 5).until(
                expected_conditions.visibility_of_element_located(
                    PasswordRecoveryLocators.CODE_SENT_MESSAGE
                )
            )
            return True
        except TimeoutException:
            return False

    @allure.step("Проверить, что поле пароля активно (подсвечено)")
    def is_password_field_active(self) -> bool:
        return self.is_element_present(
            PasswordRecoveryLocators.PASSWORD_INPUT_ACTIVE
        )

    @allure.step("Проверить, что открыта страница сброса пароля")
    def is_reset_password_page_opened(self, timeout: int = 5) -> bool:
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda d: "reset-password" in d.current_url
            )
            return True
        except TimeoutException:
            return False