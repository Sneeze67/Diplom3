import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from pages.base_page import BasePage
from locators.feed_page_locators import FeedPageLocators

class FeedPage(BasePage):
    def __init__(self,driver):
        super().__init__(driver)
    @allure.title("Дождаться пока загрузится страница")
    def check_if_page_loaded(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.visibility_of_element_located(FeedPageLocators.feed_page_header))