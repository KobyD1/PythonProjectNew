from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.saucedemo.com/")
    user =page.locator("[id='user-name']")
    user.fill("standard_user")
    password= page.locator("[id='password']")
    password. fill("secret_sauce")
    # get locator by name even we by ID for training only
    # login_button = page.locator("[name='login-button']")
    login_button = page.get_by_text("Login")
    login_button.click()
    current_url = page.url
    select_dropdown = page.locator("[class='product_sort_container']")
    select_dropdown.select_option("Price (low to high)")
    select_dropdown.select_option(index=2)
    prices =page.query_selector_all("[class='inventory_item_price']")

    for price in prices:
        text = price.inner_text()
        print (text)

    browser.close()


