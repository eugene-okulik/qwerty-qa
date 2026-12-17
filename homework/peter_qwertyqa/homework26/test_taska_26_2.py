import pytest
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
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
    name = driver.find_element(
        By.CSS_SELECTOR, '[content="Customizable Desk"]'
    ).get_attribute("content")
    desk = driver.find_element(
        By.CSS_SELECTOR, ".img.img-fluid.h-100.w-100.position-absolute"
    )
    shop = driver.find_element(
        By.CSS_SELECTOR, 'a.a-submit[aria-label="Shopping cart"]'
    )
    ActionChains(driver).move_to_element(desk).click(shop).perform()

    continue_shopping = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CLASS_NAME, "btn-secondary"))
    )
    cart_quantity = driver.find_element(By.CSS_SELECTOR, ".my_cart_quantity")
    old_quantity = cart_quantity.text
    continue_shopping.click()
    WebDriverWait(driver, 10).until(lambda d: cart_quantity.text != old_quantity)
    driver.find_element(By.CSS_SELECTOR, 'a[href="/shop/cart"]').click()

    cart_product = driver.find_element(By.CSS_SELECTOR, "a h6")
    assert name in cart_product.text
