from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import urllib.parse
import time

PHONE_NUMBER = input("Geef een telefoonnummer (vergeet +32 niet!) ")
MESSAGE = input("Geef je bericht in: \n")
REPEAT = int(input("Hoeveel keer wil je het bericht verzenden? "))

def send_whatsapp_message(phone_number, message, repeat):
    url = f"https://web.whatsapp.com/send?phone={phone_number}"

    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    driver.get(url)

    wait = WebDriverWait(driver, 60)

    try:
        message_box = wait.until(EC.element_to_be_clickable((By.XPATH, "//div[@contenteditable='true'][@data-tab='10']")))
        message_box.click()
        time.sleep(0.5)

        for i in range(repeat):
            message_box.send_keys(message)
            message_box.send_keys(Keys.ENTER)
            print(f"Bericht {i+1} verzonden!")
            time.sleep(1)  # kleine pauze tussen berichten

        time.sleep(5)

    except Exception as e:
        print("Fout tijdens verzenden:", e)
    finally:
        driver.quit()

if __name__ == "__main__":
    send_whatsapp_message(PHONE_NUMBER, MESSAGE, REPEAT)
