from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

def book_shipment(shipment):
    """
    Open Elite Logistics site, fill booking form, submit, retrieve tracking number
    """
    options = Options()
    options.add_argument("--start-maximized")
    # options.add_argument("--headless=new")  # Uncomment for headless
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    
    try:
        driver.get("https://www.eliteslogistics.com.np/")
        wait = WebDriverWait(driver, 15)
        
        # Fill booking form - update selectors based on actual site
        driver.find_element(By.NAME, "receiver_name").send_keys(shipment.receiver_name)
        driver.find_element(By.NAME, "receiver_phone").send_keys(shipment.receiver_phone)
        driver.find_element(By.NAME, "receiver_address").send_keys(shipment.receiver_address)
        driver.find_element(By.NAME, "weight").send_keys(str(shipment.weight))
        driver.find_element(By.NAME, "cod_amount").send_keys(str(shipment.cod_amount))
        
        # Submit form
        driver.find_element(By.ID, "submit").click()
        
        # Wait for tracking number to appear
        tracking_element = wait.until(
            EC.presence_of_element_located((By.CLASS_NAME, "tracking-number"))
        )
        tracking_number = tracking_element.text.strip()
        return tracking_number
    
    except Exception as e:
        print("Booking error:", e)
        return None
    finally:
        driver.quit()


def track_shipment(tracking_number):
    """
    Open tracking page and retrieve current shipment status
    """
    options = Options()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    
    try:
        driver.get("https://www.eliteslogistics.com.np/track")
        wait = WebDriverWait(driver, 15)
        input_field = wait.until(EC.presence_of_element_located((By.NAME, "tracking_no")))
        input_field.send_keys(tracking_number)
        input_field.send_keys(Keys.RETURN)
        
        status_element = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "tracking-status")))
        return status_element.text
    except Exception as e:
        print("Tracking error:", e)
        return "Error retrieving status"
    finally:
        driver.quit()
