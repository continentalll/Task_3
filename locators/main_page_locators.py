from selenium.webdriver.common.by import By


class MainPageLocators:

    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")
    ORDER_FEED_BUTTON = (By.XPATH, "//p[text()='Лента Заказов']")
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']")

    BURGER_INGREDIENT_BUN = (
        By.CSS_SELECTOR,
        "a[href='/ingredient/691577430cc94f001a65b85a']"
    )
    BURGER_BASKET = (
        By.CSS_SELECTOR,
        "ul[class*='BurgerConstructor_basket__list']"
    )
    BUN_COUNTER = (
        By.XPATH,
        "//img[@alt='Флюоресцентная булка R2-D3']/ancestor::a//p[contains(@class, 'counter_counter__num')]"
    )

    POPUP_INGREDIENT_DETAILS = (
        By.CLASS_NAME,
        "Modal_modal__container__Wo2l_"
    )
    POPUP_CLOSE_BUTTON = (
        By.XPATH,
        "//button[contains(@class, 'Modal_modal__close')]"
    )

    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")

    ORDER_CONFIRMATION = (
        By.XPATH, "//*[contains(text(), 'идентификатор заказа')]")

    ORDER_FEED_HEADER = (By.XPATH, "//h1[text()='Лента заказов']")

    ORDER_NUMBER_IN_POPUP = (
        By.XPATH,
        "//h2[contains(@class, 'Modal_modal__title__2L34m')]"
    )