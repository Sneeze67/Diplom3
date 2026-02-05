from selenium.webdriver.common.by import By

class OrderListLocators:
    ORDER_POPUP = (By.XPATH, './/*[@class="Modal_orderBox__1xWdi Modal_modal__contentBox__sCy8X p-10"]')
    DONE_TODAY = (By.XPATH, './/p[contains(text(), "за сегодня")]/following-sibling::p')
    DONE_ALL_TIME = (By.XPATH, './/p[contains(text(), "за все время")]/following-sibling::p')
    READY_ORDERS = (By.XPATH,"//li[contains(@class, 'text') and contains(@class, 'text_type_digits-default') and contains(@class, 'mb-2')]")
    ORDER_FROM_LIST = (By.XPATH,'.//li[@class="OrderHistory_listItem__2x95r mb-6"][1]')
    indefinite_order_number_header = (By.XPATH,".//h2[contains(@class,'Modal')]")
    modal_text = (By.XPATH, ".//p[text()='Ваш заказ начали готовить']")
    order_number = [By.XPATH, './/*[@class="Modal_modal__title_shadow__3ikwq Modal_modal__title__2L34m '
                          'text text_type_digits-large mb-8"]']

    def order_number_in_list(order_number):
        return By.XPATH, (f'.//*[@class="OrderHistory_textBox__3lgbs mb-6"]/p[@class="text text_type_digits-default" and contains(text(), "{order_number}")]')