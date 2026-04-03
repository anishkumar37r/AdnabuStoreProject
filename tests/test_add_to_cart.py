import pytest
from pages.login_page import LoginPage
from pages.home_page import HomePage
from pages.search_result_page import SearchResultPage
from pages.product_page import ProductPage
from pages.your_cart_page import YourCartPage


def test_add_to_cart(driver):
    driver.get("https://adnabu-store-assignment1.myshopify.com")

    login_page = LoginPage(driver)
    login_page.login("AdNabuQA")
    assert login_page.store_text, "adnabu-store"

    home_page = HomePage(driver)
    home_page.search_product("Snowboard")

    search_result_page = SearchResultPage(driver)
    search_result_page.select_first_product()

    product_page = ProductPage(driver)
    product_page.add_to_cart()
    product_page.unit_cost()

    your_cart_page = YourCartPage(driver)
    your_cart_page.product_text()
    assert your_cart_page.product_text(), "The Complete Snowboard"
    your_cart_page.add_more()
    your_cart_page.quantity()
    assert your_cart_page.total_cost() == (product_page.unit_cost() * your_cart_page.quantity())
    



    