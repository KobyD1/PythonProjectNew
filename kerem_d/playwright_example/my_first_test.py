from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.metric-conversions.org/")

    temp_link = page.get_by_role("link", name="Temperature conversion")
    temp_link.click()
    # expect(page).to_have_title("Electronics, Cars, Fashion, Collectibles, Coupons and More | eBay")

    # assert page.title()== r"Electronics, Cars, Fashion, Collectibles, Coupons and More | eBay"
    # search = page.locator('#gh-ac')

    print (f"Page URL: {page.url}")

    browser.close()