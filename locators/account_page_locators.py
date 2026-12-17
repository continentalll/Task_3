from selenium.webdriver.common.by import By


class AccountPageLocators:

    PROFILE_TAB = (By.XPATH, "//a[text()='Профиль']")
    ORDER_HISTORY_TAB = (By.XPATH, "//a[text()='История заказов']")
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")
    ACCOUNT_HEADER = (By.XPATH, "//h2[text()='Вход']")
    ORDER_HISTORY_CONTAINER = (
        By.CSS_SELECTOR,
        "div[class*='OrderHistory_orderHistory__']"
    )