from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.metric-conversions.org/#")
    length_button  =page.get_by_role("link",name= "Length conversion")
    length_button.click()
    act_url = page.url

    assert act_url  == 'https://www.metric-conversions.org/length-conversion.htm',"Page URL is not as expected aflter click on Length button "

    print (f"Page URL: {page.url}")



    browser.close()

    print ("test end")