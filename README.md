# Pruebas funcionales con Selenium

![pruebas-selenium](https://github.com/DeysiVarela/Pruebas-Funcionales-Selenium/actions/workflows/pruebas.yml/badge.svg)

Proyecto de automatización funcional para SauceDemo usando Python, Selenium,
pytest y el patrón Page Object Model.

## Instalación

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Ejecución

Ejecutar todas las pruebas y generar el reporte HTML:

```powershell
python -m pytest
```

Ejecutar un grupo específico:

```powershell
python -m pytest tests/test_login.py
python -m pytest tests/test_esperas.py
python -m pytest tests/test_compra.py
python -m pytest tests/test_carrito.py
```

El reporte se genera en `reports/report.html`. Las capturas de pruebas
fallidas se guardan en `screenshots/` y también quedan dentro del reporte.

## Opciones de ejecución

Sin ventana (modo headless):

```powershell
$env:HEADLESS="1"; python -m pytest     # Windows PowerShell
HEADLESS=1 python -m pytest             # macOS / Linux
```

En otro navegador (debe estar instalado):

```powershell
python -m pytest --browser firefox
python -m pytest --browser edge
```

En un Selenium Grid (por ejemplo, levantado con Docker):

```powershell
docker run -d --rm --name grid -p 4444:4444 -p 7900:7900 --shm-size=2g selenium/standalone-chrome
python -m pytest --grid-url http://localhost:4444
docker stop grid
```

## Integración continua

Cada `push` y cada `pull request` ejecuta las pruebas en GitHub Actions
(`.github/workflows/pruebas.yml`), en Chrome y en Firefox, sin ventana. El
reporte y las capturas quedan como artefactos de cada ejecución.

## Estructura

```text
conftest.py          Fixture del navegador, opciones y captura al fallar
pytest.ini           Configuración de pytest y del reporte
pages/               Page Objects: una clase por página
tests/               Pruebas
reports/             Reporte HTML generado
screenshots/         Capturas de pruebas fallidas
.github/workflows/   Integración continua
```

## Casos cubiertos

- Login válido.
- Contraseña incorrecta.
- Usuario bloqueado.
- Espera de carga del inventario.
- Ordenamiento por precio ascendente.
- Agregar un producto al carrito.
- El carrito muestra el producto agregado.
- Quitar un producto del carrito.
- Completar una compra.

## Bloque 6: interacciones de Selenium

Los ejemplos reproducibles están en `demos/bloque_6.html` y se ejercitan con
`tests/test_interacciones_bloque_6.py`. Incluyen escritura, borrado, clic,
lectura de texto y atributos, estado de elementos, `Keys.ENTER`, confirmaciones
JavaScript, iframes, ventanas, hover, carga de archivos y scroll con JavaScript.
El ordenamiento por precio de SauceDemo está en `tests/test_esperas.py` y usa
`Select`. Para ejecutar los ejemplos locales:

```powershell
python -m pytest tests/test_interacciones_bloque_6.py -v
```

Los ejemplos que usan específicamente `the-internet.herokuapp.com` están en
`demos/test_bloque_6_sitio_externo.py`. No forman parte de la ejecución normal;
ejecútalos explícitamente y con conexión a Internet:

```powershell
python -m pytest demos/test_bloque_6_sitio_externo.py -v
```

La fixture `driver` está en `conftest.py`: crea el navegador antes de cada
prueba y lo cierra al terminar. `pytest.ini` indica que las pruebas están en
`tests/` y configura el reporte HTML. La Persona 2B puede continuar usando esa
fixture desde sus archivos de prueba, incluido el `test_login.py` existente;
los bloques de esperas y parametrización ya presentes se mantienen fuera del
alcance de esta parte.

El guion de exposición y la lista de comprobación de grabación están en
[`docs/guion_parte_2a.md`](docs/guion_parte_2a.md).
