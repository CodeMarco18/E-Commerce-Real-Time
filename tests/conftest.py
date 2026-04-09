import pytest
import time
from selenium import webdriver

@pytest.fixture(scope="session")
def driver(request):
    grid_url = "http://localhost:4444/wd/hub"
    

    worker_id = getattr(request.config, "workerinput", {}).get("worker", "master")
    
    if worker_id == "gw1":
        options = webdriver.FirefoxOptions()
        print("\n--- INICIANDO SESIÓN EN FIREFOX ---")
    else:
        options = webdriver.ChromeOptions()
        print("\n--- INICIANDO SESIÓN EN CHROME ---")

    max_retries = 5
    for i in range(max_retries):
        try:
            driver = webdriver.Remote(command_executor=grid_url, options=options)
            driver.maximize_window()
            yield driver
            driver.quit()
            return
        except Exception as e:
            if i == max_retries - 1: raise e
            time.sleep(5)