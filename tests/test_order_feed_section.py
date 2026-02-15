import allure
from pages.main_page import MainPage
from pages.order_page import OrderFeedPage
from pages.personal_account_page import PersonalAccountPage


@allure.feature("Раздел «Лента заказов»")
class TestOrdersFeed:

    @allure.title('Тест: если кликнуть на заказ, откроется всплывающее окно с деталями')
    def test_click_order_modal_window_details_open(self, driver):
        orders_feed_page = OrderFeedPage(driver)
        orders_feed_page.open()
        orders_feed_page.click_first_order()
        assert orders_feed_page.is_modal_opened()

    @allure.title('Тест: заказы пользователя из раздела «История заказов» отображаются на странице «Лента заказов»')
    def test_orders_from_personal_history_in_orders_feed_displayed(self, driver, login_user):
        personal_account_page = PersonalAccountPage(driver)
        orders_feed_page = OrderFeedPage(driver)
        main_page = MainPage(driver)
        main_page.open()

        main_page.click_button_personal_account()
        personal_account_page.click_order_history()
        orders_list = personal_account_page.get_list_orders_history()
        orders_feed_page.open()
        ids_orders_in_feed = orders_feed_page.get_list_orders_feed()
        assert orders_feed_page.check_orders_in_orders_feed(
            orders_list, ids_orders_in_feed)

    @allure.title('Тест: при создании нового заказа счётчик Выполнено за всё время увеличивается')
    def test_create_order_all_time_counter_is_increasing(self, driver, login_user):
        main_page = MainPage(driver)
        orders_feed_page = OrderFeedPage(driver)
        orders_feed_page.open()
        counter_all_time_before = orders_feed_page.get_counter_all_time()
        main_page.open()
        main_page.drag_and_drop_bun()
        main_page.click_button_create_order()
        orders_feed_page.open()
        counter_all_time_after = orders_feed_page.get_counter_all_time()
        assert counter_all_time_after > counter_all_time_before

    @allure.title('Тест: при создании нового заказа счётчик Выполнено за сегодня увеличивается')
    def test_create_order_today_counter_is_increasing(self, driver, login_user):
        main_page = MainPage(driver)
        orders_feed_page = OrderFeedPage(driver)
        orders_feed_page.open()
        counter_completed_today_before = orders_feed_page.get_counter_today()
        main_page.open()
        main_page.drag_and_drop_bun()
        main_page.click_button_create_order()
        main_page.get_id_order()
        orders_feed_page.open()
        counter_completed_today_after = orders_feed_page.get_counter_today()
        assert counter_completed_today_after > counter_completed_today_before

    @allure.title("После оформления заказа его номер появляется в разделе 'В работе'")
    def test_order_number_in_progress_section(self, driver, login_user):
        main_page = MainPage(driver)
        main_page.open()
        main_page.drag_and_drop_bun()
        main_page.drag_and_drop_first_sauce_in_order()
        main_page.click_button_create_order()
        order_number = main_page.get_id_order()
        order_feed_page = OrderFeedPage(driver)
        order_feed_page.open()

        assert order_feed_page.is_order_in_progress(order_number)
