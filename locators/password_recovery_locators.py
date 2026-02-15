from selenium.webdriver.common.by import By

class PasswordRecoveryLocators:
    BUTTON_INPUT = By.XPATH, "//button[@class='button_button__33qZ0 button_button_type_primary__1O7Bx button_button_size_medium__3zxIa']"
    BUTTON_SHOW_PASSWORD = (By.XPATH, "//*[@class='input__icon input__icon-action']")
    PASSWORD_IS_ACTIVE = (By.XPATH, "//*[@class='input pr-6 pl-6 input_type_text input_size_default input_status_active']")
    INPUT_EMAIL = (By.XPATH, "//input[@name='name']")
    BUTTON_RECOVER = (By.XPATH, "//button[normalize-space()='Восстановить']")
    PASSWORD_INPUT = (By.XPATH, "//input[@name='Введите новый пароль']")
    BUTTON_FORGOT_PASSWORD = (By.XPATH, "//*[@href='/forgot-password']")
