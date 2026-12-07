

class LoginPage:
    def __init__(self,page):
        self.page = page

    def login_with_user_and_password(self,user,password):
        print (f"login with user {user} and password {password}")
        user = self.page.locator("[name='user-name']")

        user.fill("standard_user")
        password = self.page.locator("[id='password']")
        password.fill("secret_sauce")

        login_button = self.page.get_by_text("Login")
        login_button.click()
