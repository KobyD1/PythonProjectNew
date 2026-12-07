

class LoginPage:
    def __init__(self,page):
        self.page = page

    def login_with_user_and_password(self, user_test, password_text):
        print (f"login with user {user_test} and password {password_text}")
        user_test = self.page.locator("[name='user-name']")

        user_test.fill(user_test)
        password_text = self.page.locator("[id='password']")
        password_text.fill(password_text)

        login_button = self.page.get_by_text("Login")
        login_button.click()
