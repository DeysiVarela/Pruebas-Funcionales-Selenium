"""Ejemplos adicionales del Bloque 6 usando the-internet.herokuapp.com.

No se ejecutan en la suite habitual porque pytest.ini busca pruebas en `tests/`.
Para ejecutarlos explícitamente se necesita conexión a Internet.
"""

from pathlib import Path

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


BASE_URL = "https://the-internet.herokuapp.com"


def test_js_confirm_acepta(driver):
    driver.get(f"{BASE_URL}/javascript_alerts")
    driver.find_element(By.XPATH, '//button[text()="Click for JS Confirm"]').click()
    alerta = WebDriverWait(driver, 5).until(EC.alert_is_present())

    assert "confirm" in alerta.text.lower()
    alerta.accept()

    assert driver.find_element(By.ID, "result").text == "You clicked: Ok"


def test_js_confirm_cancela(driver):
    driver.get(f"{BASE_URL}/javascript_alerts")
    driver.find_element(By.XPATH, '//button[text()="Click for JS Confirm"]').click()
    alerta = WebDriverWait(driver, 5).until(EC.alert_is_present())
    alerta.dismiss()

    assert driver.find_element(By.ID, "result").text == "You clicked: Cancel"


def test_edita_contenido_dentro_del_iframe(driver):
    driver.get(f"{BASE_URL}/iframe")
    WebDriverWait(driver, 10).until(
        EC.frame_to_be_available_and_switch_to_it((By.TAG_NAME, "iframe"))
    )
    editor = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "tinymce"))
    )
    editor.click()

    assert "Your content goes here." in editor.text
    driver.switch_to.default_content()
    assert driver.find_element(By.TAG_NAME, "h3").is_displayed()


def test_cambia_a_ventana_nueva_y_regresa(driver):
    driver.get(f"{BASE_URL}/windows")
    ventana_original = driver.current_window_handle
    driver.find_element(By.LINK_TEXT, "Click Here").click()
    WebDriverWait(driver, 10).until(lambda navegador: len(navegador.window_handles) == 2)
    ventana_nueva = next(
        handle for handle in driver.window_handles if handle != ventana_original
    )
    driver.switch_to.window(ventana_nueva)

    assert driver.find_element(By.TAG_NAME, "h3").text == "New Window"
    driver.close()
    driver.switch_to.window(ventana_original)
    assert driver.find_element(By.LINK_TEXT, "Click Here").is_displayed()


def test_hover_muestra_informacion_del_usuario(driver):
    driver.get(f"{BASE_URL}/hovers")
    figura = driver.find_element(By.CLASS_NAME, "figure")
    ActionChains(driver).move_to_element(figura).perform()
    nombre = WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((By.TAG_NAME, "h5"))
    )

    assert "user1" in nombre.text


def test_subir_archivo_de_ejemplo(driver):
    driver.get(f"{BASE_URL}/upload")
    archivo = Path(__file__).parent / "archivos" / "archivo_ejemplo.txt"
    driver.find_element(By.ID, "file-upload").send_keys(str(archivo.resolve()))
    driver.find_element(By.ID, "file-submit").click()

    encabezado = WebDriverWait(driver, 15).until(
        EC.text_to_be_present_in_element((By.TAG_NAME, "h3"), "File Uploaded!")
    )
    assert encabezado
    assert driver.find_element(By.TAG_NAME, "h3").text == "File Uploaded!"
    assert driver.find_element(By.ID, "uploaded-files").text == "archivo_ejemplo.txt"
