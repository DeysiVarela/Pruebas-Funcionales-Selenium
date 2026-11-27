import pytest

from pages.login_page import LoginPage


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