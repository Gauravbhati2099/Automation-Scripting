from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import time

options = Options()
options.add_argument("--headless=new")
options.add_argument("--disable-gpu")
options.add_argument("--window-size=1920,1080")
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)


driver.get("https://summerofcode.withgoogle.com/programs/2025/organizations")
wait = WebDriverWait(driver, 10)

# try:
#     dropdown_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR,"mat-select[aria-label='Items per page:']")))
#     dropdown_button.click()
#     time.sleep(1)

#     option_100 = wait.unitl(EC.element_to_be_clickable((By.XPATH, "//mat-option//span[text()='100]")))
#     option_100.click()
#     time.sleep(3)
# except Exception as e:
#     print("Failed to set 100 items per page:",e)

org_data= []

while True:
    wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "a.content")))
    time.sleep(2)

    cards = driver.find_elements(By.CSS_SELECTOR, "a.content")
    print(f"Found {len(cards)} cards on the currnet page")


    print(f" TOtal Organizations Loaded: {len(cards)}")


    for card in cards:
        try:
            name = card.find_element(By.CSS_SELECTOR, "div.info div.name").text
            link = card.get_attribute("href")
            description = card.find_element(By.CSS_SELECTOR, "div.info div.short-description").text
            logo = card.find_element(By.CSS_SELECTOR, "div.logo").value_of_css_property("background-image")
            logo_url = logo.replace('url("','').replace('")','')if "url" in logo else ""

            org_data.append({
                "Name": name,
                "Link": link,
                "Description": description,
                "Logo URL" : logo_url
            })
        except Exception as e:
            print(f"Skipped a card due to error:{e}")
            continue
    try:
        next_button = driver.find_element(By.CSS_SELECTOR, "button[aria-label='Next page']")
        if "disabled" in next_button.get_attribute("class"):
            print("Reached last page.")
            break
        next_button.click()
        print("Going to next page...")
        time.sleep(2)
    except Exception as e:
        print("Next page button not found or failure to click:".e)
        break
df = pd.DataFrame(org_data)
df.to_excel("gsoc_2025_orgs.xlsx",index = False)
print("Saved to gsoc_2025_orgs.xlsx")

driver.quit()