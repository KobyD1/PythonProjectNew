# from playwright.sync_api import sync_playwright, expect
# from playwright.sync_api import sync_playwright
from playwright.sync_api import sync_playwright


def playwright_start():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://www.calculator.net/")

        print(f"Page URL: {page.url}")

# main
playwright_start()
