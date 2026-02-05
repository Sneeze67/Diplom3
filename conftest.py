import pytest
from selenium import webdriver
import string
import random
import requests
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    browser = request.param
    if browser == "chrome":
        options = ChromeOptions()
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        driver_instance = webdriver.Chrome(options=options)
    else:
        options = FirefoxOptions()
        options.set_preference("dom.webdriver.enabled", True)
        options.set_preference('dom.popup_maximum', 200)
        options.set_preference('dom.disable_beforeunload', True)
        driver_instance = webdriver.Firefox(options=options)
        driver_instance.maximize_window()
    yield driver_instance
    driver_instance.quit()
@pytest.fixture(scope='function')
def generate_random_user_string():
        letters = string.ascii_lowercase
        registers_data = {"email":''.join(random.choice(letters) for i in range(10)) + '@gmail.com',
                   "password": ''.join(random.choice(letters) for i in range(10)),
                   "name": ''.join(random.choice(letters) for i in range(10))}
        payload = registers_data
        try:
            response = requests.post('https://stellarburgers.education-services.ru/api/auth/register', data=payload)
            yield registers_data
        except Exception:
            print(f'Не удалось зарегистрировать пользователя')
        payload2 = response.json()["accessToken"]
        try:
            requests.delete('https://stellarburgers.education-services.ru/api/auth/register', headers={"Authorization": payload2})
        except Exception:
            print(f'Не удалось удалить пользователя')
