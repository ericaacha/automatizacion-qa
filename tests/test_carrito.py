
import pytest
from pages.LoginPage import LoginPage
from pages.InventoryPage import InventoryPage
from pages.CarritoPage import CarritoPage

def test_agregar_producto_al_carrito(driver):
    driver.get("https://www.saucedemo.com")
    login_page = LoginPage(driver)
    login_page.ingresar_Usuario("standard_user")
    login_page.ingresar_password("secret_sauce")
    login_page.presionar_login()
    driver.get("https://www.saucedemo.com/inventory.html")

    # inventory_page = InventoryPage(driver)
    # inventory_page.add_first_item_to_cart()

    # carrito_page = CarritoPage(driver)
    # carrito_page.click_carrito()
    # cart_badge = carrito_page.get_cantidad_productos()
    # assert cart_badge == "1", f"ERROR: El carrito no tiene 1 producto, tiene {cart_badge}"
