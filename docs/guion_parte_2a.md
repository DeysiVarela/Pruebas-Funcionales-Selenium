# Guion de exposición — Selenium, Bloque 6 y comienzo de pytest

Duración estimada: **8 a 10 minutos**, ajustable al tiempo asignado. El guion
corresponde a `demos/bloque_6.html` y `tests/test_interacciones_bloque_6.py`.

## Preparación antes de grabar

1. Activa el entorno virtual e instala `requirements.txt`.
2. Comprueba que Chrome esté instalado y que Selenium pueda iniciar el driver.
3. Abre el repositorio en el editor y deja visibles el README y la carpeta `demos/`.
4. Ensaya `python -m pytest tests/test_interacciones_bloque_6.py -v`.
5. Si prefieres que no se abra la ventana del navegador, ejecuta `$env:HEADLESS="1"; python -m pytest tests/test_interacciones_bloque_6.py -v`.

## 1. Presentación e introducción (30 segundos)

**Qué digo:**

> Hola, profesor y compañeros. En mi parte voy a mostrar varias interacciones
> que se pueden automatizar con Selenium y, al final, cómo está preparado el
> proyecto para ejecutar pruebas con pytest. Para que los ejemplos sean fáciles
> de repetir, usamos una página de demostración guardada en el mismo proyecto.

**Qué muestro y hago:** README, estructura del proyecto y luego `demos/bloque_6.html`.
Abro en el navegador la página con `file:///` o ejecuto la prueba completa desde
la terminal.

**Qué debo entender:** Un navegador automatizado ejecuta acciones similares a
las de una persona, pero las verificaciones del test permiten comprobar el
resultado de forma repetible.

## 2. Interacciones con elementos (50 segundos)

**Qué digo:**

> Empiezo con acciones comunes: escribir en un campo, pulsar un botón y marcar
> una casilla. En la prueba buscamos los elementos por su identificador, hacemos
> esas acciones y luego comprobamos el texto y el estado de la casilla.

**Qué muestro y hago:** En `tests/test_interacciones_bloque_6.py`, muestra
`test_interacciones_con_campos_botones_y_checkbox`. En la página escribe
“Ana”, pulsa “Saludar” y marca “Aceptar”. El resultado esperado es “Hola, Ana”
y la casilla marcada.

**Qué debo entender:** Selenium localiza elementos y usa métodos como
`send_keys`, `click` e `is_selected` para interactuar y comprobar estado.

## 3. Select y listas desplegables (40 segundos)

**Qué digo:**

> Para un `select` HTML usamos la clase `Select` de Selenium. Así elegimos una
> opción por su valor, que suele ser más claro y estable que simular teclas.

**Qué muestro y hago:** Muestra `test_select_por_valor`, la importación de
`Select` y el `<select id="color">` en la página. Elige “Verde”; el texto
`verde` aparece debajo.

**Qué debo entender:** `Select` funciona con elementos HTML `<select>` nativos;
un menú construido con otros elementos requiere otra estrategia.

## 4. Alertas (40 segundos)

**Qué digo:**

> Las alertas del navegador no son elementos normales del HTML. Por eso primero
> esperamos a que aparezca la alerta, leemos su mensaje y la aceptamos.

**Qué muestro y hago:** Ejecuta `test_alerta_se_lee_y_se_acepta`. Se abre una
alerta con “Alerta de demostración”; el test verifica el texto y la acepta.

**Qué debo entender:** Mientras la alerta está abierta, hay que interactuar con
ella mediante `driver.switch_to.alert` o una condición de espera para alertas.

## 5. Iframes (45 segundos)

**Qué digo:**

> Un iframe contiene otro documento dentro de la página. Selenium debe cambiar
> al contexto del marco antes de buscar sus elementos y volver al documento
> principal cuando termina.

**Qué muestro y hago:** Ejecuta `test_interaccion_dentro_de_iframe_y_regreso_al_documento`.
Muestra `switch_to.frame` y `switch_to.default_content`; dentro del marco pulsa
“Acción en el marco” y se muestra “Acción dentro del iframe”.

**Qué debo entender:** Si buscamos un elemento del iframe sin cambiar el
contexto, Selenium no lo encuentra aunque esté visible.

## 6. Ventanas y pestañas (45 segundos)

**Qué digo:**

> Cuando una acción abre otra ventana o pestaña, Selenium permite comparar los
> identificadores antes y después, cambiar al nuevo contexto y regresar al
> original al cerrar la ventana secundaria.

**Qué muestro y hago:** Ejecuta `test_cambio_a_ventana_secundaria_y_regreso`.
Muestra el enlace `target="_blank"` a `demos/ventana_secundaria.html`, cómo se
guarda `current_window_handle`, se espera el segundo handle, se cambia de
ventana y se verifica el mensaje.

**Qué debo entender:** El orden de las ventanas no es garantía; es más seguro
> identificar el handle nuevo comparándolo con el que ya teníamos.

## 7. Hover (35 segundos)

**Qué digo:**

> Algunas interfaces muestran información al pasar el cursor. `ActionChains`
> nos permite mover el puntero sobre el elemento y después comprobar que el
> contenido emergente está visible.

**Qué muestro y hago:** Ejecuta `test_hover_muestra_texto_adicional` y muestra
`ActionChains(driver).move_to_element(...).perform()`. En el navegador, el texto
adicional aparece al pasar el cursor.

**Qué debo entender:** Hover depende del estado visual de la página; se verifica
el resultado después de realizar la acción.

## 8. Upload de archivos (40 segundos)

**Qué digo:**

> Para un campo de tipo archivo, Selenium escribe la ruta completa del archivo
> en el input. No hace falta automatizar el cuadro del sistema operativo. En
> este ejemplo verificamos que la página recibió el nombre del archivo.

**Qué muestro y hago:** Muestra `demos/archivos/archivo_ejemplo.txt` y
`test_upload_selecciona_archivo_local`. Ejecuta la prueba; aparece
`archivo_ejemplo.txt` en la página.

**Qué debo entender:** Esta forma aplica a un `<input type="file">` accesible.
El sitio debe permitir que el navegador procese la selección.

## 9. Transición a pytest y por qué lo usamos (50 segundos)

**Qué digo:**

> Hasta aquí vimos las acciones. Para organizarlas y ejecutarlas de forma
> repetible usamos pytest. Sus pruebas son funciones cuyo nombre empieza por
> `test_`, y sus resultados muestran claramente qué caso pasó o falló.

**Qué muestro:** La lista de funciones `test_...` y el comando de pytest en la
terminal. Explica que frente a repetir manualmente cada paso, una prueba se
puede volver a ejecutar y reporta el resultado.

**Qué debo entender:** pytest es el ejecutor y organizador de las pruebas; las
interacciones siguen realizándose mediante Selenium.

## 10. Estructura, `conftest.py`, fixture y `pytest.ini` (1 minuto)

**Qué digo:**

> `conftest.py` contiene configuración y fixtures compartidas por las pruebas
> que están debajo de esa carpeta. La fixture `driver` prepara el navegador,
> entrega ese recurso a cada prueba y lo cierra al finalizar. `pytest.ini`
> indica que buscamos los tests en `tests/` y activa el reporte HTML. Así, cada
> prueba puede pedir `driver` sin repetir el código de arranque y cierre.

**Qué muestro:** En `conftest.py`, la fixture `driver`, el `yield browser` y
`browser.quit()`. Después, `pytest.ini` y `testpaths = tests`. Señala que el
test pide `driver` como argumento. Ejecuta el comando de la sección siguiente.

**Qué debo entender:** pytest descubre la fixture por su nombre y la prepara
antes del test. El código posterior al `yield` se ejecuta al terminar la prueba,
incluido cuando falla una aserción.

## 11. Demostración de configuración y cierre (40 segundos)

**Qué digo:**

> Para ver la configuración en acción ejecuto este grupo de pruebas. La salida
> muestra cada caso y pytest genera el reporte configurado. Con esto queda lista
> la base para que la Persona 2B continúe con sus pruebas y los siguientes
> bloques del curso.

**Qué hago:** Ejecuta `python -m pytest tests/test_interacciones_bloque_6.py -v`.
Muestra el resumen final que realmente aparezca en pantalla y, si se generó,
`reports/report.html`.

**Qué debo entender:** No se debe afirmar un resultado hasta que la ejecución
termine; el resumen del terminal es la evidencia de los casos ejecutados.

## Comandos para copiar

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python -m pytest tests/test_interacciones_bloque_6.py -v
```

Opcional, sin ventana del navegador:

```powershell
$env:HEADLESS="1"; python -m pytest tests/test_interacciones_bloque_6.py -v
```

## Fallos comunes y solución rápida

- **No se inicia el navegador:** verifica Chrome instalado y dependencias
  instaladas con `pip install -r requirements.txt`.
- **No se encuentra el archivo de upload:** ejecuta desde la raíz del
  repositorio y verifica `demos/archivos/archivo_ejemplo.txt`.
- **La alerta deja el navegador bloqueado:** cierra la alerta aceptándola en la
  prueba; no intentes buscar elementos de la página mientras está abierta.
- **La prueba del iframe no encuentra el botón:** confirma que se cambió al
  frame antes de buscarlo.
- **La ventana secundaria no aparece:** permite ventanas emergentes para la
  página local y vuelve a ejecutar el caso.

## Lista de comprobación antes de grabar

- [ ] Estoy en la rama `parte-1a` y el repositorio no tiene cambios ajenos.
- [ ] Instalé las dependencias y probé el comando de demostración.
- [ ] El navegador inicia correctamente y no hay alertas previas abiertas.
- [ ] El archivo `archivo_ejemplo.txt` está en su ruta.
- [ ] Tengo abiertos `README.md`, `conftest.py`, `pytest.ini`, el test del
      Bloque 6 y la página de demo.
- [ ] Puedo mostrar las ventanas y el iframe en estado inicial antes de correr
      los casos automatizados.
- [ ] Ajusté el ritmo y el tiempo a la duración que indicó el profesor.
