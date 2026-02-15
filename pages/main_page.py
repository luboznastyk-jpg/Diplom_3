from selenium.common.exceptions import NoSuchElementException
import allure
from urls import Url
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from locators.order_page_locators import OrderFeedLocators


class MainPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step(f'Открыть окно {Url.MAIN_PAGE}')
    def open(self):
        super().open(Url.MAIN_PAGE)

    @allure.step(f'Проверить url окна: {Url.MAIN_PAGE}')
    def check_url_is_main_page(self):
        return self.check_current_url(Url.MAIN_PAGE)

    @allure.step('Нажать "Личный кабинет"')
    def click_button_personal_account(self):
        self.click(MainPageLocators.ACCOUNT_BUTTON)

    @allure.step('Нажать Конструктор')
    def click_constructor_header(self):
        self.click(MainPageLocators.CONSTRUCTOR_BUTTON)
        self.wait_visibility(MainPageLocators.INGREDIENTS_LIST)

    @allure.step('Нажать на первый ингредиент')
    def click_first_ingredient(self):
        self.click(MainPageLocators.FIRST_BUN)

    @allure.step('Проверить, что модальное окно ингредиента отображается')
    def check_modal_window_ingredient_is_displayed(self):
        return self.find_element(MainPageLocators.MODAL_WINDOW_INGREDIENT).is_displayed()

    @allure.step('Закрыть модальное окно ингредиента')
    def click_close_in_modal_window_ingredient(self):
        self.click_modal(MainPageLocators.CLOSE_MODAL_WINDOW_INGREDIENT)

    @allure.step('Проверить, что модальное окно ингредиента не отображается')
    def check_modal_window_ingredient_is_not_displayed(self):
        try:
            element = self.find_element(
                MainPageLocators.MODAL_WINDOW_INGREDIENT)
            self.wait_invisibility(MainPageLocators.MODAL_WINDOW_INGREDIENT)
            return not element.is_displayed()
        except NoSuchElementException:
            return True

    @allure.step('Добавить соус в заказ')
    def drag_and_drop_first_sauce_in_order(self):
        self.drag_and_drop(MainPageLocators.FIRST_SAUCE,
                           MainPageLocators.ORDER_INGREDIENTS_LIST)

    @allure.step('Добавить булку в заказ')
    def drag_and_drop_bun(self):
        self.drag_and_drop(MainPageLocators.FIRST_BUN,
                           MainPageLocators.ORDER_INGREDIENTS_LIST)

    @allure.step('Проверить, что значение в счетчике: "1"')
    def check_counter_is_one(self):
        return self.text(MainPageLocators.COUNTER_FIRST_SAUCE) == '1'

    @allure.step('Нажать на кнопку "Оформить заказ"')
    def click_button_create_order(self):
        self.click(MainPageLocators.ORDER_BUTTON)

    @allure.step('Проверить, что модальное окно "Заказ создан" отображается')
    def check_modal_window_order_is_created_is_displayed(self):
        return self.find_element(MainPageLocators.MODAL_WINDOW_ORDER_IS_CREATED).is_displayed()

    @allure.step('Получить id заказа из окна "Заказ создан"')
    def get_id_order(self):
        self.wait_text_locator_is_not_equal_text(
            MainPageLocators.ID_ORDER, '9999')
        el = self.wait_visibility(OrderFeedLocators.ORDER_MODAL_NUMBER)
        return el.text.strip()

    @allure.step('Закрыть модальное окно заказа')
    def click_close_in_modal_window_order(self):
        self.click(MainPageLocators.MODAL_CLOSE_BUTTON)