from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://demo.guru99.com/test/newtours/index.php")
    print (f"Page URL: {page.url}")
    user = page.locator("[name='userName']")
    password = page.locator("[name='password']")
    submit = page.get_by_text("Submit")
    user.click()
    user.type("tutorial")
    password.click()
    password.type("tutorial")
    submit.click()

    flights = page.get_by_role("link",name="Flights")
    flights.click()

    buttons = page.query_selector_all("[name='tripType']")
    buttons[1].click()
    from_dropdown = page.locator("[name='fromPort']")
    from_dropdown.select_option("Paris")

    browser.close()
    print ("Test End")