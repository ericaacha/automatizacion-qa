from re import match
from unittest import case

from pages.LoginPage import LoginPage
import pytest
from utils.datos import leer_usuarios_csv

DATOS_CSV = leer_usuarios_csv()

@pytest.mark.parametrize("usuario, password, resultadoEsperado", DATOS_CSV)
def test_login_successful(driver, usuario, password, resultadoEsperado):
    driver.get("https://saucedemo.com")
    
    login_page = LoginPage(driver)

    login_page.ingresar_Usuario(usuario)
    login_page.ingresar_password(password)
    login_page.presionar_login()
    match resultadoEsperado:
        case "exitoso":
            app_logo = login_page.text_tittle()
            assert "Swag Labs" == app_logo, f"ERROR: El titulo no es Swag Labs"
        case "clave_incorrecta":
            error_message = login_page.obtener_mensaje_error()
            assert error_message == "Epic sadface: Username and password do not match any user in this service", f"ERROR: El mensaje de error no es el esperado"
        case "usuario_bloqueado":
            error_message = login_page.obtener_mensaje_error()
            assert error_message == "Epic sadface: Sorry, this user has been locked out.", f"ERROR: El mensaje de error no es el esperado"
        case "campos_vacios":
            error_message = login_page.obtener_mensaje_error()
            assert error_message == "Epic sadface: Username is required", f"ERROR: El mensaje de error no es el esperado"
        case "usuario_inexistente":
            error_message = login_page.obtener_mensaje_error()
            assert error_message == "Epic sadface: Username and password do not match any user in this service", f"ERROR: El mensaje de error no es el esperado"