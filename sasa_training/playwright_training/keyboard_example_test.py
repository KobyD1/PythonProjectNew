from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://advantageonlineshopping.com/#/")

    search_button  = page.locator("[id='menuSearch']")
    search_button.click()
    search_menu = page.get_by_placeholder("Search AdvantageOnlineShopping.com")
    search_menu.click()
    search_menu.clear()
    search_menu.type("Speaker")
    page.keyboard.press("Enter")
# more examples for keyboard actions
    # page.keyboard.press("ArrowDown")
    # page.keyboard.press("Tab")

    print (f"Page URL: {page.url}")



    browser.close()