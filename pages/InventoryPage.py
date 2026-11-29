from selenium.webdriver.common.by import By

class InventoryPage:
    def __init__(self, driver):
        self.driver = driver

    #LOCALIZADORES
        self.inventory_items = (By.CLASS_NAME, "inventory_item")
        self.inventory_item_name = (By.CLASS_NAME, "inventory_item_name")
        self.inventory_item_price = (By.CLASS_NAME, "inventory_item_price")

    def get_inventory_items(self):
        return self.driver.find_elements(*self.inventory_items)

    def get_item_name(self, item):
        return item.find_element(*self.inventory_item_name).text

    def get_item_price(self, item):
        return item.find_element(*self.inventory_item_price).text

    def add_first_item_to_cart(self):
        first_item = self.get_inventory_items()[0]
        add_to_cart_button = first_item.find_element(By.CLASS_NAME, "btn_inventory")
        add_to_cart_button.click()

    def get_text_boton_add_to_cart(self):
        first_item = self.get_inventory_items()[0]
        return first_item.find_element(By.CLASS_NAME, "btn_inventory").text

    def add_product_to_cart_by_index(self, index):
        item = self.get_inventory_items()[index]
        add_to_cart_button = item.find_element(By.CLASS_NAME, "btn_inventory")
        add_to_cart_button.click()

    def get_cart_badge_count(self):
        cart_badge = self.driver.find_element(By.CLASS_NAME, "shopping_cart_badge")
        return int(cart_badge.text) if cart_badge else 0