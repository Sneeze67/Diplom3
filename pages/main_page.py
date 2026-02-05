import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from pages.base_page import BasePage
from main_page_locators import MainPageLocators
from selenium.webdriver.common.action_chains import ActionChains
class MainPage(BasePage):
    def __init__(self,driver):
        super().__init__(driver)
    @allure.step("Клик по кнопке войти")
    def click_login_button(self):
        self.wait_and_find_element(MainPageLocators.login_button).click()
    @allure.step("Перейти в личный кабинет")
    def open_profile(self):
        self.wait_and_find_element(MainPageLocators.open_profile_button).click()
    @allure.step("Открыть конструктор")
    def open_constructor(self):
        self.wait_and_find_element(MainPageLocators.constructor_button).click()
    @allure.step("Открыть ленту заказов")
    def open_order_feed(self):
        self.wait_and_find_element(MainPageLocators.order_feed_button).click()
    @allure.step("Кликнуть по ингридиенту")
    def click_on_ingredient(self):
        actions = ActionChains(self.driver)
        actions.move_to_element(self.find_ingredient()).pause(0.5).click().perform()
    @allure.title("Закрыть модальное окно")
    def close_modal_window(self):
        self.wait_and_find_element(MainPageLocators.close_modal_button).click()
    @allure.title("Проверить добавился ли элемент в зону заказа")
    def check_if_ingredient_added(self):
        element = self.wait_and_find_element(MainPageLocators.order_area_current_ingredient)
        alt_text = element.get_attribute("alt")
        if alt_text == "Перетяните булочку сюда (верх)":
            return False
        else:
            return True
    @allure.step("JS drag and drop")
    def js_drag_and_drop(self,source_locator):
        source = self.wait_and_find_element(source_locator)
        target = self.wait_and_find_element(MainPageLocators.order_area)
        script = """
            const source = arguments[0];
            const target = arguments[1];
            const dataTransfer = new DataTransfer();

            source.dispatchEvent(new DragEvent('dragstart', {dataTransfer: dataTransfer, bubbles: true}));
            target.dispatchEvent(new DragEvent('dragenter', {dataTransfer: dataTransfer, bubbles: true}));
            target.dispatchEvent(new DragEvent('dragover', {dataTransfer: dataTransfer, bubbles: true}));
            target.dispatchEvent(new DragEvent('drop', {dataTransfer: dataTransfer, bubbles: true}));
            source.dispatchEvent(new DragEvent('dragend', {dataTransfer: dataTransfer, bubbles: true}));
        """
        self.driver.execute_script(script, source, target)
    @allure.step("Добавить ингредиент в заказ")
    def add_ingredient_to_order(self,locator):
        ingredient = self.wait_and_find_element(locator)
        order_area = self.wait_and_find_element(MainPageLocators.order_area)
        self.drag_and_drop(ingredient,order_area)
    @allure.step("Нажать на кнопку сделать заказ")
    def click_create_order_button(self):
        self.wait_and_find_element(MainPageLocators.create_order).click()
    @allure.title("Сделать заказ")
    def create_order(self,locator):
        self.add_ingredient_to_order(locator)
        check_ingredient = self.check_if_ingredient_added()
        if check_ingredient == False:
            self.js_drag_and_drop(locator)
        self.click_create_order_button()
    @allure.title("Проверить счетчик")
    def check_counter(self):
        counter = self.wait_and_find_element(MainPageLocators.ingredient_counter).text
        print(counter)
        return int(counter)
    @allure.title("Проверить загрузку страницы")
    def check_if_page_loaded(self):
        wait = WebDriverWait(self.driver, 10)
        active_link = wait.until(EC.visibility_of_element_located(MainPageLocators.ingredient))
        return active_link.is_displayed()
