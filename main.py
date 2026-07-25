from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait

import pandas as pd
from datetime import datetime
import os
import traceback

# Import crawler functions
from flipkart import crawl_flipkart
from amazon import crawl_amazon
from blinkit import crawl_blinkit
from zepto import crawl_zepto
from instamart import crawl_instamart

# Import email function
from email_sender import send_email


# ------------------- CONFIGURATION -------------------

today = datetime.now().strftime("%d-%m-%Y")

folder_path = r"C:\BACKUPD\CODING\WEB SCRAPING\Reports"

driver_path = r"C:\BACKUPD\chromedriver-win64\chromedriver-win64\chromedriver.exe"

# -----------------------------------------------------


# Create Reports folder if it doesn't exist
os.makedirs(folder_path, exist_ok=True)

# Chrome Driver
service = Service(driver_path)

options = Options()

# Automatically allow location
options.add_experimental_option(
    "prefs",
    {
        "profile.default_content_setting_values.geolocation": 1
    }
)

# Uncomment if you want headless mode
# options.add_argument("--headless=new")

options.add_argument(
    "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/120.0.0.0 Safari/537.36"
)

driver = webdriver.Chrome(service=service, options=options)

wait = WebDriverWait(driver, 20)

try:

    # ---------------- USER INPUT ----------------

    category = input("Enter Category : ")

    # ---------------- RUN CRAWLERS ----------------

    flipkart_df = crawl_flipkart(driver, wait, category)

    amazon_df = crawl_amazon(driver, wait, category)

    blinkit_df = crawl_blinkit(driver, wait, category)

    zepto_df = crawl_zepto(driver, wait, category)

    instamart_df = crawl_instamart(driver, wait, category)

    # ---------------- COMBINE DATA ----------------

    final_df = pd.concat(
        [
            flipkart_df,
            amazon_df,
            blinkit_df,
            zepto_df,
            instamart_df,
        ],
        ignore_index=True
    )

    # ---------------- SAVE CSV ----------------

    filename = f"{category}_{today}.csv"

    final_path = os.path.join(folder_path, filename)

    final_df.to_csv(
        final_path,
        index=False,
        encoding="utf-8-sig"
    )

    print("\n===================================")
    print("CSV Saved Successfully")
    print(final_path)
    print("===================================")

    print(f"\nTotal Products : {len(final_df)}")

    # ---------------- EMAIL REPORT ----------------

    send_email(final_path, filename, category)

    print("\nWorkflow Completed Successfully.")

except Exception as e:

    print("\n========== ERROR ==========\n")

    print("Exception Type :", type(e).__name__)
    print("Exception Message :", str(e))

    print("\n---------- FULL TRACEBACK ----------\n")

    traceback.print_exc()

    print("\n------------------------------------")

finally:

    driver.quit()

    print("\nBrowser Closed.")