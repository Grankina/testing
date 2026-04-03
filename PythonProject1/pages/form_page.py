# pages/form_page.py
from seleniumpagefactory.Pagefactory import PageFactory

import allure

URL = "https://practice-automation.com/form-fields/"



class FormPage(PageFactory):  # ← наследуемся от PageFactory, не от object

    def __init__(self, driver):
        self.driver = driver
        self.timeout = 10       # явное ожидание для всех элементов (секунды)
        self.highlight = True
        super().__init__()# подсвечивает элемент в браузере при взаимодействии

    # --- Словарь локаторов — это и есть Page Factory в Python ---
    # Ключ словаря становится атрибутом класса — готовым WebElement
    # Формат: "имя_элемента": ('СПОСОБ_ПОИСКА', 'селектор')
    locators = {
        # CSS селекторы
        "name_input":      ('ID', "name-input"),
        "password_input":  ('CSS', "input[type='password']"),
        "automation_yes":  ('CSS', "option[value='yes']"),
        "message_input":   ('XPATH', "//textarea[@name='message']"),

        # XPath селекторы
        "drink_milk":      ('ID', "drink2"),
        "drink_coffee":    ('ID', "drink3"),
        "submit_button":   ('XPATH', "//button[@class='custom_btn btn_hover']"),

        # ID селекторы
        "color_select":    ('ID', "color3"),
        "email_input":     ('ID', "email"),
    }

    # --- Методы — Fluent паттерн (каждый возвращает self) ---

    @allure.step("Открыть страницу формы")
    def open(self):
        self.driver.get(URL)
        return self

    @allure.step("Ввести имя: {name}")
    def enter_name(self, name: str):
        # PageFactory уже знает где name_input — просто вызываем метод
        self.name_input.set_text(name)
        return self

    @allure.step("Ввести пароль")
    def enter_password(self, password: str):
        self.password_input.set_text(password)
        return self

    @allure.step("Выбрать напитки: Milk и Coffee")
    def select_drinks(self):
        self.drink_milk.click_button()
        self.drink_coffee.click_button()
        return self

    @allure.step("Выбрать цвет: Yellow")
    def select_color_yellow(self):
        self.color_select.click_button()
        return self

    @allure.step("Выбрать 'Yes' в поле автоматизации")
    def select_automation_yes(self):
        self.automation_yes.click_button()
        return self

    @allure.step("Ввести email: {email}")
    def enter_email(self, email: str):
        self.email_input.set_text(email)
        return self

    @allure.step("Ввести сообщение")
    def enter_message(self, message: str):
        self.message_input.set_text(message)
        return self

    @allure.step("Нажать Submit")
    def click_submit(self):
        button = self.submit_button
        self.driver.execute_script("arguments[0].click();", button)
        return self

    @allure.step("Получить текст алерта")
    def get_alert_text(self) -> str:
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as ec
        alert = WebDriverWait(self.driver, 10).until(ec.alert_is_present())
        text = alert.text
        alert.accept()
        return text