from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://parcel-pulse-and-pilots.lovable.app/")
    # expect(page).to_have_title("Electronics, Cars, Fashion, Collectibles, Coupons and More | eBay")

    # assert page.title()== r"Electronics, Cars, Fashion, Collectibles, Coupons and More | eBay"
    # search = page.locator('#gh-ac')
    buttons = page.query_selector_all("[class*='px-3 py-1.5 rounded-md text-sm font-medium text-muted-foreground']")
    buttons[1].click()

    add_driver =page.get_by_role("button", name="Add driver")


    add_driver.click()
    checkbox = page.query_selector_all("[class*='grid place-content-center peer h-4 w-4 shrink-0 rounded-sm border border-primary shadow cursor-pointer focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:cursor-not-allowed disabled:opacity-50 data-[state=checked]:bg-primary data-[state=checked]:text-primary-foreground driver-area-checkbox']")
    browser.close()