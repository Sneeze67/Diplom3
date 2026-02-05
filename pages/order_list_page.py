import allure
from locators.order_list_locators import OrderListLocators
from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class OrderListPage(BasePage):

    @allure.step('Нажать на заказ')
    def click_order(self):
        self.element_click(OrderListLocators.ORDER_FROM_LIST)
    @allure.step('Получить все заказы в очереди')
    def get_all_ready_orders(self):
        return self.wait_and_find_elements_return_text(OrderListLocators.READY_ORDERS)
    @allure.step("Ожидание видимости текста в модальном окне")
    def wait_until_text_is_visible(self):
        self.wait_for_visibility(OrderListLocators.modal_text) 
    @allure.step('Дождаться появление номера заказа')
    def wait_until_order_number_appears(self):
        WebDriverWait(self.driver, 30).until(
        lambda driver: driver.find_element(*OrderListLocators.indefinite_order_number_header).text != "9999")
        return self.driver.find_element(*OrderListLocators.indefinite_order_number_header).text
    @allure.step('Дождаться пока элемент станет кликабельным')
    def wait_until_element_is_clickable(self,locator):
        wait = WebDriverWait(self.driver, 30)
        result = wait.until(EC.element_to_be_clickable(locator))
        return result