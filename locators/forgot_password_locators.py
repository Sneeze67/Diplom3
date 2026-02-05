from selenium.webdriver.common.by import By


class ForgotPasswordPageLocators:
    forgot_password_header = [By.XPATH,'.//h2[text()= "Восстановление пароля"]']
    email_input = [By.XPATH,".//input"]
    reset_button = [By.XPATH,".//button[text()= 'Восстановить']"]
