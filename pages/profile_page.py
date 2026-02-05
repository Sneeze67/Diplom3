import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from pages.base_page import BasePage
from locators.profile_page_locators import ProfilePageLocators
import urls

class ProfilePage(BasePage):
    def __init__(self,driver):
        super().__init__(driver)
    @allure.title("Открыть историю заказов")
    def open_order_history(self):
        self.wait_and_find_element(ProfilePageLocators.order_history).click()
    @allure.title("Выйти из личного кабинета")
    def logout(self,timeout = 30):
        self.wait_and_find_element(ProfilePageLocators.logout_button).click()
        WebDriverWait(self.driver, timeout).until(EC.url_to_be(urls.LOGIN_URL))