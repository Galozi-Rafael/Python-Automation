class LoginPage:
    
    def __init__(self, page):
        self.page = page

    def navigate(self):
        self.page.goto("https://demo.applitools.com/")

    def fill_username(self, username):
        self.page.fill("#username", username)

    def fill_password(self, password):
        self.page.fill("#password", password)

    def click_sign_in(self):
        self.page.click("#log-in")

    