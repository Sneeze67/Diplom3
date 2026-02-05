import allure
from pages.base_page import BasePage
from locators.login_page_locators import LoginPageLocators

class LoginPage(BasePage):
    def __init__(self,driver):
        super().__init__(driver)
    @allure.step("Клик по кнопке восстановления пароля")
    def click_reset_password_button(self):
        self.wait_and_find_element(LoginPageLocators.reset_password_button).click()
    @allure.step("Войти в личный кабинет")
    def login(self,email,password):
        self.wait_and_find_element(LoginPageLocators.login_input).send_keys(email)
        self.wait_and_find_element(LoginPageLocators.password_input).send_keys(password)
        self.wait_and_find_element(LoginPageLocators.login_button).click()