import pytest
# pytest library — for fixtures, markers, hooks

import os
# os library — for creating folders (os.makedirs)

from playwright.sync_api import Playwright
# import Playwright engine — needed for launching browsers


# ---- HOOK: runs automatically after every test ----
# no connection to test needed — pytest runs it silently
# purpose: saves pass/fail info so fixture can check later, amaç: test geçti mi kaldı mı bilgisini kaydeder
@pytest.hookimpl(hookwrapper=True)  # tells pytest "this is a hook"
def pytest_runtest_makereport(item):  # item = the test that just ran ,az önce biten test
    outcome = yield  # waits for test to finish
    rep = outcome.get_result()  # gets result: passed or failed
    setattr(item, f"rep_{rep.when}", rep)  # saves result on the test
    # now request.node.rep_call.failed works inside browserInstance


# ---- CUSTOM TERMINAL FLAG ----
# runs automatically — no connection to test needed
# purpose: lets you choose browser from terminal , terminalden tarayıcı seçmeni sağlar
def pytest_addoption(parser):  # parser = pytest's option builder
    parser.addoption(
        "--browser_name",  # your custom flag name (underscore, not space!)
        action="store",  # save whatever value user types
        default="chrome",  # if user types nothing → use "chrome"
        help="browser selection: chrome, firefox, or webkit"
    )


# ---- PARAMETRIZE BRIDGE ----
# connects by NAME MATCHING: parametrize label = fixture name = test parameter
# purpose: passes one user dict per test run
@pytest.fixture(scope="session")  # session = read once, use for all tests
def user_credentials(request):  # request = pytest's info toolbox
    return request.param  # request.param = one dict from parametrize list
    # Run 1: returns {"userEmail": "cagatay@...", ...}
    # Run 2: returns {"userEmail": "atalay@...", ...}


# ---- BROWSER FIXTURE ----
# connects by NAME MATCHING: fixture name = test parameter name
# purpose: creates browser, page, tracing, screenshot, cleanup
@pytest.fixture(scope='function')  # function = fresh browser for EACH test
def browserInstance(playwright, request):  # playwright = engine, request = info toolbox
    browser_name = request.config.getoption("browser_name")
    # request.config = terminal settings
    # .getoption("browser_name") = reads --browser_name value from terminal
    # result: "chrome" or "firefox" or "webkit"

    if browser_name == "chrome":
        browser = playwright.chromium.launch(headless=False)  # headed = see browser
    elif browser_name == "firefox":
        browser = playwright.firefox.launch(headless=False)
    elif browser_name == "webkit":
        browser = playwright.webkit.launch(headless=False)


    context = browser.new_context()  # fresh incognito profile
    context.tracing.start(screenshots=True, snapshots=True, sources=True)
    # starts recording — ALWAYS on, no terminal flag needed
    # screenshots=True → photo at every action
    # snapshots=True → saves HTML at every step
    # sources=True → saves your Python code too

    page = context.new_page()  # opens new tab

    yield page
    # gives page to test → test runs → comes back here after test finishes
    # everything below this line = CLEANUP (runs after test)

    os.makedirs("test-results", exist_ok=True)  # creates folder if not exists
    test_name = request.node.name  # gets test name: "test_e2e[user_credentials0]"
    # request.node.name = unique per test run (includes parameter index)

    context.tracing.stop(path=f"test-results/{test_name}-trace.zip")
    # stops recording and saves trace file
    # each test gets its OWN file — no overwriting

    if request.node.rep_call.failed:  # did the test fail? (hook saved this info)
        page.screenshot(path=f"test-results/{test_name}-FAILED.png")
    # takes screenshot ONLY when test fails — saves disk space
    # if test passes → no screenshot

    context.close()  # closes incognito profile
    browser.close()  # closes browser window — no ghost processes