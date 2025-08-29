import os
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

# Ruta donde quieres que se descargue el archivo
download_directory = r"C:/Users/Manu3l/Downloads"

# Configurar Chrome para descargar archivos automáticamente
chrome_options = Options()
chrome_options.add_experimental_option("prefs", {
    "download.default_directory": download_directory,  # Carpeta de descargas personalizada
    "download.prompt_for_download": False,  # No preguntar dónde guardar el archivo
    "download.directory_upgrade": True,
    "safebrowsing.enabled": True
})

# Ruta del WebDriver (en este caso en el disco local d)
webdriver_path = r"D:/chromedriver-win64/chromedriver-win64/chromedriver.exe"
service = Service(webdriver_path)
driver = webdriver.Chrome(service=service, options=chrome_options)

try:
    # 1. Abrir la página de descarga
    url = "https://datasets.imdbws.com/"
    driver.get(url)

    # 2. Buscar el enlace del archivo CSV (por ejemplo, un archivo específico)
    file_name = "title.ratings.tsv.gz"  # Nombre del archivo deseado
    try:
        download_link = driver.find_element(By.LINK_TEXT, file_name)  # Busca el enlace con el texto del archivo
        # 3. Hacer clic para descargar
        download_link.click()
        print(f"Descarga iniciada: {file_name}")
    except:
        print(f"No se encontró el archivo: {file_name}")

    # 4. Esperar a que la descarga termine (ajustar según el tamaño del archivo)
    time.sleep(10)

    print(f"Archivo '{file_name}' descargado en {download_directory}")

finally:
    # Cerrar el navegador
    driver.quit()
