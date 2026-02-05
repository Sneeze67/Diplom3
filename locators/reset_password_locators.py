from selenium.webdriver.common.by import By


class ResetPasswordPageLocators:
    email_code_label = [By.XPATH,'.//label[text()= "Введите код из письма"]']
    show_hide_button = [By.XPATH,"//div[contains(@class, 'input__icon-action')]"]
    active_password_field = [By.XPATH,"//div[contains(@class, 'input_status_active')]"]
    overlay = [By.XPATH,".//div[@class = 'Modal_modal_overlay__x2ZCr']"]