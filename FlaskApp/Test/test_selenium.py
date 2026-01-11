from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest
import time

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(10)
    yield driver
    driver.quit()

def test_login(driver):
    url = "https://practicetestautomation.com/practice-test-login/"
    driver.get(url)
    username = driver.find_element(By.ID,  "username")
    username.send_keys("student")
    password = driver.find_element(By.XPATH, "//*[@id='password']")
    password.send_keys("Password123")
    button = driver.find_element(By.CLASS_NAME, "btn")
    button.click()
    logout = driver.find_element(By.LINK_TEXT, "Log out")
    logout.click()

def test_login_negative(driver):
    url = "https://practicetestautomation.com/practice-test-login/"
    driver.get(url)
    username = driver.find_element(By.CSS_SELECTOR, "input[type='text']")
    username.send_keys("1234")
    time.sleep(3)
    password = driver.find_element(By.XPATH, "//*[@id='password']")
    password.send_keys("abc")
    time.sleep(3)
    button = driver.find_element(By.XPATH, "//*[@id='submit']")
    button.click()
    time.sleep(10)
    error = driver.find_element(By.ID, "error")
    print(error)
    assert "Your username is invalid!" == error.text
