import pytest
# pytest library

from pytest_bdd import given, then, when, parsers, scenarios
# given, when, then → connects feature file steps to Python functions
# parsers → catches variable values from Examples table
# scenarios → connects this file to the feature file

from PageObjects.login import LoginPage
# import LoginPage from page object file
# NOT from test_e2e — that is a test file, not a page object

from utils.apiBase import APIUtils
# API helper class


scenarios("features/orderTransaction.feature")
# "this file runs the scenarios in that feature file"
# pytest reads feature file first, then comes here
# path is relative to this file's location


@pytest.fixture
def shared_data():
    return {}
# empty dictionary — carries data between steps
# each step PUTS data in: shared_data["key"] = value
# next step READS data out: value = shared_data["key"]
# needed because each step is a separate function


# ---- STEP 1: Create order ----
@given(parsers.parse('place the item order with "{username}" and "{password}"'))
# @given → matches "Given" step in feature file
# parsers.parse → catches "{username}" and "{password}" values
# these values come from Examples table as STRINGS, not as a dict
def place_item_order(playwright, username, password, shared_data):
    # playwright → API engine (comes from conftest)
    # username → "durmazcagatay@gmail.com" (string from Examples table)
    # password → "28191996.cD" (string from Examples table)
    # shared_data → empty dict (to share data with other steps)

    creds = {}
    creds["userEmail"] = username
    creds["userPassword"] = password
    # build a dict from two separate strings
    # APIUtils needs a dict, but Examples gives strings
    # we use "creds" NOT "user_credentials" — to avoid name conflict with conftest fixture

    api_utils_object = APIUtils()
    order_ID = api_utils_object.createOrder(playwright, creds)
    # create order via API → returns order_ID
    # "creds" has different name but APIUtils still works
    # because function calls match by POSITION not by NAME

    shared_data["order_ID"] = order_ID
    # save order_ID — later steps will need it


# ---- STEP 2: Open the website ----
@given("the user is on landing page")
# no variables → no parsers.parse needed
def user_on_landing_page(browserInstance, shared_data):
    # browserInstance → browser page (comes from conftest fixture)

    loginPage = LoginPage(browserInstance)
    loginPage.navigate()
    # opens the website

    shared_data["login_page"] = loginPage
    # save loginPage — next step will need it


# ---- STEP 3: Login ----
@when(parsers.parse('I login to portal with "{username}" and "{password}"'))
# @when → matches "When" step in feature file
def login_to_portal(username, password, shared_data):
    # username, password → same values from Examples table again

    loginPage = shared_data["login_page"]
    # read loginPage that previous step saved

    dashboard_Page = loginPage.login(username, password)
    # fill email, password, click login → returns dashboardPage

    shared_data["dashboard_Page"] = dashboard_Page
    # save for next step


# ---- STEP 4: Go to orders page ----
@when("navigate to orders page")
def navigate_to_orders_page(shared_data):
    dashboard_Page = shared_data["dashboard_Page"]
    # read from previous step

    orderHistory = dashboard_Page.selectOrdersNavLink()
    # click ORDERS button → returns OrdersHistoryPage

    shared_data["orderHistory"] = orderHistory
    # save for next step


# ---- STEP 5: Select the order ----
@when("select the orderID")
def select_order_ID(shared_data):
    orderHistory = shared_data["orderHistory"]
    # read from previous step

    order_details_page = orderHistory.verifyOrderID(shared_data["order_ID"])
    # shared_data["order_ID"] → order ID from step 1
    # find the order row → click View → returns OrderDetailsPage

    shared_data["order_details_page"] = order_details_page
    # save for next step


# ---- STEP 6: Verify the message ----
@then("order message is successfully displayed")
# @then → matches "Then" step in feature file
# do NOT write "Then" inside the quotes — @then already adds it
def order_message_successfully_displayed(shared_data):
    order_details_page = shared_data["order_details_page"]
    # read from previous step

    order_details_page.verifyOderDetailsPage()
    # checks "Thank you for Shopping With Us" message
    # found → test PASSES
    # not found → test FAILS


# ============================================
# CRITICAL POINTS — MOST COMMON MISTAKES
# ============================================

# MISTAKE 1: "Scenario" with Examples table
# ❌ Scenario: Test name → Examples does not work
# ✅ Scenario Outline: Test name → Examples works

# MISTAKE 2: double "Then" in step definition
# ❌ @then("Then order message...") → "Then" written twice
# ✅ @then("order message...") → just the text after Then

# MISTAKE 3: importing from test file
# ❌ from test_e2e import LoginPage → wrong source
# ✅ from PageObjects.login import LoginPage → correct source

# MISTAKE 4: variable name conflict with conftest fixture
# ❌ user_credentials = {} → same name as conftest fixture
# ✅ creds = {} → different name, no conflict

# MISTAKE 5: wrong method names
# ❌ orderHistory.selectOrder() → does not exist in your page object
# ✅ orderHistory.verifyOrderID() → your actual method name

# MISTAKE 6: missing quotes in feature file
# ❌ <username> → parsers.parse cannot catch the value
# ✅ "<username>" → parsers.parse catches it correctly

# MISTAKE 7: confusing name matching with position matching
# fixtures → NAME matching (same name required)
# function calls → POSITION matching (name does not matter)
# creds goes to position 2 → APIUtils receives it as user_credentials