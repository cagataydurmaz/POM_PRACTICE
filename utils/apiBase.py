from playwright.sync_api import Playwright

BASE_URL = "https://rahulshettyacademy.com/client"

ordersPayload = {
    "orders": [
        {
            "country": "Turkey",
            "productOrderedId": "6960eae1c941646b7a8b3ed3"
        }
    ]
}

class APIUtils:

    def getToken(self, playwright: Playwright, user_credentials):
        api_request_context = playwright.request.new_context(
            base_url=BASE_URL
        )
        response = api_request_context.post(
            "/api/ecom/auth/login",
            data=user_credentials
        )
        assert response.ok
        return response.json()["token"]

    def createOrder(self, playwright: Playwright, user_credentials):
        token = self.getToken(playwright, user_credentials)
        api_request_context = playwright.request.new_context(
            base_url=BASE_URL
        )
        response = api_request_context.post(
            "/api/ecom/order/create-order",
            data=ordersPayload,
            headers={
                "Authorization": token,
                "content-type": "application/json; charset=utf-8"
            }
        )
        assert response.ok
        return response.json()["orders"][0]