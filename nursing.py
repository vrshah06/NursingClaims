from selenium import webdriver
import time

driver = webdriver.Chrome()
driver.get("https://flmdpcn6yhca0x3cetapp.ecwcloud.com/mobiledoc/jsp/webemr/login/newLogin.jsp")

# Step 1: Enter username
driver.execute_script("""
    document.querySelector("input[type='text']").value = "VishwaShah";
""")

# Step 2: Click Next automatically
driver.execute_script("""
    document.querySelector("#nextStep").click();
""")

time.sleep(2)  # give time for password field to load

# Step 3: Enter password automatically
driver.execute_script("""
    document.querySelector("input[type='password']").value = "MedicalBilling@!12";
""")

# Step 4: Click Login automatically
driver.execute_script("""
    document.querySelector("#Login").click();
""")

time.sleep(5)
print("✅ Logged in without pressing Next or Enter")
#----------------------------------------------------------------------------------------------------
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

WebDriverWait(driver, 60).until(
    EC.presence_of_element_located((By.ID, "jellybean-panelLink22"))  # "S" button
)

# Click on the "S" button once it is clickable
s_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.ID, "jellybean-panelLink22"))
)
s_button.click()

print("✅ Dashboard loaded and 'S' clicked automatically!")

#--------------------------------------------------------------------------------------------------
