import allure
from urls import Url
from pages.base_page import BasePage
from locators.password_recovery_locators import PasswordRecoveryLocators


class PasswordRecoveryPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step(f'Открыть страницу {Url.FORGOT_PASSWORD_PAGE}')
    def open(self):
        super().open(Url.FORGOT_PASSWORD_PAGE)

    @allure.step(f'Проверить, что url страницы: {Url.FORGOT_PASSWORD_PAGE}')
    def check_url_is_forgot_password(self):
        return self.check_current_url(Url.FORGOT_PASSWORD_PAGE)

    @allure.step('Заполнить поле email: {text}')
    def set_email_input(self, text):
        self.send_keys(PasswordRecoveryLocators.INPUT_EMAIL, text)

    @allure.step('Клик на кнопку "Восстановить"')
    def click_button_recover(self):
        self.click(PasswordRecoveryLocators.BUTTON_RECOVER)

    @allure.step(f'Проверить, что url страницы: {Url.RESET_PASSWORD_PAGE}')
    def check_url_is_reset_password_page(self):
        return self.check_current_url(Url.RESET_PASSWORD_PAGE)

    @allure.step('Клик на иконку с глазом (показать пароль)')
    def click_button_show_password(self):
        self.click(PasswordRecoveryLocators.BUTTON_SHOW_PASSWORD)

    @allure.step('Проверить, что поле "Пароль" активно')
    def check_field_password_is_active(self):
        return self.find_element(PasswordRecoveryLocators.PASSWORD_IS_ACTIVE).is_displayed()