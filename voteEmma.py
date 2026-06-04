import time
from selenium import webdriver
from selenium.webdriver.common.by import By

# 1. Initialize the browser (Chrome in this example)
driver = webdriver.Chrome()

try:
    # 2. Load the target webpage
    driver.get("https://www.stargazette.com/story/sports/high-school/2026/06/01/guthrie-athlete-of-the-week-voting-for-cny-newspapers-for-may-23-29/90327638007/")

    # 3. Reload the page (if needed)
    #driver.refresh()
    time.sleep(25)  # Wait for 2 seconds to let the page load completely
    print("Done waiting for page load...")

    # 4. Find the specific radio button and click it
    # Replace 'radio_button_id' with the actual ID, Name, or Value of your radio button
    radio_button = driver.find_element(By.NAME, "PDI_answer17063111")
    radio_button.click()
    print("Radio button selected.")

    # 5. Find the submit button and click it
    # Replace 'submit_button_id' with your actual form submit button ID
    submit_button = driver.find_element(By.ID, "pd-vote-button17063111")
    submit_button.click()
    print("Form submitted successfully.")

    # Keep the browser open briefly to see the result
    time.sleep(5)

finally:
    # 6. Close the browser window
    driver.quit()
