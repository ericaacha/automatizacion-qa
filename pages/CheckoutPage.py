from selenium.webdriver.common.by import By

class CheckoutPage:
    def __init__(self, driver):
        self.driver = driver

        #LOCALIZADORES
        self.first_name_input = (By.ID, "first-name")
        self.last_name_input = (By.ID, "last-name")
        self.postal_code_input = (By.ID, "postal-code")
        self.continue_button = (By.ID, "continue")
        self.cancel_button = (By.ID, "cancel")


    def enter_first_name(self, first_name):
        self.driver.find_element(*self.first_name_input).send_keys(first_name)

    def enter_last_name(self, last_name):
        self.driver.find_element(*self.last_name_input).send_keys(last_name)

    def enter_postal_code(self, postal_code):
        self.driver.find_element(*self.postal_code_input).send_keys(postal_code)

    def complete_checkout(self):
        self.enter_first_name("John")
        self.enter_last_name("Doe")
        self.enter_postal_code("12345")

    def click_continue(self):
        self.driver.find_element(*self.continue_button).click()

    def click_cancel(self):
        self.driver.find_element(*self.cancel_button).click()

    def get_error_message(self):
        error_message_element = self.driver.find_element(By.XPATH, "//h3[@data-test='error']")
        return error_message_element.text