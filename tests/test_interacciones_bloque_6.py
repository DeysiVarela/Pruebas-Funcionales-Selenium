from pathlib import Path

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait


DEMO_PAGE = Path(__file__).parents[1] / "demos" / "bloque_6.html"


def open_demo(driver):
    """Abre la página HTML local para que los ejemplos no dependan de Internet."""
    driver.get(DEMO_PAGE.resolve().as_uri())


def test_interacciones_con_campos_botones_y_checkbox(driver):
    open_demo(driver)
    nombre = driver.find_element(By.ID, "nombre")
    assert nombre.is_displayed()
    assert nombre.is_enabled()
    nombre.clear()
    assert nombre.get_attribute("value") == ""
    nombre.send_keys("Ana")
    assert nombre.get_attribute("value") == "Ana"
    nombre.send_keys(Keys.ENTER)
    driver.find_element(By.ID, "aceptar").click()

    assert driver.find_element(By.ID, "salida").text == "Hola, Ana"
    assert driver.find_element(By.ID, "aceptar").is_selected()


def test_select_por_valor(driver):
    open_demo(driver)
    Select(driver.find_element(By.ID, "color")).select_by_value("verde")

    assert driver.find_element(By.ID, "color-elegido").text == "verde"


def test_confirmacion_javascript_se_acepta(driver):
    open_demo(driver)
    driver.find_element(By.ID, "mostrar-alerta").click()
    alerta = WebDriverWait(driver, 5).until(EC.alert_is_present())

    assert alerta.text == "Confirmación de demostración"
    alerta.accept()
    assert driver.find_element(By.ID, "resultado-alerta").text == "Aceptado"


def test_confirmacion_javascript_se_cancela(driver):
    open_demo(driver)
    driver.find_element(By.ID, "mostrar-alerta").click()
    alerta = WebDriverWait(driver, 5).until(EC.alert_is_present())
    alerta.dismiss()

    assert driver.find_element(By.ID, "resultado-alerta").text == "Cancelado"


def test_interaccion_dentro_de_iframe_y_regreso_al_documento(driver):
    open_demo(driver)
    marco = driver.find_element(By.ID, "marco")
    driver.switch_to.frame(marco)
    driver.find_element(By.ID, "accion-marco").click()

    assert driver.find_element(By.ID, "resultado-marco").text == "Acción dentro del iframe"
    driver.switch_to.default_content()
    assert driver.find_element(By.TAG_NAME, "h1").text == "Ejercicios reproducibles de Selenium"


def test_cambio_a_ventana_secundaria_y_regreso(driver):
    open_demo(driver)
    ventana_principal = driver.current_window_handle
    driver.find_element(By.ID, "abrir-ventana").click()
    WebDriverWait(driver, 5).until(lambda navegador: len(navegador.window_handles) == 2)
    ventana_secundaria = next(handle for handle in driver.window_handles if handle != ventana_principal)
    driver.switch_to.window(ventana_secundaria)

    assert driver.find_element(By.ID, "mensaje-ventana").text == "Contenido de la ventana secundaria"
    driver.close()
    driver.switch_to.window(ventana_principal)
    assert driver.find_element(By.ID, "abrir-ventana").is_displayed()


def test_hover_muestra_texto_adicional(driver):
    open_demo(driver)
    objetivo = driver.find_element(By.ID, "hover-target")
    ActionChains(driver).move_to_element(objetivo).perform()

    assert driver.find_element(By.ID, "tooltip").is_displayed()


def test_upload_selecciona_archivo_local(driver):
    open_demo(driver)
    archivo = Path(__file__).parents[1] / "demos" / "archivos" / "archivo_ejemplo.txt"
    driver.find_element(By.ID, "archivo").send_keys(str(archivo.resolve()))

    assert driver.find_element(By.ID, "archivo-seleccionado").text == "archivo_ejemplo.txt"


def test_scroll_hasta_elemento_y_javascript_directo(driver):
    open_demo(driver)
    elemento = driver.find_element(By.ID, "elemento-final")
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", elemento)

    assert elemento.is_displayed()
    assert driver.execute_script("return window.scrollY") > 0
