import pytest

from pages.login_page import LoginPage

from pages.inventory_page import InventoryPage

@pytest.mark.parametrize(
    "usuario, clave, mensaje",
    [
        ("standard_user", "clave_mala", "do not match"),
        ("locked_out_user", "secret_sauce", "locked out"),
        ("", "", "Username is required"),
        ("standard_user", "", "Password is required"),
    ],
)
def test_login_invalido(driver, usuario, clave, mensaje):
    pagina = LoginPage(driver)
    pagina.load()
    pagina.login(usuario, clave)
    assert mensaje in pagina.error_message()

@pytest.mark.smoke
def test_login_valido(driver):
    pagina = LoginPage(driver)
    inventario = InventoryPage(driver)
    pagina.load()
    pagina.login("standard_user", "secret_sauce")
    inventario.wait_until_loaded()
    assert inventario.URL_PATH in driver.current_url