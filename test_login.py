from selenium import webdriver
from selenium.webdriver.common.by import By

def test_login():
    driver = webdriver.Chrome()
    driver.get("https://example.com")

    driver.find_element(By.ID, "username").send_keys("test")
    driver.find_element(By.ID, "password").send_keys("test")
    driver.find_element(By.ID, "login").click()

    assert "Dashboard" in driver.title
    driver.quit()
