import allure
import pytest
from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.feed_page import FeedPage
from locators.main_page_locators import MainPageLocators
import urls

class TestMainFuctionality:
    @allure.step("Открыть конструктор")
    def test_open_constructor(self,driver):
        feed = FeedPage(driver)
        main_page = MainPage(driver)
        feed.open_page(urls.FEED_URL)
        feed.check_if_page_loaded()
        main_page.open_constructor()
        assert main_page.get_current_url() == f'{urls.BASE_URL}/'
    @allure.step("Открыть ленту заказов")
    def test_open_feed(self,driver):
        feed = FeedPage(driver)
        main_page = MainPage(driver)
        main_page.open_page(urls.BASE_URL)
        main_page.check_if_page_loaded()
        main_page.open_order_feed()
        feed.check_if_page_loaded()
        assert feed.get_current_url() == urls.FEED_URL
    @allure.step("Проверить что данные по ингридиенту отражаются")
    def test_open_ingredient(self,driver):
        main_page = MainPage(driver)
        main_page.open_page(urls.BASE_URL)
        main_page.check_if_page_loaded()
        main_page.element_click(MainPageLocators.ingredient)
        assert main_page.check_if_displayed(MainPageLocators.opened_modal)
    @allure.step("Проверить что модальное окно закрывается при нажатии крестика")
    def test_close_modal(self,driver):
        main_page = MainPage(driver)
        main_page.open_page(urls.BASE_URL)
        main_page.check_if_page_loaded()
        main_page.element_click(MainPageLocators.ingredient)
        main_page.close_modal_window()
        assert len(main_page.find_elements(MainPageLocators.opened_modal)) == 0
    @allure.step("Проверить что каунтер увеличивается при добавлении товара в заказ")
    def test_check_if_counter_updates(self,driver):
        main_page = MainPage(driver)
        main_page.open_page(urls.BASE_URL)
        main_page.check_if_page_loaded()
        current_counter  = main_page.check_counter()
        main_page.check_if_displayed(MainPageLocators.ingredient)
        main_page.add_ingredient_to_order(MainPageLocators.ingredient)
        main_page.check_if_ingredient_added() or main_page.js_drag_and_drop(MainPageLocators.ingredient)
        new_counter = main_page.check_counter()
        assert new_counter > current_counter
    @allure.step("Создание заказа авторизованным пользователем")
    def test_create_order_authorized(self,driver,generate_random_user_string):
        register_data = generate_random_user_string
        main_page = MainPage(driver)
        login_page = LoginPage(driver)
        main_page.open_page(urls.BASE_URL)
        main_page.check_if_page_loaded()
        main_page.click_login_button()
        login_page.login(register_data["email"],register_data["password"])
        main_page.create_order(MainPageLocators.ingredient)
        assert main_page.check_if_displayed(MainPageLocators.opened_modal)