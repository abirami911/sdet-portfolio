from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage
import time
def test_valid_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://the-internet.herokuapp.com/login")
        
        login_page = LoginPage(page)
        login_page.login("tomsmith", "SuperSecretPassword!")
        
        assert "Secure Area" in page.content()
        time.sleep(3)
        browser.close()
        
def test_invalid_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://the-internet.herokuapp.com/login")
        
        login_page = LoginPage(page)
        login_page.login("wronguser", "wrongpassword")
        message = login_page.get_flash_message()
        print(message)
        assert "invalid" in message.lower()