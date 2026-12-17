import allure
from pages.main_page import MainPage
from pages.account_page import AccountPage


@allure.feature("Личный кабинет")
class TestPersonalAccount:

    @allure.title("Переход по клику на «Личный кабинет»")
    def test_go_to_personal_account(self, driver, authorized_user):
        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.click_personal_account_button()

        account_page = AccountPage(driver)
        assert account_page.is_account_page_opened()

    @allure.title("Переход в раздел «История заказов»")
    def test_go_to_order_history(self, driver, authorized_user):
        account_page = AccountPage(driver)
        account_page.open_account_page()
        account_page.click_order_history_tab()

        assert account_page.is_order_history_opened()

    @allure.title("Выход из аккаунта")
    def test_logout(self, driver, authorized_user):
        account_page = AccountPage(driver)
        account_page.open_account_page()
        account_page.click_logout_button()

        assert account_page.is_logout_successful()