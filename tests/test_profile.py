import allure
import pytest
from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.profile_page import ProfilePage
from locators.profile_page_locators import ProfilePageLocators
from locators.login_page_locators import LoginPageLocators
import urls

class TestPersonalCabinet:
    @allure.title("Проверка перехода в личный кабинет с главной страницы")
    def test_open_profile(self,driver,generate_random_user_string):
        register_data = generate_random_user_string
        main_page = MainPage(driver)
        main_page.open_page(urls.BASE_URL)
        main_page.check_if_page_loaded()
        main_page.click_login_button()
        login_page = LoginPage(driver)
        login_page.login(register_data["email"],register_data["password"])
        main_page.check_if_page_loaded()
        main_page.open_profile()
        profile_page = ProfilePage(driver)
        profile_page.check_if_displayed(ProfilePageLocators.logout_button)
        assert profile_page.get_current_url() == urls.PROFILE_URL
    @allure.title("Проверка перехода в личный кабинет с главной страницы")
    def test_open_order_histroy(self,driver,generate_random_user_string):
        register_data = generate_random_user_string
        main_page = MainPage(driver)
        main_page.open_page(urls.BASE_URL)
        main_page.check_if_page_loaded()
        main_page.click_login_button()
        login_page = LoginPage(driver)
        login_page.login(register_data["email"],register_data["password"])
        main_page.check_if_page_loaded()
        main_page.open_profile()
        profile_page = ProfilePage(driver)
        profile_page.open_order_history()
        assert profile_page.get_current_url() == urls.ORDER_HISTORY_URL
    @allure.title("Проверка выхода из личного кабинета")
    def test_logout(self,driver,generate_random_user_string):
        register_data = generate_random_user_string
        main_page = MainPage(driver)
        main_page.open_page(urls.BASE_URL)
        main_page.check_if_page_loaded()
        main_page.click_login_button()
        login_page = LoginPage(driver)
        login_page.login(register_data["email"],register_data["password"])
        main_page.check_if_page_loaded()
        main_page.open_profile()
        profile_page = ProfilePage(driver)
        profile_page.check_if_displayed(ProfilePageLocators.logout_button)
        profile_page.logout()
        login_page.check_if_displayed(LoginPageLocators.login_input)
        assert login_page.get_current_url() == urls.LOGIN_URL