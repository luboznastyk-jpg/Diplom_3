from selenium.webdriver.common.by import By

class MainPageLocators:
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']/ancestor::a")

    MODAL_WINDOW_ORDER_IS_CREATED = (By.XPATH, "//*[@class='Modal_modal__contentBox__sCy8X pt-30 pb-30']")
    ID_ORDER = (By.XPATH, "//*[@class='Modal_modal__title_shadow__3ikwq Modal_modal__title__2L34m text text_type_digits-large mb-8']")
    FIRST_BUN = (By.XPATH, "(//*[@class='BurgerIngredient_ingredient__1TVf6 ml-4 mr-4 mb-8'])[1]")
    CLOSE_MODAL_WINDOW_INGREDIENT = (By.XPATH, "(//button[@class='Modal_modal__close_modified__3V5XS Modal_modal__close__TnseK'])[1]")
    FIRST_SAUCE = (By.XPATH, "//*[@class='BurgerIngredients_ingredients__list__2A-mT'][2]/*[@class='BurgerIngredient_ingredient__1TVf6 ml-4 mr-4 mb-8'][1]")
    COUNTER_FIRST_SAUCE = (By.XPATH, "//*[@class='BurgerIngredients_ingredients__list__2A-mT'][2]/"
                                 "*[@class='BurgerIngredient_ingredient__1TVf6 ml-4 mr-4 mb-8'][1]//*[@class='counter_counter__num__3nue1']")

    ORDERS_FEED_BUTTON = (By.XPATH, "//p[text()='Лента Заказов']/parent::a")
    ORDER_INGREDIENTS_LIST = (By.XPATH, "//*[@class='constructor-element__price']")
    OVERLAY_PAGE1 = (By.CSS_SELECTOR, 'div.Modal_modal_overlay__x2ZCr')
    OVERLAY_PAGE2 = (By.CSS_SELECTOR, 'img.Modal_modal__loading__3534A')
    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]")
    ACCOUNT_BUTTON = (By.XPATH, "//a[@href='/account']")

    INGREDIENTS_LIST = (By.CSS_SELECTOR, '[class*="BurgerIngredients_ingredients__"]')
    INGREDIENT_CARD = (By.CSS_SELECTOR, '[class*="BurgerIngredient_ingredient__"]')
    INGREDIENT_COUNTER = (By.CSS_SELECTOR, '[class*="counter_counter__"]')
    CONSTRUCTOR_DROPZONE = (By.XPATH, '//span[contains(text(), "Перетяните булочку сюда (верх)")]')
    BUNS_SECTION = (By.XPATH, "//h2[contains(text(),'Булки')]/following-sibling::ul")
    SAUCES_SECTION = (By.XPATH, "//h2[contains(text(),'Соусы')]/following-sibling::ul")
    FIRST_BUN_CARD = (By.XPATH, "//h2[contains(text(),'Булки')]/following::a[contains(@class,'BurgerIngredient_ingredient')][1]")
    FIRST_SAUCE_CARD = (By.XPATH, "//h2[contains(text(),'Соусы')]/following::a[contains(@class,'BurgerIngredient_ingredient')][1]")
    FILLINGS_SECTION = (By.XPATH, "//h2[contains(text(),'Начинки')]/following-sibling::ul")
    ORDER_BUTTON = (By.XPATH, '//button[contains(text(), "Оформить заказ")]')

    MODAL_WINDOW_INGREDIENT = (By.XPATH, "//*[@class='Modal_modal__contentBox__sCy8X pt-10 pb-15']")
    INGREDIENT_MODAL = (By.CSS_SELECTOR, '[class*="Modal_modal__contentBox__"]')
    INGREDIENT_MODAL_STATS = (By.CSS_SELECTOR, '[class*="Modal_modal__statsList__"]')
    MODAL_CLOSE_BUTTON = (By.CSS_SELECTOR, '[class*="Modal_modal__close_modified__"]')
    ORDER_SUCCESS_TEXT = (By.XPATH, '//p[contains(text(), "Ваш заказ начали готовить")]')
