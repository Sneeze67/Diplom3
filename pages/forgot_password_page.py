import allure
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from locators.forgot_password_locators import ForgotPasswordPageLocators

class ForgotPasswordPage(BasePage):
    def __init__(self,driver):
        super().__init__(driver)
    @allure.title("Нажать на кнопку восстановить")
    def click_reset_button(self):
        self.wait_and_find_element(ForgotPasswordPageLocators.reset_button).click()
