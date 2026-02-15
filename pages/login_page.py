import allure
from urls import Url
from pages.base_page import BasePage
from locators.password_recovery_locators import PasswordRecoveryLocators
from locators.login_page_locators import LoginPageLocators

class LoginPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)


    @allure.step(f'Открыть страницу {Url.MAIN_PAGE + Url.LOGIN_PAGE}')
    def open(self):
        super().open(Url.MAIN_PAGE + Url.LOGIN_PAGE)

    @allure.step('Нажать на кнопку "Восстановить пароль"')
    def click_button_recover_password(self):
        self.click(PasswordRecoveryLocators.BUTTON_FORGOT_PASSWORD)

    @allure.step(f'Проверить url страницы: {Url.MAIN_PAGE + Url.LOGIN_PAGE}')
    def check_url_is_login_page(self):
        return self.check_current_url(Url.MAIN_PAGE + Url.LOGIN_PAGE)

    @allure.step('Авторизоваться')
    def login(self, email, password):
        self.wait_clickable(LoginPageLocators.LOGIN_BUTTON)
        self.send_keys(LoginPageLocators.EMAIL_INPUT, email)
        self.send_keys(LoginPageLocators.PASSWORD_INPUT, password)
        self.click(LoginPageLocators.LOGIN_BUTTON)

    @allure.step('Дождаться открытия страницы логина')
    def wait_login_page_opened(self):
        self.check_url_is_login_page()