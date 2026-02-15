import allure
from pages.password_recovery_page import PasswordRecoveryPage
from pages.login_page import LoginPage
from helpers.generators import generate_email_for_recover_password


@allure.feature("Восстановление пароля")
class TestPasswordRecovery:

    @allure.title('Тест: переход на страницу восстановления пароля по кнопке «Восстановить пароль»')
    def test_click_button_password_recovery_opens_reset_password_page(self, driver):
        login_page = LoginPage(driver)
        forgot_password_page = PasswordRecoveryPage(driver)
        login_page.open()
        login_page.click_button_recover_password()
        assert forgot_password_page.check_url_is_forgot_password()

    @allure.title('Тест: ввод почты и клик по кнопке «Восстановить»')
    def test_set_email_input_click_recovery_button_opens_password_recovery_page(self, driver):
        page = PasswordRecoveryPage(driver)
        page.open()
        email = generate_email_for_recover_password()
        page.set_email_input(email)
        page.click_button_recover()
        assert page.check_url_is_reset_password_page()

    @allure.title('Тест: клик по кнопке показать/скрыть пароль делает поле активным — подсвечивает его')
    def test_click_button_show_password_makes_password_field_active(self, driver):
        page = PasswordRecoveryPage(driver)
        page.open()
        email = generate_email_for_recover_password()
        page.set_email_input(email)
        page.click_button_recover()
        page.wait_overlay_invisibility()
        page.click_button_show_password()
        assert page.check_field_password_is_active()