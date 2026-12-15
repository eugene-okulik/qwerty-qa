import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait


@pytest.fixture()
def driver():
    chrome_driver = webdriver.Chrome()
    yield chrome_driver
    chrome_driver.quit()


def test_form(driver):
    driver.get("https://demoqa.com/automation-practice-form")
    first_name = driver.find_element(By.ID, "firstName")
    last_name = driver.find_element(By.ID, "lastName")
    email = driver.find_element(By.ID, "userEmail")
    gender = driver.find_element(By.ID, "gender-radio-1")
    number = driver.find_element(By.ID, "userNumber")
    date = driver.find_element(By.CSS_SELECTOR, "#dateOfBirthInput")
    hobby = driver.find_element(By.ID, "hobbies-checkbox-3")
    subject = driver.find_element(By.ID, "subjectsInput")
    address = driver.find_element(By.ID, "currentAddress")

    first_name.send_keys("Ivan")
    last_name.send_keys("Ivanov")
    email.send_keys("ivan@example.com")
    gender.click()
    number.send_keys("87749056837")
    date.click()
    month = Select(driver.find_element(By.CLASS_NAME, "react-datepicker__month-select"))
    year = Select(driver.find_element(By.CLASS_NAME, "react-datepicker__year-select"))
    month.select_by_visible_text("May")
    year.select_by_value("2100")
    driver.find_element(
        By.CSS_SELECTOR,
        ".react-datepicker__day--022:not(.react-datepicker__day--outside-month)",
    ).click()
    hobby.click()
    address.send_keys("Pushkin Street")
    subject.send_keys("English")
    subject.send_keys(Keys.ENTER)
    state = driver.find_element(By.ID, "state")
    state.click()
    ncr = driver.find_element(By.CSS_SELECTOR, "#react-select-3-option-0")
    ncr.click()
    city = driver.find_element(By.ID, "city")
    city.click()
    delhi = driver.find_element(By.CSS_SELECTOR, "#react-select-4-option-2")
    delhi.click()
    submit = driver.find_element(By.ID, "submit")
    submit.click()
    result = WebDriverWait(driver, 50).until(
        EC.visibility_of_element_located((By.ID, "example-modal-sizes-title-lg"))
    )
    rows = driver.find_elements(By.CSS_SELECTOR, ".table tbody tr")
    for row in rows:
        print(row.text)

    assert result.text == "Thanks for submitting the form"
