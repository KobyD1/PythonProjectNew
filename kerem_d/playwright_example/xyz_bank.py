import time

from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.globalsqa.com/angularJs-protractor/BankingProject/#/login")
    time.sleep(3)
    buttons = page.query_selector_all("[class='btn btn-primary btn-lg']")
    buttons[0].click()
    print ("test end")