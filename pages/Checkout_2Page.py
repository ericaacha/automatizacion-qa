from selenium.webdriver.common.by import By

class Checkout_2Page:
    def __init__(self, driver):
        self.driver = driver


        #identificadores
        self.total_price = (By.CLASS_NAME, "summary_subtotal_label")

    
    def get_total_price(self):
        total_price_element = self.driver.find_element(*self.total_price)
        total_price_text = total_price_element.text
        total_price_value = float(total_price_text.split("$")[1])
        return total_price_value