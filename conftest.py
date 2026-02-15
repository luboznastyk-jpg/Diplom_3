import pytest
from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.personal_account_page import PersonalAccountPage
from helpers.browser_factory import BrowserFactory
from data import USER_DATA

@pytest.fixture(params=['chrome', 'firefox'])
def driver(request):
    driver = BrowserFactory.get_driver(request.param, headless=False)
    yield driver
    driver.quit()

@pytest.fixture
def login_user(driver):
    main_page = MainPage(driver)
    login_page = LoginPage(driver)
    personal_page = PersonalAccountPage(driver)
    main_page.open()
    personal_page.click_personal_account()
    login_page.login(USER_DATA['EMAIL'], USER_DATA['PASSWORD'])
    personal_page.click_personal_account()
    personal_page.wait_profile_opened()

    return personal_page



