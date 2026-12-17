import allure
from selenium.common import TimeoutException
from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from seletools.actions import drag_and_drop


class BasePage:

    def __init__(self, driver):
        self.driver = driver

    @allure.step("Открыть URL: {url}")
    def get_url(self, url: str) -> None:
        self.driver.get(url)

    @allure.step("Ожидать URL: {url}")
    def wait_for_url(self, url: str, timeout: int = 5) -> None:
        WebDriverWait(self.driver, timeout).until(
            expected_conditions.url_to_be(url)
        )

    def find_element_with_wait(self, locator, timeout: int = 5):
        WebDriverWait(self.driver, timeout).until(
            expected_conditions.visibility_of_element_located(locator)
        )
        return self.driver.find_element(*locator)

    @allure.step("Кликнуть по элементу: {locator}")
    def click_on_element(self, locator) -> None:
        element = self.find_element_with_wait(locator)
        ActionChains(self.driver).move_to_element(element).click().perform()

    @allure.step("Заполнить поле {locator} значением {value}")
    def fill_input(self, locator, value: str) -> None:
        element = self.find_element_with_wait(locator)
        element.clear()
        element.send_keys(value)

    @allure.step("Получить текст элемента: {locator}")
    def get_text_from_element(self, locator) -> str:
        return self.find_element_with_wait(locator).text

    def is_element_present(self, locator, timeout: int = 5) -> bool:
        try:
            WebDriverWait(self.driver, timeout).until(
                expected_conditions.presence_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def is_element_absent(self, locator, timeout: int = 5) -> bool:
        try:
            WebDriverWait(self.driver, timeout).until(
                expected_conditions.invisibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    @allure.step("Перетащить {source} в {target}")
    def drag_and_drop(self, source, target):
        src = self.find_element_with_wait(source)
        dst = self.find_element_with_wait(target)
        drag_and_drop(self.driver, src, dst)