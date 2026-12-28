
from playwright.sync_api import sync_playwright


def playwright_start(url):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto(url)

        print(f"Page URL: {page.url}")

        return page

# main
url = "https://www.ebay.com/"
page  = playwright_start(url)


print ("test end")


