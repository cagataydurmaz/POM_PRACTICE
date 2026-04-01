import json
from ast import Assert

import pytest
from playwright.sync_api import Playwright
from PageObjects.login import LoginPage
from utils.apiBase import APIUtils

with open("Data/credentials.json") as file:
    test_data = json.load(file)
    print(test_data)
    user_credentials_list = test_data["user_credentials"]

@pytest.mark.smoke
@pytest.mark.parametrize("user_credentials",user_credentials_list)
def test_e2e (playwright: Playwright , browserInstance, user_credentials):



    userEmail = user_credentials["userEmail"]
    password = user_credentials["userPassword"]

    api_utils_object = APIUtils()
    order_ID = api_utils_object.createOrder(playwright,user_credentials)

    loginPage = LoginPage(browserInstance)
    loginPage.navigate()

    dashboard_Page = loginPage.login(userEmail,password)

    orderHistory = dashboard_Page.selectOrdersNavLink()
    order_details_page = orderHistory.verifyOrderID(order_ID)

    order_details_page.verifyOderDetailsPage()



# pytest --browser_name chrome -m smoke -n 3 --tracing on --html=report.html





