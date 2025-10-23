import pytest
from selenium import webdriver
from utils import login

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver #devuelve un valor al test y ejecuta el codigo proximo, no se cierra.
    driver.quit()
    
@pytest.fixture
def login_in_driver(driver):
    login(driver)
    return driver
    