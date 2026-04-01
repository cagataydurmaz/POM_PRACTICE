from PageObjects.orderDetails import OrderDetailsPage
from PageObjects.orderHistory import OrdersHistoryPage


class dashboardPage:
    def __init__(self, page):
        self.page = page

    def selectOrdersNavLink(self):

        self.page.get_by_role("button", name="ORDERS").click()
        orderHistory = OrdersHistoryPage(self.page)
        return orderHistory
