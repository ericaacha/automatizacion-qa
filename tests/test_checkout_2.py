
from pages.Checkout_2Page import Checkout_2Page
from pages.CarritoPage import CarritoPage
from pages.CheckoutPage import CheckoutPage
from pages.InventoryPage import InventoryPage
from pages.LoginPage import LoginPage


def test_price_total(driver):
    driver.get("https://www.saucedemo.com")
    login_page = LoginPage(driver)
    login_page.ingresar_Usuario("standard_user")
    login_page.ingresar_password("secret_sauce")
    login_page.presionar_login()

    inventory_page = InventoryPage(driver)
    inventory_page.add_first_item_to_cart()
    inventory_page.add_product_to_cart_by_index(1)  # Agregar el segundo producto al carrito
    inventory_page.add_product_to_cart_by_index(2)  
    carrito_page = CarritoPage(driver)
    carrito_page.click_carrito()
    carrito_total_price = carrito_page.get_total_price()
    carrito_page.click_checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.complete_checkout()
    checkout_page.click_continue()

    checkout_2_page = Checkout_2Page(driver)
    checkout_total_price = checkout_2_page.get_total_price()

    
    assert checkout_total_price == carrito_total_price, f"ERROR: El precio total esperado es {carrito_total_price}, pero se obtuvo {checkout_total_price}"