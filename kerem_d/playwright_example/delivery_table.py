from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto("https://parcel-pulse-and-pilots.lovable.app/")

    table = page.locator("[id='deliveries-table']")

    headers = table.locator("thead th").all_inner_texts()

    rows_data = []
    for row in table.locator("tbody tr").all():
        for cell in row.locator("td").all_inner_texts():
            print (f"Cell Data: {cell}")

    col_0_values = [
        row.get_by_role("cell").nth(0).inner_text().strip()
        for row in table.locator("tbody tr").all()
    ]
    print(col_0_values)
    browser.close()