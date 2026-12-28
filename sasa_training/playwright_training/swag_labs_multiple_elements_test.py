import time

from playwright.sync_api import sync_playwright, expect
from selenium.webdriver.common.by import By

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.saucedemo.com/")

    print (f"Page URL: {page.url}")

    user_element = page.locator("[id='user-name']")
    user_element.clear()
    user_element.click()     # adding click for training only
    user_element.fill("standard_user")

    pass_element = page.locator("[name='password']")  # done by name instead ID for training
    pass_element.clear()
    pass_element.fill("secret_sauce")
    page.get_by_text("Login").click()
    time.sleep(3)
    product_url = page.url
    print (f"Product URL: {product_url}")
    prices = page.query_selector_all("[class='inventory_item_price']")  # example for working with same elements with the same attibute

    for price in prices :
        price_text = price.inner_text()

        print (f"Price text: {price_text}")
    assert product_url == "https://www.saucedemo.com/inventory.html" , "Page URL is not as expected after login "

    print ("test end")










    browser.close()