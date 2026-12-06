
from playwright.sync_api import sync_playwright, expect


with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.pepsi.com/")
    expect(page).to_have_url("https://www.pepsi.com/")
    expect(page).to_have_title("Pepsi Official Site | Refreshing the World with Pepsi | Pepsi US")
    expect(
        page,
        message="Page title did not match expected Pepsi US title",
    ).to_have_title("Pepsi Official Site | Refreshing the World with Pepsi | Pepsi USee")
    expect(page.get_by_role("link",name= "FAQ")).to_be_visible(timeout=10000)
    # expect(page.query_selector_all("[class='nav-link-text']")).to_have_count(6, timeout=10000)
    buttons = page.query_selector_all("[class='nav-link-text']")

    for button in buttons:
        print(button.inner_text())
