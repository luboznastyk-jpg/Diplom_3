import allure
from urls import Url

class TestPersonalAccount:

    @allure.title('Тест: переход по клику на «Личный кабинет»')
    def test_go_to_personal_account(self, login_user):
        assert Url.PERSONAL_ACCOUNT_PAGE in login_user.driver.current_url


    @allure.title('Тест: переход в раздел «История заказов»')
    def test_go_to_order_history(self, driver, login_user):
        login_user.click_order_history()
        login_user.wait_order_history_opened()

        assert Url.ORDERS_HISTORY_PAGE in driver.current_url

    @allure.title('Тест: выход из аккаунта')
    def test_logout(self, driver, login_user):
        login_user.click_logout()
        login_user.wait_login_opened()

        assert Url.LOGIN_PAGE in driver.current_url