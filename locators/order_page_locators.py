from selenium.webdriver.common.by import By

class OrderFeedLocators:
    BUTTON_ORDERS_HISTORY = (By.XPATH, "//a[@href='/account/order-history']")
    ORDER_CARD = (By.CSS_SELECTOR, "li[class*='OrderHistory_listItem']")
    ORDERS_LIST = (By.XPATH, "//ul[contains(@class,'OrderFeed_list')]")
    FIRST_ORDER = (By.XPATH, "//*[@class='OrderHistory_listItem__2x95r mb-6'][1]")
    MODAL_ORDER = (By.XPATH, "//*[@class='Modal_orderBox__1xWdi Modal_modal__contentBox__sCy8X p-10']")
    ID_ORDER = (By.XPATH, "//*[@class='text text_type_digits-default']")
    COUNTER_ALL_TIME = (By.XPATH, "//p[contains(.,'Выполнено за') and contains(.,'все')]/following-sibling::p")
    COUNTER_COMPLETED_TODAY = (By.XPATH,"//p[contains(.,'Выполнено за сегодня')]/following-sibling::p")
    BUTTON_LOGOUT = (By.XPATH, "//button[@class='Account_button__14Yp3 text text_type_main-medium text_color_inactive']")
    ORDERS_IN_PROGRESS = (By.XPATH,"//ul[contains(@class,'OrderFeed_orderListReady')]/li",
                          )
    ORDER_MODAL_NUMBER = (By.XPATH,"//div[starts-with(@class,'Modal_modal_') and not(contains(@class,'overlay'))]"
        "//*[contains(@class,'text_type_digits')]",
    )