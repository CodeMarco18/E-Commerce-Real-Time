from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from .base_page import BasePage

class StorefrontPage(BasePage):
    def wait_for_out_of_stock(self, nombre_producto):
        try:
            wait = WebDriverWait(self.driver, 10)
            # Buscamos el botón que esté dentro de la tarjeta del producto específico
            xpath_btn = f"//h4[contains(text(), '{nombre_producto}')]/following-sibling::button"
            # Esperamos a que el texto del botón cambie a "Sin Stock"
            wait.until(EC.text_to_be_present_in_element((By.XPATH, xpath_btn), "Sin Stock"))
            return True
        except:
            return False