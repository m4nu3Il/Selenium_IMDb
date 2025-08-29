from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

# Ruta del ejecutable de ChromeDriver, en este caso esta en disco local d
webdriver_path = r"D:/chromedriver-win64/chromedriver-win64/chromedriver.exe"

# Configurar opciones de Chrome
chrome_options = Options()
chrome_options.add_experimental_option("detach", True)  # Mantener la ventana abierta

# Iniciar el servicio de ChromeDriver
service = Service(webdriver_path)
driver = webdriver.Chrome(service=service, options=chrome_options)

# Abrir Google para probar
driver.get("https://www.google.com")
