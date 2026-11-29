from selenium.webdriver.common.by import By

class CarritoPage:
    def __init__(self, driver):
        self.driver = driver


        #LOCALIZADORES
        self.botton_carrito = (By.CLASS_NAME, "shopping_cart_link")
        self.cart_badge = (By.CLASS_NAME, "shopping_cart_badge")
        self.product_carrito = (By.CLASS_NAME, "cart_item")
        self.boton_checkout = (By.ID, "checkout")
        self.continue_shopping_button = (By.ID, "continue-shopping")

    #cuenta la cantidad de product_carrito, retorna cero si no hay productos en el carrito
    def get_cantidad_productos(self):
        return len(self.driver.find_elements(*self.product_carrito))

    def click_carrito(self):
        self.driver.find_element(*self.botton_carrito).click()

    def remove_first_item_from_cart(self):
        #button dentro de card-item
        first_item = self.driver.find_elements(*self.product_carrito)[0]
        remove_button = first_item.find_element(By.CLASS_NAME, "cart_button")
        remove_button.click()

    def click_checkout(self):
        self.driver.find_element(*self.boton_checkout).click()

    def click_continue_shopping(self):
        self.driver.find_element(*self.continue_shopping_button).click()

    #recorre los productos en el carrito y retorna la suma de los precios de los productos
    def get_total_price(self):
        total_price = 0.0
        products = self.driver.find_elements(*self.product_carrito)
        for product in products:
            price_element = product.find_element(By.CLASS_NAME, "inventory_item_price")
            price_text = price_element.text
            price_value = float(price_text.replace("$", ""))
            total_price += price_value
        return total_price