from selenium.webdriver.common.by import By

# CREO LA CLASE LOGINPAGE
class LoginPage:


    def __init__(self, driver):
        self.driver = driver


        # LOCALIZADORES
        self.username = (By.ID, "user-name") #ESTRUCTURA DE DATOS: TUPLA. 
        self.password = (By.ID, "password")
        self.login_button = (By.ID, "login-button")
        self.error_message = (By.XPATH,"//div[contains(concat(' ', normalize-space(@class), ' '), ' error-message-container ') " "and contains(concat(' ', normalize-space(@class), ' '), ' error ')]"
)
        self.TextTittle = (By.XPATH, "//div[@class='app_logo']")

    # METODOS

    def ingresar_password(self, password):
        self.driver.find_element(*self.password).send_keys(password)

    def click_login_button(self):
        self.driver.find_element(*self.login_button).click()

    def ingresar_Usuario(self, usuario):
        self.driver.find_element(*self.username).send_keys(usuario)

    def presionar_login(self):
        self.driver.find_element(
            *self.login_button
        ).click()

    def text_tittle(self):
        return self.driver.find_element(*self.TextTittle).text

    def obtener_mensaje_error(self):
        return self.driver.find_element(*self.error_message).text