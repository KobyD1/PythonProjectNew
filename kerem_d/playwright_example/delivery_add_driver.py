from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://parcel-pulse-and-pilots.lovable.app/drivers")

    drivers_button = page.locator("[id='nav-drivers']")
    drivers_button.click()
    page_open = page.locator("[id='page-title']")
    page_open_success = page_open.inner_text()

    browser_button = page.get_by_text("Browser drivers")
    browser_button.click()

    add_driver_button = page.get_by_text("+ Add driver")
    add_driver_button.click()

    first_name = page.locator("[id='driver-firstName']")
    first_name.fill("Sami")

    last_name = page.locator("[id='driver-lastName']")
    last_name.fill("Halabi")

    driver_license = page.locator("[id='driver-license']")
    driver_license.fill("1234567")



# example for define by class
    # driver_area_buttons = page.query_selector_all("[class*='data-[state=checked]:text-primary-foreground']")
    # driver_area_buttons[1].click()
    page.get_by_role("checkbox",name='North').click()

    browser.close()
    print("test ends")
