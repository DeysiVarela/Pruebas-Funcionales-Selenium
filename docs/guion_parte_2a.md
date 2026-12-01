# Guion de exposición — Selenium, Bloque 6 y comienzo de pytest

Duración estimada: **8 a 10 minutos**, ajustable al tiempo asignado. El guion
corresponde a `demos/bloque_6.html` y `tests/test_interacciones_bloque_6.py`.
El ordenamiento de SauceDemo usa el ejemplo existente en `tests/test_esperas.py`;
los casos específicos de The Internet están en `demos/test_bloque_6_sitio_externo.py`.

## Preparación antes de grabar

1. Activa el entorno virtual e instala `requirements.txt`.
2. Comprueba que Chrome esté instalado y que Selenium pueda iniciar el driver.
3. Abre el repositorio en el editor y deja visibles el README y la carpeta `demos/`.
4. Para que Chrome se vea durante la grabación, ejecuta `$env:HEADLESS="0"`.
5. Ensaya `python -m pytest tests/test_interacciones_bloque_6.py -v`.
6. Los casos de The Internet requieren conexión y se ensayan por separado.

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

> Empiezo con acciones comunes: comprobar si un campo se ve y está habilitado,
> borrar el contenido con `clear`, escribir con `send_keys`, leer su valor con
> `get_attribute` y enviar el formulario con Enter. También hacemos clic en una
> casilla y comprobamos su texto y estado.

**Qué muestro y hago:** En `tests/test_interacciones_bloque_6.py`, muestra
`test_interacciones_con_campos_botones_y_checkbox`. La página empieza con
“Texto anterior”; la prueba lo borra, escribe “Ana”, envía el formulario con
`Keys.ENTER` y marca “Aceptar”. El resultado esperado es “Hola, Ana” y la
casilla marcada.

**Qué debo entender:** Selenium localiza elementos y usa métodos como
`send_keys`, `click` e `is_selected` para interactuar y comprobar estado.

## 3. Select y listas desplegables (40 segundos)

**Qué digo:**

> Para un `select` HTML usamos la clase `Select` de Selenium. En SauceDemo
> elegimos el orden ascendente de precios y verificamos que los precios quedan
> ordenados.

**Qué muestro y hago:** Abre `tests/test_esperas.py` y muestra
`test_products_can_be_sorted_by_price`; señala
`InventoryPage.select_sort_option("lohi")` y la aserción que compara la lista
con `sorted(prices)`. Para explicar un `select` aislado, muestra además
`test_select_por_valor` y elige “Verde” en la demo local.

**Qué debo entender:** `Select` funciona con elementos HTML `<select>` nativos;
un menú construido con otros elementos requiere otra estrategia.

## 4. Alertas (40 segundos)

**Qué digo:**

> Esta confirmación JavaScript pertenece al navegador. Esperamos a que aparezca,
> leemos el mensaje y probamos las dos respuestas: aceptar y cancelar.

**Qué muestro y hago:** Ejecuta `test_confirmacion_javascript_se_acepta` y
`test_confirmacion_javascript_se_cancela`; la página muestra “Aceptado” o
“Cancelado”. Luego, en `demos/test_bloque_6_sitio_externo.py`, señala el caso
“Click for JS Confirm” de `/javascript_alerts`.

**Qué debo entender:** Mientras la alerta está abierta, hay que interactuar con
ella mediante `driver.switch_to.alert` o una condición de espera para alertas.

## 5. Iframes (45 segundos)

**Qué digo:**

> Un iframe contiene otro documento dentro de la página. Selenium debe cambiar
> al contexto del marco antes de buscar o escribir en sus elementos y volver al
> documento principal cuando termina.

**Qué muestro y hago:** Ejecuta `test_interaccion_dentro_de_iframe_y_regreso_al_documento`.
Muestra `switch_to.frame` y `switch_to.default_content`; dentro del marco pulsa
“Acción en el marco” y se muestra “Acción dentro del iframe”.

**Qué debo entender:** Si buscamos un elemento del iframe sin cambiar el
contexto, Selenium no lo encuentra aunque esté visible. El módulo externo
también edita el TinyMCE de `/iframe` y regresa al documento principal.

## 6. Ventanas y pestañas (45 segundos)

**Qué digo:**

> Cuando una acción abre otra ventana o pestaña, Selenium permite comparar los
> identificadores antes y después, cambiar al nuevo contexto y regresar al
> original al cerrar la ventana secundaria.

**Qué muestro y hago:** Ejecuta `test_cambio_a_ventana_secundaria_y_regreso`.
Muestra el enlace `target="_blank"` a `demos/ventana_secundaria.html`, cómo se
guarda `current_window_handle`, se espera el segundo handle, se cambia de
ventana y se verifica el mensaje.
El módulo externo muestra el enlace “Click Here” de `/windows`.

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
En el módulo externo también se pasa sobre `.figure` en `/hovers` y se comprueba
el nombre que aparece.

**Qué debo entender:** Hover depende del estado visual de la página; se verifica
el resultado después de realizar la acción.

## 8. Upload de archivos (40 segundos)

**Qué digo:**

> Para un campo de tipo archivo, Selenium escribe la ruta completa del archivo
> en el input. No hace falta automatizar el cuadro del sistema operativo. En
> este ejemplo verificamos que la página recibió el nombre del archivo.

**Qué muestro y hago:** Muestra `demos/archivos/archivo_ejemplo.txt` y
`test_upload_selecciona_archivo_local`. Ejecuta la prueba; aparece
`archivo_ejemplo.txt` en la página. Para mostrar el flujo del sitio del curso,
abre también el caso `/upload` del módulo externo; selecciona el archivo y pulsa
el botón de envío.

**Qué debo entender:** Esta forma aplica a un `<input type="file">` accesible.
El sitio debe permitir que el navegador procese la selección.

## 9. Scroll y JavaScript directo (25 segundos)

**Qué digo:**

> Selenium también permite ejecutar JavaScript directamente en la página. En
> este caso usamos `scrollIntoView` para llevar hasta la pantalla un elemento
> que estaba al final del documento.

**Qué muestro y hago:** Muestra
`test_scroll_hasta_elemento_y_javascript_directo` y ejecuta esa prueba. El
elemento final debe quedar visible.

## 10. Transición a pytest y por qué lo usamos (50 segundos)

**Qué digo:**

> Hasta aquí vimos las acciones. Para organizarlas y ejecutarlas de forma
> repetible usamos pytest. Sus pruebas son funciones cuyo nombre empieza por
> `test_`, y sus resultados muestran claramente qué caso pasó o falló.

**Qué muestro:** La lista de funciones `test_...` y el comando de pytest en la
terminal. Explica que frente a repetir manualmente cada paso, una prueba se
puede volver a ejecutar y reporta el resultado.

**Qué debo entender:** pytest es el ejecutor y organizador de las pruebas; las
interacciones siguen realizándose mediante Selenium.

## 11. Estructura, `conftest.py`, fixture y `pytest.ini` (1 minuto)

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

## 12. Demostración de configuración y cierre (40 segundos)

**Qué digo:**

> Para ver la configuración en acción ejecuto este grupo de pruebas. La salida
> muestra cada caso y pytest genera el reporte configurado. Con esto queda lista
> la base para que la Persona 2B continúe con sus pruebas y los siguientes
> bloques del curso.

**Qué hago:** Ejecuta `python -m pytest tests/test_interacciones_bloque_6.py -v`.
La versión actual de las demos locales reúne nueve casos. Di que pasaron solo si
la consola termina mostrando `9 passed`. Después puedes abrir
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

Ejemplos específicos del sitio del curso (requieren Internet):

```powershell
python -m pytest demos/test_bloque_6_sitio_externo.py -v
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
- **La confirmación deja el navegador bloqueado:** acepta o cancela la alerta
  en el contexto de Selenium antes de buscar elementos de la página.
- **La prueba del iframe no encuentra el botón:** confirma que se cambió al
  frame antes de buscarlo.
- **La ventana secundaria no aparece:** permite ventanas emergentes para la
  página local y vuelve a ejecutar el caso.

## Lista de comprobación antes de grabar

- [ ] Estoy en la rama `parte-2a` y el repositorio no tiene cambios ajenos.
- [ ] Instalé las dependencias y probé el comando de demostración.
- [ ] El navegador inicia correctamente y no hay alertas previas abiertas.
- [ ] El archivo `archivo_ejemplo.txt` está en su ruta.
- [ ] Tengo abiertos `README.md`, `conftest.py`, `pytest.ini`, el test del
      Bloque 6 y la página de demo.
- [ ] Puedo mostrar las ventanas y el iframe en estado inicial antes de correr
      los casos automatizados.
- [ ] Si voy a mostrar el sitio externo, tengo Internet y ejecuto solo el módulo
      `demos/test_bloque_6_sitio_externo.py`.
- [ ] Ajusté el ritmo y el tiempo a la duración que indicó el profesor.
