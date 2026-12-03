from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.starbucks.com")

    find_link = page.get_by_role("link", name="find a")
    find_link.click()
    find = page.get_by_role("button", name="Filter")
    find.click()
    header = page.locator("[id='LOCATOR_FILTER_HEADING']")
    text = header.inner_text()

    print(f"Header Text: {text}")
    browser.close()
