import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains
import pytest
class BasePage:
    def __init__(self, driver):
        self.driver = driver
    @allure.step('Открыть страницу')
    def open_page(self, url):
        self.driver.get(url)
    @allure.step('Поиск элемента')
    def wait_and_find_element(self, locator, timeout=30):
        WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
        return self.driver.find_element(*locator)
    @allure.step('Кликнуть по элементу')
    def element_click(self,locator):
        element = WebDriverWait(self.driver, 30).until(EC.presence_of_element_located((locator)))
        element.click()
    @allure.step('Найти все элементы')
    def find_elements(self, locator):
        return self.driver.find_elements(*locator)
    @allure.step('Найти все элементы и вернуть их текст')
    def wait_and_find_elements_return_text(self, locator,timeout = 60):
        WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
        elements = self.driver.find_elements(*locator)
        texts = [element.text for element in elements]
        return texts
    @allure.step('Получить текущий URL')
    def get_current_url(self):
        return self.driver.current_url
    @allure.step("Вернуть текст элемента")
    def return_element_text(self,locator):
        return self.wait_and_find_element(locator).text
    @allure.step('Перемещение элемента способом Drag and drop')
    def drag_and_drop(self, element_locator, place_locator):
        action_chains = ActionChains(self.driver)
        return action_chains.drag_and_drop(element_locator, place_locator).perform()
    @allure.title("Проверить наличие элемента на экране")
    def check_if_displayed(self,locator):
        return self.wait_and_find_element(locator).is_displayed()
    @allure.step('Ожидание видимости элемента')
    def wait_for_visibility(self, locator, timeout=7):  
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
    @allure.step('JS button click')
    def js_button_click(self,locator):
        element = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(locator))
        self.driver.execute_script("arguments[0].click();", element)