from selenium.webdriver.common.by import By

class CarritoPage:
    def __init__(self, driver):
        self.driver = driver


        #LOCALIZADORES
        self.botton_carrito = (By.CLASS_NAME, "shopping_cart_link")
        self.cart_badge = (By.CLASS_NAME, "shopping_cart_badge")

    def get_cantidad_productos(self):
        cart_badge = self.driver.find_element(*self.cart_badge).text
        return int(cart_badge) if cart_badge else 0


    def click_carrito(self):
        self.driver.find_element(*self.botton_carrito).click()
