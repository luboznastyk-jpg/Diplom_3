import allure
from selenium.webdriver.support import expected_conditions as EC

from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage
from urls import Url
from locators.order_page_locators import  OrderFeedLocators


class OrderFeedPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver, timeout=10)

    @allure.step(f'Открыть страницу {Url.ORDERS_FEED_PAGE}')
    def open(self):
        super().open(Url.ORDERS_FEED_PAGE)


    @allure.step('Открыть ленту заказов')
    def open_feed(self):
        self.open()
        self.wait_url_contains('/feed')
        self.wait.until(EC.presence_of_element_located(OrderFeedLocators.ORDER_CARD))

    @allure.step('Получить список заказов из "Ленты заказов"')
    def get_list_orders_feed(self):
        elements = self.find_elements(OrderFeedLocators.ID_ORDER)
        orders_list = []
        for element in elements:
            orders_list.append(element.text)

        return orders_list

    @allure.step('Получить количество заказов за все время')
    def get_counter_all_time(self):
        return self.text(OrderFeedLocators.COUNTER_ALL_TIME)

    @allure.step('Кликнуть по первому заказу')
    def click_first_order(self):
        self.click(OrderFeedLocators.ORDER_CARD)

    @allure.step('Дождаться открытия модального окна заказа')
    def wait_order_modal_opened(self):
        self.wait_visibility(OrderFeedLocators.MODAL_ORDER)

    @allure.step('Проверить, что модальное окно открыто')
    def is_modal_opened(self):
        return self.wait_visibility(OrderFeedLocators.MODAL_ORDER)

    @allure.step('Закрыть модальное окно')
    def close_modal(self):
        self.click(MainPageLocators.MODAL_CLOSE_BUTTON)
        self.wait.until(EC.invisibility_of_element_located(OrderFeedLocators.MODAL_ORDER))


    @allure.step('Проверить, что заказы есть в "Ленте заказов"')
    def check_orders_in_orders_feed(self, orders_list, ids_orders_in_orders_feed):
        for order in orders_list:
            if order not in ids_orders_in_orders_feed:
                return False
        return True

    @allure.step('Получить количество заказов за сегодня')
    def get_counter_today(self):

        return self.text(OrderFeedLocators.COUNTER_COMPLETED_TODAY)

    @allure.step('Проверить номер заказа в списке В работе')
    def is_order_in_progress(self, order_number: str) -> bool:
        self.wait_text_locator_is_not_equal_text(OrderFeedLocators.ORDERS_IN_PROGRESS, 'Все текущие заказы готовы!')
        elements = self.find_elements(OrderFeedLocators.ORDERS_IN_PROGRESS)
        return any(f'0{order_number}' in el.text for el in elements)

