import allure
from pages.order_feed_page import OrderFeedPage


@allure.feature("Лента заказов")
class TestOrderFeed:

    @allure.title("Клик на заказ открывает всплывающее окно с деталями")
    def test_order_details_popup_opens(self, driver):
        feed_page = OrderFeedPage(driver)
        feed_page.open_order_feed()
        feed_page.click_first_order()
        assert feed_page.is_order_details_popup_opened()

    @allure.title("Заказы из «Истории заказов» отображаются в «Ленте заказов»")
    def test_user_orders_displayed_in_feed(self, driver, authorized_user_with_order):
        feed_page = OrderFeedPage(driver)
        feed_page.open_order_feed()
        assert feed_page.is_order_in_feed(authorized_user_with_order["order_id"])

    @allure.title("Счётчик «Выполнено за всё время» увеличивается")
    def test_total_completed_counter_increases(self, driver, authorized_user):
        feed_page = OrderFeedPage(driver)
        feed_page.open_order_feed()
        feed_page.remember_counters()
        counter_before = feed_page.get_total_completed_counter()
        feed_page.place_order()
        feed_page.wait_for_counter_update()
        counter_after = feed_page.get_total_completed_counter()
        assert int(counter_after) > int(counter_before)


    @allure.title("Счётчик «Выполнено за сегодня» увеличивается")
    def test_today_completed_counter_increases(self, driver, authorized_user):
        feed_page = OrderFeedPage(driver)
        feed_page.open_order_feed()
        feed_page.remember_counters()
        counter_before = feed_page.get_today_completed_counter()
        feed_page.place_order()
        feed_page.wait_for_counter_update()
        counter_after = feed_page.get_today_completed_counter()
        assert int(counter_after) > int(counter_before)

    @allure.title("Номер заказа появляется в разделе «В работе»")
    def test_order_number_appears_in_progress(self, driver, authorized_user):
        feed_page = OrderFeedPage(driver)
        feed_page.open_order_feed()
        order_number = feed_page.place_order_and_get_number()
        assert feed_page.is_order_in_progress(order_number)