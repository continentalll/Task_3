import allure
from pages.password_recovery_page import PasswordRecoveryPage
from pages.login_page import LoginPage


@allure.feature("Восстановление пароля")
class TestPasswordRecovery:

    @allure.title("Переход на страницу восстановления пароля")
    def test_go_to_password_recovery_page(self, driver):
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.click_recovery_password_button()

        recovery_page = PasswordRecoveryPage(driver)
        assert recovery_page.is_recovery_page_opened()

    @allure.title("Ввод почты и клик по кнопке «Восстановить»")
    def test_send_recovery_email(self, driver):
        recovery_page = PasswordRecoveryPage(driver)
        recovery_page.open_recovery_page()
        recovery_page.enter_email("test@example.com")
        recovery_page.click_recover_button()

        assert recovery_page.is_reset_password_page_opened()

    @allure.title("Клик по кнопке показать/скрыть пароль подсвечивает поле")
    def test_show_password_button_activates_field(self, driver):
        recovery_page = PasswordRecoveryPage(driver)
        recovery_page.open_recovery_page()
        recovery_page.enter_email("test@example.com")
        recovery_page.click_recover_button()
        recovery_page.click_show_password_button()

        assert recovery_page.is_password_field_active()