from selenium.webdriver.common.by import By


class OrderFeedPageLocators:
    ORDER_FEED_HEADER = (By.XPATH, "//h1[text()='Лента заказов']")

    FIRST_ORDER = (
        By.XPATH,
        "(//li[contains(@class, 'OrderHistory_listItem')]//a[contains(@class, 'OrderHistory_link')])[1]"
    )

    ORDER_FEED_ITEMS = (
        By.XPATH,
        "//ul[contains(@class, 'OrderFeed_list__')]"
        "//p[contains(@class, 'text_type_digits-default')]"
    )

    ORDER_IN_PROGRESS_ITEMS = (
        By.CSS_SELECTOR,
        "ul[class*='OrderFeed_orderListReady__'] li[class*='text_type_digits-default']"
    )

    TOTAL_COMPLETED_COUNTER = (
        By.XPATH,
        "//p[contains(text(), 'Выполнено за все время')]"
        "/following-sibling::p[contains(@class, 'OrderFeed_number__')]"
    )
    TODAY_COMPLETED_COUNTER = (
        By.XPATH,
        "//p[contains(text(), 'Выполнено за сегодня')]"
        "/following-sibling::p[contains(@class, 'OrderFeed_number__')]"
    )

    ORDER_DETAILS_POPUP = (
        By.XPATH,
        "//div[contains(@class, 'Modal_modal__container__')]"
    )