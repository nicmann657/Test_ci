import pytest
from selenium import webdriver

@pytest.fixture
def runit():
    driver = webdriver.Chrome()
    driver.get("https://www.saucedemo.com/")
    yield driver
    driver.quit()