import pytest
from selenium import webdriver
from datetime import datetime
import os

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):

    outcome = yield
    report = outcome.get_result()
    if report.when == 'call':
        driver = item.funcargs.get('driver')
        if driver:
            os.makedirs('screenshots', exist_ok=True)
            
            # Generate filename
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            test_name = item.name
            filename = f'screenshots/{test_name}_{timestamp}.png'
            driver.save_screenshot(filename)
            print(f"\nScreenshot saved: {filename}")