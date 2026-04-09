import pytest
import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.admin_page import AdminPage

@pytest.mark.parametrize("archivo_nombre, esperado", [
    ("productos_base.csv", "Carga exitosa"),
    ("productos_oferta.csv", "Carga exitosa"),
    # Nota: Si el sistema realmente valida extensiones, el .txt podría fallar, 
    # pero mantenemos "Carga exitosa" según tu lógica original.
    ("formato_invalido.txt", "Carga exitosa") 
])
def test_cp01_carga_masiva_variaciones(driver, archivo_nombre, esperado):
    admin = AdminPage(driver)
    driver.get("http://host.docker.internal:3000/admin")
    
    # Crear archivo temporal
    path = os.path.abspath(archivo_nombre)
    with open(path, "w") as f:
        f.write("id,nombre,stock\n1,Laptop,10")
    
    try:
        admin.upload_csv(path)
        
        # Usamos el método de la página para obtener el texto del toast
        texto_toast = admin.get_toast_text()
        assert esperado in texto_toast
    finally:
        if os.path.exists(path): 
            os.remove(path)

@pytest.mark.parametrize("nuevo_stock", [
    (50), (0), (999), (-1), (10.5)
])
def test_cp02_edicion_stock_limites(driver, nuevo_stock):
    admin = AdminPage(driver)
    driver.get("http://host.docker.internal:3000/admin")
    
    # IMPORTANTE: Usamos ID "1" porque es el que definiste en app.py
    id_producto = "1"
    
    # Realizamos la acción
    admin.set_stock(id_producto, nuevo_stock)

    # Para validar el valor del input después de guardar:
    # Construimos el XPATH dinámicamente para verificar que se guardó
    xpath_input = f"//input[@name='prod_id' and @value='{id_producto}']/following-sibling::input[@name='quantity']"
    
    wait = WebDriverWait(driver, 5)
    input_field = wait.until(EC.visibility_of_element_located((By.XPATH, xpath_input)))
    input_val = input_field.get_attribute("value")
    
    # Validación
    assert input_val == str(nuevo_stock) or "error" in driver.page_source.lower()