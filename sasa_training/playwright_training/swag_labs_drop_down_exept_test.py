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
    expect (pass_element).not_to_be_visible()  # by ellement

    expect (page).to_have_url("https://www.saucedemo.com/inventory.html")  # by page
    product_url = page.url
    print (f"Product URL: {product_url}")
    # drop_down_element = page.locator("[class='product_sort_container']")
    select_drop_down = page.locator("[class='product_sort_container']")
    select_drop_down.select_option("Price (low to high)")
    select_drop_down.select_option(index=2)
    # drop_down_select = drop_down_element.select()
    # drop_down_element.select_by_value(index=2)

    print ("test end")










    browser.close()