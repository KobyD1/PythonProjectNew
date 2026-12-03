import math
import random
import time

from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://ecommerce-playground.lambdatest.io/index.php?route=account/register")
    first_name = page.locator("[id='input-firstname']")
    first_name.fill("sami")
    last_name = page.locator("[id='input-lastname']")
    last_name.fill("halabi")
    email = page.locator("[id='input-email']")
    random_text = random.randint(1, 1000)
    email.fill(f"sami{random_text}@gmail.com")
    password = page.locator("[id='input-password']")
    password.fill("sami123456")

    agree= page.locator("[name='agree']")
    agree.click()


    continue_button = page.get_by_text("Continue")
    continue_button.click()
    time.sleep(3)
    exp_text = "Your Account Has Been Created"
    success_message = page.locator("[id='content']").inner_text()

    assert exp_text in success_message  , f"Registration failed act ={page.url} "



    print (f"Page URL: {page.url}")

    browser.close()