import pytest
import time
from pages.admin_page import AdminPage
from pages.storefront_page import StorefrontPage

def test_cp03_sincronizacion_realtime(driver):
    # Inicializamos las páginas (POM)
    admin = AdminPage(driver)
    store = StorefrontPage(driver)
    
    # 1. Acción en el Panel Administrativo
    driver.get("http://host.docker.internal:3000/admin")
    
    # IMPORTANTE: Cambiamos "PROD_001" por "1" para que coincida con app.py
    admin.set_stock("1", 0) 
    
    # 2. Validación en el Storefront (Tienda)
    driver.get("http://host.docker.internal:3000/store")
    
    # 3. La "Magia" Real-Time
    # Usamos el nombre exacto que pusiste en tu lista de productos de Flask
    nombre_producto = "Laptop" 
    resultado = store.wait_for_out_of_stock(nombre_producto)
    
    assert resultado is True, f"ERROR: El stock de {nombre_producto} no se actualizó a 'Sin Stock'"

@pytest.mark.parametrize("hilo", [1, 2])
def test_cp05_concurrencia_hilos(driver, hilo):
    """
    Este test se corre con 'pytest -n 2'
    Verifica que múltiples instancias del navegador puedan cargar la tienda sin colapsar.
    """
    store = StorefrontPage(driver)
    driver.get("http://host.docker.internal:3000/store")
    
    # Verificación simple de que la página cargó correctamente para cada hilo
    assert "Tienda" in driver.title or "Store" in driver.page_source