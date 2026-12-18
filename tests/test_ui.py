
import pytest
from playwright.sync_api import sync_playwright, expect


@pytest.fixture
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("http://127.0.0.1:8000/form")

        yield page

        browser.close()


def test_electronics_order(page):
    page.locator("#product").fill("Laptop")
    page.locator("#category").select_option("Electronics")
    page.locator("#quantity").fill("2")
    page.locator("#price").fill("50000")
    page.locator("#submitButton").click()

    result = page.locator("#result")

    expect(result).to_contain_text('"total_amount": 118000')
    expect(result).to_contain_text('"warehouse": "W2"')


def test_clothing_order(page):
    page.locator("#product").fill("Shirt")
    page.locator("#category").select_option("Clothing")
    page.locator("#quantity").fill("3")
    page.locator("#price").fill("1000")
    page.locator("#submitButton").click()

    result = page.locator("#result")

    expect(result).to_contain_text('"tax_rate": 12')
    expect(result).to_contain_text('"total_amount": 3360')


def test_groceries_order(page):
    page.locator("#product").fill("Rice")
    page.locator("#category").select_option("Groceries")
    page.locator("#quantity").fill("5")
    page.locator("#price").fill("100")
    page.locator("#submitButton").click()

    result = page.locator("#result")

    expect(result).to_contain_text('"tax_rate": 5')
    expect(result).to_contain_text('"total_amount": 525')


def test_invalid_quantity(page):
    page.locator("#product").fill("Toy")
    page.locator("#category").select_option("Electronics")
    page.locator("#quantity").fill("0")
    page.locator("#price").fill("100")

    is_valid = page.locator("#quantity").evaluate(
        "(element) => element.checkValidity()"
    )

    assert is_valid is False
