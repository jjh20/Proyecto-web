# Proyecto: Llenado automático de formularios con Python y Selenium
# Ejecutar con:  py llenado_formulario.py

import time
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Rutas de la página y de la imagen (en la misma carpeta que este archivo)
carpeta = Path(__file__).parent
pagina = (carpeta / "formulario.html").resolve().as_uri()
imagen = str((carpeta / "imagen_prueba.png").resolve())

# Abrir el navegador y la página
driver = webdriver.Chrome()
driver.maximize_window()
driver.get(pagina)
espera = WebDriverWait(driver, 10)


def pausa():
    time.sleep(1)  # solo para que se vea el llenado paso a paso


# 1. Nombre (TextBox)
driver.find_element(By.ID, "nombre").send_keys("Ana")
pausa()

# 2. Apellido (TextBox)
driver.find_element(By.ID, "apellido").send_keys("Pérez")
pausa()

# 3. Correo (Email)
driver.find_element(By.ID, "correo").send_keys("ana.perez@ejemplo.com")
pausa()

# 4. Género (RadioButton)
driver.find_element(By.ID, "genero-femenino").click()
pausa()

# 5. Teléfono (Number)
driver.find_element(By.ID, "telefono").send_keys("8095551234")
pausa()

# 6. Fecha de nacimiento (DatePicker) -> formato día, mes, año
driver.find_element(By.ID, "fecha-nacimiento").send_keys("17052004")
pausa()

# 7. Materias (AutoComplete): escribir, esperar la sugerencia y pulsar Enter
campo_materias = driver.find_element(By.ID, "materias-input")
for materia in ["Program", "Matem", "Ingl"]:
    campo_materias.send_keys(materia)
    espera.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "#materias-sugerencias li")))
    campo_materias.send_keys(Keys.ENTER)
    pausa()

# 8. Hobbies (CheckBox)
driver.find_element(By.ID, "hobby-lectura").click()
driver.find_element(By.ID, "hobby-musica").click()
pausa()

# 9. Cargar imagen (Upload File): se envía la ruta del archivo
driver.find_element(By.ID, "imagen").send_keys(imagen)
pausa()

# 10. Dirección (TextArea)
driver.find_element(By.ID, "direccion").send_keys("Calle Duarte #25, Los Jardines")
pausa()

# 11. Provincia (DropDown)
Select(driver.find_element(By.ID, "estado")).select_by_visible_text("Santiago")
pausa()

# 12. Ciudad (DropDown): se llena después de elegir la provincia
Select(driver.find_element(By.ID, "ciudad")).select_by_visible_text("Santiago de los Caballeros")
pausa()

# 13. Botón Enviar (Button)
driver.find_element(By.ID, "enviar").click()

# Comprobar que salió el mensaje de éxito
titulo = espera.until(EC.visibility_of_element_located((By.ID, "modal-titulo")))
print("Resultado:", titulo.text)

driver.save_screenshot(str(carpeta / "resultado_formulario.png"))
print("Captura guardada en resultado_formulario.png")

time.sleep(5)
driver.quit()