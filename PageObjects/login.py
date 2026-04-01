from PageObjects.dashboard import dashboardPage

class LoginPage:
    def __init__(self, page):
        self.page = page

    def navigate(self):
        self.page.goto("https://rahulshettyacademy.com/client")

    def login(self, userEmail, password):
        self.page.get_by_role("button").click()
        self.page.get_by_role("textbox", name="email@example.com").fill(userEmail)
        self.page.get_by_role("textbox", name="enter your passsword").fill(password)
        self.page.get_by_role("button").click()

        dashboard_Page = dashboardPage(self.page)
        return dashboard_Page
