from selenium.webdriver.common.by import By

class MainPageLocators:
    login_button = [By.XPATH,'//button[text()="Войти в аккаунт"]']
    open_profile_button = [By.XPATH,'//p[contains(text(), "Личный Кабинет")]']
    constructor_button = [By.XPATH,'.//p[text() = "Конструктор"]']
    order_feed_button = [By.XPATH,".//p[text() = 'Лента Заказов']"]
    ingredient = [By.XPATH, './/img[@class = "BurgerIngredient_ingredient__image__3e-07 ml-4 mr-4"]']
    opened_modal = [By.XPATH,".//section[contains(@class,'modal_opened')]"]
    close_modal_button = [By.XPATH,".//button[contains(@class,'modal__close')]"]
    order_area = [By.XPATH, './/li[@class="BurgerConstructor_basket__listItem__aWMu1 mr-4"][2]/div']
    create_order = [By.XPATH,'.//button[text()="Оформить заказ"]']
    ingredient_counter = [By.XPATH,"(.//p[contains(@class,counter_counter)])[4]"]
    order_area_current_ingredient = [By.XPATH,'.//div[contains(@class, "element_pos_top")]//img[@class = "constructor-element__image"]']
    