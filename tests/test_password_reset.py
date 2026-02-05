import allure
import pytest
from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.forgot_password_page import ForgotPasswordPage
from pages.reset_password_page import ResetPasswordPage
from locators.forgot_password_locators import ForgotPasswordPageLocators
from locators.reset_password_locators import ResetPasswordPageLocators
from data import TestUserData
import urls

class TestPasswordReset:
    @allure.title("Перейти на страницу восстановления пароля по кнопке")
    def test_open_reset_password_page_check_if_loaded(self,driver):
        main_page = MainPage(driver)
        main_page.open_page(urls.BASE_URL)
        main_page.check_if_page_loaded()
        main_page.click_login_button()
        login_page = LoginPage(driver)
        login_page.click_reset_password_button()
        forgot_password_page = ForgotPasswordPage(driver)
        forgot_password_page.wait_and_find_element(ForgotPasswordPageLocators.forgot_password_header).is_displayed()
        assert forgot_password_page.get_current_url() == urls.FORGOT_PASSWORD_URL
    @allure.title("Перейти на страницу восстановления пароля и ввести email")
    def test_input_email_reset_password(self,driver):
        main_page = MainPage(driver)
        main_page.open_page(urls.BASE_URL)
        main_page.check_if_page_loaded()
        main_page.click_login_button()
        login_page = LoginPage(driver)
        login_page.click_reset_password_button()
        forgot_password_page = ForgotPasswordPage(driver)
        forgot_password_page.wait_and_find_element(ForgotPasswordPageLocators.forgot_password_header).is_displayed()
        forgot_password_page.wait_and_find_element(ForgotPasswordPageLocators.email_input).send_keys(TestUserData.test_email)
        forgot_password_page.click_reset_button()
        reset_password = ResetPasswordPage(driver)
        reset_password.wait_and_find_element(ResetPasswordPageLocators.email_code_label).is_displayed()
        assert reset_password.get_current_url() == urls.RESET_PASSWORD_URL
    @allure.title("Проверка активации поля ввода пароля при нажатии на кнопку показать/скрыть пароль")
    def test_click_show_hide_password_activate_input(self,driver):
        main_page = MainPage(driver)
        main_page.open_page(urls.BASE_URL)
        main_page.check_if_page_loaded()
        main_page.click_login_button()
        login_page = LoginPage(driver)
        login_page.click_reset_password_button()
        forgot_password_page = ForgotPasswordPage(driver)
        forgot_password_page.wait_and_find_element(ForgotPasswordPageLocators.forgot_password_header).is_displayed()
        forgot_password_page.wait_and_find_element(ForgotPasswordPageLocators.email_input).send_keys(TestUserData.test_email)
        forgot_password_page.click_reset_button()
        reset_password = ResetPasswordPage(driver)
        reset_password.wait_and_find_element(ResetPasswordPageLocators.email_code_label).is_displayed()
        reset_password.check_if_page_loaded()
        reset_password.js_button_click(ResetPasswordPageLocators.show_hide_button)
        assert reset_password.check_if_displayed(ResetPasswordPageLocators.active_password_field)
