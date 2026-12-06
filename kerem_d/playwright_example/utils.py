from playwright.sync_api import sync_playwright, expect


class Utils:
    def __init__(self):
        pass


    def start_test(self,url):
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False)
            page = browser.new_page()
            page.goto(url)
            self.browser = browser
            print(f"Page URL: {page.url}")
            return page

    def end_test(self):
        print ("end test")
