import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait


@pytest.fixture()
def driver():
    chrome_driver = webdriver.Chrome()
    yield chrome_driver
    chrome_driver.quit()


def test_language(driver):
    driver.get("https://www.qa-practice.com/elements/select/single_select")
    language = Select(driver.find_element(By.CLASS_NAME, "form-select"))
    input_text = "Python"
    language.select_by_visible_text(input_text)
    submit = driver.find_element(By.ID, "submit-id-submit")
    submit.click()
    result_text = driver.find_element(By.ID, "result-text")
    assert result_text.text == input_text


def test_start(driver):
    driver.get("https://the-internet.herokuapp.com/dynamic_loading/2")
    start = driver.find_element(By.CSS_SELECTOR, "#start button")
    start.click()
    result = WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "#finish h4"))
    )
    assert result.text == "Hello World!"
