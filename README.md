# Llenado de formulario con Selenium

Una página web con un formulario de registro de estudiante y un script de Python que lo llena solo.

## Requisitos

- Python 3.10 o superior
- Google Chrome
- Internet la primera vez, para que Selenium descargue el driver de Chrome

## Instalación

```
py -m pip install -r requirements.txt
```

En Mac o Linux, usa `python3` en lugar de `py`.

## Ejecución

Viendo el navegador:

```
py llenado_formulario.py
```

Sin abrir ventana:

```
py llenado_formulario.py --headless
```

- Si todo sale bien, se guarda `resultado_formulario.png`.
- Si algo falla, se guarda `error_formulario.png`.
- Si no existe `imagen_prueba.png`, el script la crea.
- Para cambiar los datos, edita el diccionario `DATOS` al inicio del script.

## Los 13 elementos

| # | Elemento | Tipo | ID |
|---|----------|------|----|
| 1 | Nombre | Input text | `nombre` |
| 2 | Apellido | Input text | `apellido` |
| 3 | Correo | Input email | `correo` |
| 4 | Género | Radio buttons | `genero-masculino`, `genero-femenino`, `genero-otro` |
| 5 | Teléfono | Input number | `telefono` |
| 6 | Fecha de nacimiento | Input date (DatePicker) | `fecha-nacimiento` |
| 7 | Materias | AutoComplete | `materias-input` |
| 8 | Hobbies | Checkboxes | `hobby-deportes`, `hobby-lectura`, `hobby-musica` |
| 9 | Cargar imagen | Input file (Upload) | `imagen` |
| 10 | Dirección | Textarea | `direccion` |
| 11 | Estado | Select (DropDown) | `estado` |
| 12 | Ciudad | Select dependiente (DropDown) | `ciudad` |
| 13 | Enviar | Button submit | `enviar` |
