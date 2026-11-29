import pytest

from conftest import driver
from pages.LoginPage import LoginPage
from pages.InventoryPage import InventoryPage

def test_inventory_page_title(driver):
    driver.get("https://www.saucedemo.com")

    login_page = LoginPage(driver)
    login_page.ingresar_Usuario("standard_user")
    login_page.ingresar_password("secret_sauce")
    login_page.presionar_login()

    driver.get("https://www.saucedemo.com/inventory.html")
    assert driver.title == "Swag Labs"

#valida que haya al menos 5 productos en la pagina de inventario
def test_inventory_page_product_count(driver):
    inventory_page = InventoryPage(driver)
    
    products = inventory_page.get_inventory_items()
    assert len(products) >= 5


#valida que cada producto tenga un nombre y un precio
def test_inventory_page_product_details(driver):
    inventory_page = InventoryPage(driver)
    
    products = inventory_page.get_inventory_items()
    for product in products:
        name = inventory_page.get_item_name(product)
        price = inventory_page.get_item_price(product)
        assert name != "", f"ERROR: El producto {product} no tiene nombre"
        assert price != "", f"ERROR: El producto {product} no tiene precio"


#valida que al hacer click en Add to carrito, el boton cambie a Remove
def test_add_to_cart_button_changes(driver):
    inventory_page = InventoryPage(driver)
    
    inventory_page.add_first_item_to_cart()
    text = inventory_page.get_text_boton_add_to_cart()
    assert text == "Remove", "ERROR: El boton no cambio a Remove"
