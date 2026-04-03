# tests/test_form.py
import allure
import pytest

from pages.form_page import FormPage

@allure.feature("Форма регистрации")
@allure.story("Позитивный сценарий — успешная отправка формы")

def test_form_submission(driver):
    page = FormPage(driver)

    alert_text = (
        page
        .open()
        .enter_name("Ivan Petrov")
        .enter_password("secret123")
        .select_drinks()
        .select_color_yellow()
        .select_automation_yes()
        .enter_email("ivan@example.com")
        # Число инструментов и самый длинный — нужно посмотреть на странице вручную
        # Например, если инструментов 6 и самый длинный "Selenium WebDriver":
        .enter_message("5, Katalon Studio")
        .click_submit()
        .get_alert_text()
    )

    assert alert_text == "Message received!", f"Ожидали алерт 'Message received!', получили: '{alert_text}'"