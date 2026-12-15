import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


@pytest.fixture()
def driver():
    chrome_driver = webdriver.Chrome()
    yield chrome_driver


def test_id_name(driver):
    input_data = "wither"
    driver.get("https://www.qa-practice.com/elements/input/simple")

    text_string = driver.find_element(By.ID, "id_text_string")
    text_string.send_keys(input_data)
    text_string.send_keys(Keys.ENTER)
    result_text = driver.find_element(By.ID, "result-text")
    print(result_text.text)
    assert result_text.text == input_data
