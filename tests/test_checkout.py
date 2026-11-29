

from conftest import driver
from pages.CarritoPage import CarritoPage
from pages.CheckoutPage import CheckoutPage
from pages.InventoryPage import InventoryPage
from pages.LoginPage import LoginPage


def test_click_cancel_redirects_to_cart_page(driver):
    driver.get("https://www.saucedemo.com")
    login_page = LoginPage(driver)  
    login_page.ingresar_Usuario("standard_user")
    login_page.ingresar_password("secret_sauce")
    login_page.presionar_login()

    inventory_page = InventoryPage(driver)
    inventory_page.add_first_item_to_cart()

    carrito_page = CarritoPage(driver)
    carrito_page.click_carrito()
    carrito_page.click_checkout()
    checkout_page = CheckoutPage(driver)

    checkout_page.click_cancel()
    assert driver.current_url == "https://www.saucedemo.com/cart.html", f"ERROR: No se redirigió a la página del carrito, la URL actual es {driver.current_url}"


def test_click_continue_incompleteDatos(driver):
    carrito_page = CarritoPage(driver)
    carrito_page.click_checkout()
    checkout_page = CheckoutPage(driver)
    checkout_page.click_continue()

    error_message = checkout_page.get_error_message()
    assert error_message == "Error: First Name is required", f"ERROR: No se mostró el mensaje de error esperado, se mostró: {error_message}"    

def test_click_continue_successfull(driver):
    checkout_page = CheckoutPage(driver)
    checkout_page.complete_checkout()
    checkout_page.click_continue()

    assert driver.current_url == "https://www.saucedemo.com/checkout-step-two.html", f"ERROR: No se redirigió a la página de resumen del checkout, la URL actual es {driver.current_url}"