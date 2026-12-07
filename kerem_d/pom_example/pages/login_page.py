

class LoginPage:
    def __init__(self,page):
        self.page = page

    def login_with_user_and_password(self, user_test, password_text):
        print (f"login with user {user_test} and password {password_text}")
        user = self.page.locator("[name='user-name']")

        user.fill(user_test)
        password = self.page.locator("[id='password']")
        password.fill(password_text)

        login_button = self.page.get_by_text("Login")
        login_button.click()

    def get_header(self):
        page_header_text  = self.page.locator("[class='login_logo']").inner_text()
        return page_header_text
