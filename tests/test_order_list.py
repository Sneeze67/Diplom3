import allure
import pytest
from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.order_list_page import OrderListPage
from locators.order_list_locators import OrderListLocators
from locators.main_page_locators import MainPageLocators
from pages.feed_page import FeedPage
import urls

class TestOrderList:
    @allure.title("Просмотреть заказ")
    def test_get_orders(self,driver):
        order_list = OrderListPage(driver)
        order_list.open_page(urls.FEED_URL)
        order_list.click_order()
    @allure.title("Проверить что заказ пользователя отображаетсяв ленте")
    def test_user_order_in_feed(self,driver,generate_random_user_string):
        register_data = generate_random_user_string
        order_list = OrderListPage(driver)
        main_page = MainPage(driver)
        login_page = LoginPage(driver)
        main_page.open_page(urls.BASE_URL)
        main_page.check_if_page_loaded()
        main_page.click_login_button()
        login_page.login(register_data["email"],register_data["password"])
        main_page.create_order(MainPageLocators.ingredient)
        order_list.wait_until_order_number_appears()
        order_number = '#0' + main_page.return_element_text(OrderListLocators.order_number)
        order_list.js_button_click(MainPageLocators.close_modal_button)
        order_list.wait_until_element_is_clickable(MainPageLocators.order_feed_button)
        order_list.js_button_click(MainPageLocators.order_feed_button)
        assert order_list.wait_and_find_element(OrderListLocators.order_number_in_list(order_number))
    @allure.title('Cчётчик {counter_type}')
    @pytest.mark.parametrize("counter_type, locator", [("Выполнено за всё время", OrderListLocators.DONE_ALL_TIME),
                                                       ("Выполнено за сегодня", OrderListLocators.DONE_TODAY)])
    def test_if_counter_updated(self,driver,counter_type,locator,generate_random_user_string):
        register_data = generate_random_user_string
        main_page = MainPage(driver)
        login_page = LoginPage(driver)
        order_list = OrderListPage(driver)
        feed_page = FeedPage(driver)
        main_page.open_page(urls.BASE_URL)
        main_page.check_if_page_loaded()
        main_page.click_login_button()
        login_page.login(register_data["email"],register_data["password"])
        main_page.check_if_page_loaded()
        main_page.open_order_feed()
        current_orders = int(order_list.wait_and_find_element(locator).text)
        main_page.open_page(urls.BASE_URL)
        main_page.check_if_page_loaded()
        main_page.create_order(MainPageLocators.ingredient)
        order_list.js_button_click(MainPageLocators.close_modal_button)
        order_list.js_button_click(MainPageLocators.order_feed_button)
        feed_page.check_if_page_loaded()
        new_order_count = int(order_list.wait_and_find_element(locator).text)
        assert current_orders < new_order_count
    @allure.title('Полученный заказ перемещается в блок "В работе"')
    def test_order_in_process_list(self, driver,generate_random_user_string):
        register_data = generate_random_user_string
        order_list = OrderListPage(driver)
        main_page = MainPage(driver)
        login_page = LoginPage(driver)
        main_page.open_page(urls.BASE_URL)
        main_page.check_if_page_loaded()
        main_page.click_login_button()
        login_page.login(register_data["email"],register_data["password"])
        main_page.check_if_page_loaded()
        main_page.open_constructor()
        main_page.create_order(MainPageLocators.ingredient)
        order_list.wait_until_order_number_appears()
        order_number = '0' + main_page.return_element_text(OrderListLocators.order_number)
        order_list.js_button_click(MainPageLocators.close_modal_button)
        order_list.js_button_click(MainPageLocators.order_feed_button)
        all_orders = order_list.get_all_ready_orders()
        assert order_number in all_orders