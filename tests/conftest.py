import pytest
from selenium import webdriver

@pytest.fixture
def browserInstance():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()
