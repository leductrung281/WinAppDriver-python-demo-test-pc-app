"""
Pytest configuration và fixtures cho automation tests.
"""
import pytest
from datetime import datetime

from utils.driver_factory import DriverFactory
from utils.winappdriver import WinAppDriver
from pages.calculator_page import CalculatorPage
from config.config import CALCULATOR_CAPS, SCREENSHOTS_DIR


@pytest.fixture(scope="function")
def driver() -> WinAppDriver:
    """
    Fixture tạo WinAppDriver session cho mỗi test function.
    Session sẽ tự động đóng sau khi test kết thúc.
    """
    driver = DriverFactory.create_driver(CALCULATOR_CAPS)
    yield driver
    DriverFactory.quit_driver()


@pytest.fixture(scope="class")
def class_driver() -> WinAppDriver:
    """
    Fixture tạo WinAppDriver session cho cả test class.
    Dùng khi muốn share session giữa các test methods trong cùng class.
    """
    driver = DriverFactory.create_driver(CALCULATOR_CAPS)
    yield driver
    DriverFactory.quit_driver()


@pytest.fixture(scope="module")
def module_driver() -> WinAppDriver:
    """
    Fixture tạo WinAppDriver session cho cả test module.
    Dùng khi muốn share session giữa các test functions trong cùng file.
    """
    driver = DriverFactory.create_driver(CALCULATOR_CAPS)
    yield driver
    DriverFactory.quit_driver()


@pytest.fixture(scope="function")
def calculator_page(driver: WinAppDriver) -> CalculatorPage:
    """
    Fixture tạo CalculatorPage instance.
    """
    return CalculatorPage(driver)


@pytest.fixture(scope="class")
def class_calculator_page(class_driver: WinAppDriver) -> CalculatorPage:
    """
    Fixture tạo CalculatorPage instance cho class scope.
    """
    return CalculatorPage(class_driver)


@pytest.fixture(scope="function", autouse=False)
def clear_calculator(calculator_page: CalculatorPage):
    """
    Fixture để clear calculator trước mỗi test.
    Set autouse=True nếu muốn tự động clear.
    """
    yield
    try:
        calculator_page.click_clear()
    except Exception:
        pass


@pytest.fixture(scope="function")
def app_driver():
    """
    Fixture tạo driver cho ứng dụng desktop bất kỳ.
    Sử dụng với pytest.mark.parametrize để truyền app_path.
    """
    def _create_driver(app_path: str):
        return DriverFactory.create_app_driver(app_path)
    
    yield _create_driver
    DriverFactory.quit_driver()


# ==================== Hooks ====================

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Hook để chụp screenshot khi test fail.
    """
    outcome = yield
    report = outcome.get_result()
    
    if report.when == "call" and report.failed:
        driver = DriverFactory.get_driver()
        if driver:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            screenshot_name = f"fail_{item.name}_{timestamp}"
            screenshot_path = SCREENSHOTS_DIR / f"{screenshot_name}.png"
            try:
                driver.save_screenshot(str(screenshot_path))
                print(f"\nScreenshot saved: {screenshot_path}")
            except Exception as e:
                print(f"\nFailed to take screenshot: {e}")


def pytest_configure(config):
    """
    Thêm custom markers.
    """
    config.addinivalue_line("markers", "smoke: Smoke tests")
    config.addinivalue_line("markers", "regression: Regression tests")
    config.addinivalue_line("markers", "calculator: Calculator app tests")
    config.addinivalue_line("markers", "slow: Slow running tests")


def pytest_collection_modifyitems(config, items):
    """
    Tự động thêm markers dựa trên tên test.
    """
    for item in items:
        if "calculator" in item.nodeid.lower():
            item.add_marker(pytest.mark.calculator)
