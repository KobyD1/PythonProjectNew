from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://parcel-pulse-and-pilots.lovable.app/")
    # expect(page).to_have_title("Electronics, Cars, Fashion, Collectibles, Coupons and More | eBay")

    # assert page.title()== r"Electronics, Cars, Fashion, Collectibles, Coupons and More | eBay"
    # search = page.locator('#gh-ac')
    button  = page.get_by_text("Add delivery")
    button.click()
    print (f"Page URL: {page.url}")

    browser.close()