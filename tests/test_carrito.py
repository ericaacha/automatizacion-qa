
import pytest
from pages.LoginPage import LoginPage
from pages.InventoryPage import InventoryPage
from pages.CarritoPage import CarritoPage



#valida que al agregar un producto al carrito, el carrito tenga 1 producto
def test_agregar_producto_al_carrito(driver):
    driver.get("https://www.saucedemo.com")
    login_page = LoginPage(driver)
    login_page.ingresar_Usuario("standard_user")
    login_page.ingresar_password("secret_sauce")
    login_page.presionar_login()
    driver.get("https://www.saucedemo.com/inventory.html")

    inventory_page = InventoryPage(driver)
    inventory_page.add_first_item_to_cart()

    carrito_page = CarritoPage(driver)
    carrito_page.click_carrito()
    driver.get("https://www.saucedemo.com/cart.html")
    cart_badge = carrito_page.get_cantidad_productos()
    assert cart_badge == 1, f"ERROR: El carrito no tiene 1 producto, tiene {cart_badge}"

#valida que al hacer click en Add to carrito, cambia el numero de productos en el carrito
def test_add_to_cart_increases_cart_count(driver):
    inventory_page = InventoryPage(driver)
    
    cart_badge_count = inventory_page.get_cart_badge_count()
    assert cart_badge_count == 1, f"ERROR: El carrito no tiene 1 producto, tiene {cart_badge_count}"

#valida que al hacer click en continue shopping, el usuario sea redirigido a la pagina de inventario
def test_continue_shopping_redirects_to_inventory_page(driver):
    carrito_page = CarritoPage(driver)
    carrito_page.click_continue_shopping()
    
    assert driver.current_url == "https://www.saucedemo.com/inventory.html", f"ERROR: No se redirigió a la página de inventario, la URL actual es {driver.current_url}"


#valida que al eliminar un producto del carrito, el carrito tenga 0 productos
def test_eliminar_producto_del_carrito(driver):
    carrito_page = CarritoPage(driver)
    carrito_page.click_carrito()
    driver.get("https://www.saucedemo.com/cart.html")

    # Eliminar el producto del carrito
    carrito_page.remove_first_item_from_cart()

    cart_badge = carrito_page.get_cantidad_productos()
    assert cart_badge == 0, f"ERROR: El carrito no tiene 0 productos, tiene {cart_badge}"


def test_click_checkout_redirects_to_checkout_page(driver):
    carrito_page = CarritoPage(driver)
    carrito_page.click_checkout()
    assert driver.current_url == "https://www.saucedemo.com/checkout-step-one.html", f"ERROR: No se redirigió a la página de checkout, la URL actual es {driver.current_url}" 
