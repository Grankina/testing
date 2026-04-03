# conftest.py
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture(scope="function")
def driver():
    # webdriver-manager сам скачает нужную версию ChromeDriver
    service = Service(ChromeDriverManager().install())
    options = webdriver.ChromeOptions()
    # options.add_argument("--headless")  # раскомментируй для фонового режима
    driver = webdriver.Chrome(service=service, options=options)
    driver.maximize_window()
    yield driver          # передаём драйвер в тест
    driver.quit()         # закрываем браузер после теста