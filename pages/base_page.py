from locators.main_page_locators import MainPageLocators
import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver, timeout=15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    @allure.step('Дождаться, что элемент видим')
    def wait_visibility(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    @allure.step('Дождаться, что элемент не видим')
    def wait_invisibility(self, locator):
        WebDriverWait(self.driver, 15).until(
            EC.invisibility_of_element_located(locator))

    @allure.step('Дождаться закрытия оверлея')
    def wait_overlay_invisibility(self):
        self.wait_invisibility(MainPageLocators.OVERLAY_PAGE1)
        self.wait_invisibility(MainPageLocators.OVERLAY_PAGE2)

    @allure.step('Дождаться кликабельности')
    def wait_clickable(self, locator):
        WebDriverWait(self.driver, 5).until(
            EC.element_to_be_clickable(locator))

    @allure.step('Дождаться перехода по Url')
    def wait_url(self, url):
        WebDriverWait(self.driver, 5).until(EC.url_to_be(url))

    @allure.step('Дождаться смены текста')
    def wait_text_locator_is_not_equal_text(self, locator, text):
        WebDriverWait(self.driver, 20).until(
            lambda driver: self.text(locator) != text)

    @allure.step('Найти элемент')
    def find_element(self, locator):
        self.wait_visibility(locator)
        return self.driver.find_element(*locator)

    @allure.step('Найти элементы')
    def find_elements(self, locator):
        self.wait_visibility(locator)
        return self.driver.find_elements(*locator)

    @allure.step('Нажать элемент')
    def click(self, locator):
        self.wait_overlay_invisibility()
        self.wait_clickable(locator)
        self.find_element(locator).click()

    @allure.step('Нажать элемент модального окна')
    def click_modal(self, locator):
        self.wait_clickable(locator)
        self.find_element(locator).click()

    @allure.step('Получить текст элемента')
    def text(self, locator):
        self.wait_visibility(locator)
        return self.find_element(locator).text

    @allure.step('Заполнить текст элемента')
    def send_keys(self, locator, text):
        self.wait_visibility(locator)
        self.find_element(locator).clear()
        self.find_element(locator).send_keys(text)


    def open(self, url):
        self.driver.get(url)
        self.wait_overlay_invisibility()

    def switch_to_window(self, number):
        windows = self.driver.window_handles
        self.driver.switch_to.window(windows[number])

    def scroll_to_element(self, locator):
        self.wait_visibility(locator)
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step('Проверить текущий Url')
    def check_current_url(self, url):

            try:
                self.wait_url(url)
            except Exception:
                return False
            return self.driver.current_url == url

    @allure.step('Перетащить элемент на другой элемент')
    def drag_and_drop(self, locator_source, locator_destination):
        js = """
        const dataTransfer = new DataTransfer();
        ['dragstart', 'dragenter', 'dragover', 'drop', 'dragend']
            .forEach(eventType => {
                const event = new DragEvent(eventType, {
                    bubbles: true,
                    cancelable: true,
                    dataTransfer
                });
                (eventType === 'dragstart' || eventType === 'dragend' 
                    ? arguments[0] 
                    : arguments[1]
                ).dispatchEvent(event);
            });
        """
        self.driver.execute_script(js, self.find_element(
            locator_source), self.find_element(locator_destination))


    @allure.step('Дождаться готовности страницы')
    def wait_page_ready(self):
        self.wait.until(lambda d: d.execute_script('return document.readyState') == 'complete')

    @allure.step('Дождаться, что URL содержит: {part}')
    def wait_url_contains(self, part):
        self.wait.until(EC.url_contains(part))

