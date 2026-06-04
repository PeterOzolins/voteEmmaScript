import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

# Initialize Driver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
url = "YOUR_URL_HERE"

try:
    # 1. Open and refresh the page
    driver.get(url)
    driver.refresh()
    
    # 2. CHECK FOR IFRAMES (Crucial for Polling Widgets)
    # If the poll is inside a frame, Selenium must switch to it first.
    # We look for common poll provider frames (like PollDaddy/Crowdsignal)
    iframes = driver.find_elements(By.TAG_NAME, "iframe")
    for index, iframe in enumerate(iframes):
        iframe_src = iframe.get_attribute("src") or ""
        if "crowdsignal" in iframe_src or "polldaddy" in iframe_src:
            driver.switch_to.frame(index)
            print(f"Switched to poll iframe found at index {index}")
            break

    # 3. Use Explicit Waits to find the Radio Button
    # This waits up to 10 seconds for the element to exist and be clickable
    wait = WebDriverWait(driver, 10)
    
    print("Waiting for radio button...")
    radio_btn = wait.until(
        EC.element_to_be_clickable((By.ID, "PDI_answer74620362"))
    )
    # If standard click fails, use JavaScript to force click it
    driver.execute_script("arguments[0].click();", radio_btn)
    print("Radio button successfully selected!")

    # 4. Wait for and click the Submit Button
    print("Waiting for submit button...")
    submit_btn = wait.until(
        EC.element_to_be_clickable((By.ID, "pd-vote-button17063111"))
    )
    driver.execute_script("arguments[0].click();", submit_btn)
    print("Submit button successfully clicked!")

    time.sleep(5)

except Exception as e:
    print(f"An error occurred: {e}")
    # Print the page source to help debug if elements are completely missing
    print("\n--- Diagnostic: Checking if target IDs exist in current frame context ---")
    html = driver.page_source
    print(f"Radio ID found in HTML: {'PDI_answer74620362' in html}")
    print(f"Submit ID found in HTML: {'pd-vote-button17063111' in html}")

finally:
    driver.quit()
