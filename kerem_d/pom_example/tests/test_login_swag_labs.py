from kerem_d.pom_example.pages.login_page import LoginPage


class TestLogin():


    def test_swaglabs_correct_parameters(self,setup_playwright):
        page = setup_playwright
        page.goto("https://www.saucedemo.com/")
        login_page = LoginPage(page)
        login_page.login_with_user_and_password("standard_user", "secret_sauce")
        print ("Test end from test ")













