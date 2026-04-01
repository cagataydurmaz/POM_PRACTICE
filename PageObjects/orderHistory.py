# Bunu sil: from orderDetails import OrderDetailsPage
# Yerine bunu yapıştır:
# HATA BURADAYDI: from orderDetails import OrderDetailsPage
# ÇÖZÜM: Başına klasör ismini ekliyoruz.

from PageObjects.orderDetails import OrderDetailsPage

class OrdersHistoryPage:
    def __init__(self, page):
        self.page = page

    def verifyOrderID(self, order_ID):
        row = self.page.locator("tr").filter(has_text= order_ID)
        row.get_by_role("button", name="View").click()
        order_details_page = OrderDetailsPage(self.page)
        return order_details_page



