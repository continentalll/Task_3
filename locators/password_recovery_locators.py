from selenium.webdriver.common.by import By


class PasswordRecoveryLocators:

    RECOVERY_HEADER = (By.XPATH, "//h2[text()='Восстановление пароля']")
    EMAIL_INPUT = (By.NAME, "name")
    RECOVER_BUTTON = (By.XPATH, "//button[text()='Восстановить']")
    CODE_SENT_MESSAGE = (
        By.XPATH,
        "//*[contains(., 'отправлено') or contains(., 'отправлен')]"
    )
    PASSWORD_INPUT = (By.NAME, "Введите новый пароль")
    SHOW_PASSWORD_BUTTON = (
        By.XPATH,
        "//div[contains(@class, 'input__icon')]"
    )
    PASSWORD_INPUT_ACTIVE = (
        By.XPATH,
        "//div[contains(@class, 'input_status_active')]"
    )