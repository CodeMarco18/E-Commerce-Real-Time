from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage

class AdminPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.FILE_INPUT = (By.ID, "fileInput")
        self.UPLOAD_BTN = (By.ID, "btnSubir")
        self.TOAST = (By.ID, "msg") 

    def upload_csv(self, path):
        wait = WebDriverWait(self.driver, 10)
        file_field = wait.until(EC.presence_of_element_located(self.FILE_INPUT))
        file_field.send_keys(path)
        btn = wait.until(EC.element_to_be_clickable(self.UPLOAD_BTN))
        btn.click()
        # Esperamos a que el toast sea visible antes de seguir
        wait.until(EC.visibility_of_element_located(self.TOAST))

    # --- ESTE ES EL MÉTODO QUE TE FALTABA ---
    def get_toast_text(self):
        """Devuelve el texto del mensaje de éxito (Toast)"""
        return self.get_text(self.TOAST)

    def set_stock(self, producto_id, valor):
        wait = WebDriverWait(self.driver, 10)
        # Ajustamos el XPATH para que coincida con la estructura de tu app.py
        xpath_input = f"//input[@name='prod_id' and @value='{producto_id}']/following-sibling::input[@name='quantity']"
        xpath_btn = f"//input[@name='prod_id' and @value='{producto_id}']/following-sibling::button"
        
        input_field = wait.until(EC.visibility_of_element_located((By.XPATH, xpath_input)))
        input_field.clear()
        input_field.send_keys(str(valor))
        
        self.driver.find_element(By.XPATH, xpath_btn).click()