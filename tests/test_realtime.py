import time
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.admin_page import AdminPage

def test_cp03_realtime_update(driver):
    wait = WebDriverWait(driver, 10)
    
    # URL para entorno Docker/Grid
    BASE_URL = "http://host.docker.internal:3000"
    ID_PRODUCTO = "1"
    NOMBRE_PRODUCTO = "Laptop"
    
    # --- PASO 0: RESET DE STOCK ---
    driver.get(f"{BASE_URL}/admin")
    admin = AdminPage(driver)
    admin.set_stock(ID_PRODUCTO, 10) 
    
    # 1. Abrir Tienda
    driver.get(f"{BASE_URL}/store")
    
    # Buscamos el botón dinámicamente por el nombre del producto
    xpath_btn = f"//h4[contains(text(), '{NOMBRE_PRODUCTO}')]/following-sibling::button"
    boton_tienda = wait.until(EC.presence_of_element_located((By.XPATH, xpath_btn)))
    
    # Verificamos estado inicial
    assert "Comprar" in boton_tienda.text or "En Stock" in boton_tienda.text
    
    # 2. Abrir Admin en pestaña nueva (Simulación de segundo usuario)
    driver.execute_script(f"window.open('{BASE_URL}/admin', '_blank');")
    driver.switch_to.window(driver.window_handles[1])
    
    # Usamos la Page Object para modificar el stock en la nueva pestaña
    admin_tab = AdminPage(driver)
    admin_tab.set_stock(ID_PRODUCTO, 0) # Agotamos el stock
    
    driver.switch_to.window(driver.window_handles[0])
    
 
    wait.until(EC.text_to_be_present_in_element((By.XPATH, xpath_btn), "Sin Stock"))
    
    boton_final = driver.find_element(By.XPATH, xpath_btn)
    
   
    assert "Sin Stock" in boton_final.text
    assert not boton_final.is_enabled() # El botón debería estar deshabilitado