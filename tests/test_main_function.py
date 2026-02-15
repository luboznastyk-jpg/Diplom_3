import allure
from pages.main_page import MainPage
from pages.order_page import OrderFeedPage
from urls import Url


@allure.feature("Проверка основного функционала")
class TestBasicFunction:

    @allure.title('Тест: переход по клику на «Конструктор»')
    def test_click_button_constructor_opens_main_page(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.click_constructor_header()

        assert f"{Url.MAIN_PAGE}/" == driver.current_url

    @allure.title('Тест: переход по клику на «Лента заказов»')
    def test_click_button_orders_feed_opens_orders_feed_page(self, driver):
        order_page = OrderFeedPage(driver)
        order_page.open()
        order_page.open_feed()
        assert Url.ORDERS_FEED_PAGE == driver.current_url

    @allure.title('Тест: если кликнуть на ингредиент, появится всплывающее окно с деталями')
    def test_click_ingredient_opens_modal_window(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.click_first_ingredient()
        assert main_page.check_modal_window_ingredient_is_displayed()

    @allure.title('Тест: всплывающее окно закрывается кликом по крестику')
    def test_click_close_in_modal_window_success(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.click_first_ingredient()
        main_page.click_close_in_modal_window_ingredient()
        assert main_page.check_modal_window_ingredient_is_not_displayed()

    @allure.title('Тест: при добавлении ингредиента в заказ, увеличивается каунтер данного ингредиента')
    def test_add_ingredient_in_order_increases_counter(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.drag_and_drop_first_sauce_in_order()
        assert main_page.check_counter_is_one()

    @allure.title('Тест: залогиненный пользователь может оформить заказ')
    def test_click_button_create_order_auth_user_creates_order_successfully(self, driver, login_user):
        main_page = MainPage(driver)
        main_page.open()
        main_page.drag_and_drop_bun()
        main_page.click_button_create_order()
        assert main_page.check_modal_window_order_is_created_is_displayed()