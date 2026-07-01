import os
import logging
import pytest
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

SCREENSHOTS_DIR = "reports/screenshots"
logger = logging.getLogger("monster_tests")


def pytest_configure(config):
    os.makedirs("reports", exist_ok=True)
    os.makedirs(SCREENSHOTS_DIR, exist_ok=True)


@pytest.fixture(scope="function")
def driver(request):
    options = Options()
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")

    _driver = webdriver.Chrome(options=options)
    _driver.implicitly_wait(5)

    yield _driver

    if hasattr(request.node, "rep_call"):
        if request.node.rep_call.passed:
            logger.info(f"[RESULT] test='{request.node.name}' -> PASSED")
        else:
            logger.error(f"[RESULT] test='{request.node.name}' -> FAILED")

    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        test_name = request.node.name.replace("/", "_")
        screenshot_path = f"{SCREENSHOTS_DIR}/{test_name}_{timestamp}.png"
        _driver.save_screenshot(screenshot_path)

    _driver.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)
