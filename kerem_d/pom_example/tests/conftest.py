import pytest
from playwright.sync_api import sync_playwright, expect





@pytest.fixture()
def setup_playwright():
    print("### Test start ###")

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        page = browser.new_page()


        yield page
        print("### Test end ###")
        page.close()
        browser.close()

@pytest.fixture()
def setup_playwright_with_users():
    print("### Test start into setup playwright with users###")

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        page = browser.new_page()
        print ("creating 10 users ")

        yield page
        print("### Test end ###")
        page.close()
        browser.close()

# @pytest.fixture()
# def setup_playwright_swaglabs():
#     print("### Test start into setup playwright with users###")
#
#     with sync_playwright() as playwright:
#         browser = playwright.chromium.launch(headless=False)
#         page = browser.new_page()
#         page.goto("https://www.saucedemo.com/")
#         login_page = loginPage(page)
#         product_page = productPage(page)
#         excel_utils = excelUtils
#
#         yield page ,login_page,product_page,excel_utils
#         print("### Test end ###")
#         page.close()
#         browser.close()