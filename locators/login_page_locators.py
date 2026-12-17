from selenium.webdriver.common.by import By


class LoginPageLocators:

    LOGIN_HEADER = (By.XPATH, "//h2[text()='Вход']")
    EMAIL_INPUT = (By.NAME, "name")
    PASSWORD_INPUT = (By.NAME, "Пароль")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
    RECOVERY_PASSWORD_LINK = (By.XPATH, "//a[text()='Восстановить пароль']")