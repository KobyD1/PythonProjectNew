from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.starbucks.com")

    gift_card = page.get_by_role("link", name="Gift Cards")
    gift_card.click()
    current_url = page.url
    assert current_url == "https://www.starbucks.com/gift", "unsuccssful navigation to gift card page"

    print (f"Page URL: {current_url}")

    browser.close()