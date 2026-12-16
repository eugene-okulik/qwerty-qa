import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


@pytest.fixture()
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument(
        "--unsafely-treat-insecure-origin-as-secure=http://testshop.qa-practice.com"
    )

    chrome_driver = webdriver.Chrome(options=options)
    yield chrome_driver
    chrome_driver.quit()


def test_add_to_cart(driver):
    driver.get("http://testshop.qa-practice.com/")

    product = driver.find_element(
        By.CSS_SELECTOR, 'a[href="/shop/customizable-desk-9"]'
    )

    product_url = product.get_attribute("href")
    driver.switch_to.new_window("tab")
    driver.get(product_url)
    driver.find_element(By.ID, "add_to_cart").click()
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "btn-secondary"))
    ).click()
    cart_quantity = driver.find_element(By.CSS_SELECTOR, ".my_cart_quantity")
    old_quantity = cart_quantity.text

    driver.find_element(By.ID, "add_to_cart").click()

    WebDriverWait(driver, 10).until(lambda d: cart_quantity.text != old_quantity)
    driver.close()
    driver.switch_to.window(driver.window_handles[0])
    name = driver.find_element(
        By.CSS_SELECTOR, '[content="Customizable Desk"]'
    ).get_attribute("content")
    driver.find_element(By.CSS_SELECTOR, 'a[href="/shop/cart"]').click()
    cart_product = driver.find_element(By.CSS_SELECTOR, "a h6")

    assert name in cart_product.text
