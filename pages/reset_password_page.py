import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from pages.base_page import BasePage
from locators.reset_password_locators import ResetPasswordPageLocators

class ResetPasswordPage(BasePage):
    def __init__(self,driver):
        super().__init__(driver)
    @allure.title("Проверить загрузку страницы")
    def check_if_page_loaded(self):
        WebDriverWait(self.driver, 30).until(EC.invisibility_of_element_located(ResetPasswordPageLocators.overlay))
