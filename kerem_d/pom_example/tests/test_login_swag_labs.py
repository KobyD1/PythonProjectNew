from kerem_d.pom_example.pages.login_page import LoginPage
from kerem_d.pom_example.pages.product_page import ProductPage


class TestLogin():


    def test_swaglabs_correct_parameters(self,setup_playwright):
        page = setup_playwright
        page.goto("https://www.saucedemo.com/")
        login_page = LoginPage(page)
        login_page.login_with_user_and_password("standard_user", "secret_sauce")
        print ("Test end from test ")

    def test_page_header_text(self,setup_playwright):
        page = setup_playwright
        page.goto("https://www.saucedemo.com/")
        login_page = LoginPage(page)
        text = login_page.get_header()
        assert text == "Swag Labs","Page header text is not as expected"


    def test_prices(self,setup_playwright):
        page = setup_playwright
        page.goto("https://www.saucedemo.com/")

        login_page = LoginPage(page)
        product_page = ProductPage(page)
        login_page.login_with_user_and_password("standard_user", "secret_sauce")
        product_page.verify_prices_content()














