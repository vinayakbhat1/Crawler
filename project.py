from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
from datetime import datetime
import os
import time
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders

today = datetime.now().strftime("%d-%m-%Y")
folder_path = r"C:\BACKUPD\CODING\WEB SCRAPING"

service = Service(r"C:\BACKUPD\chromedriver-win64\chromedriver-win64\chromedriver.exe")
options = Options()

# options.add_argument("--headless=new")

# Make browser appear more like a real user
options.add_argument(
    "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
)

driver = webdriver.Chrome(service=service, options=options)
wait = WebDriverWait(driver, 20)


try:
    driver.get("https://www.flipkart.com")

    # Close login popup
    close_button = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, ".b3wTlE"))
    )
    close_button.click()

    # Search category
    category_search = input("Enter the category: ")

    search_bar = wait.until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, ".nw1UBF.v1zwn25")
        )
    )

    search_bar.clear()
    search_bar.send_keys(category_search)
    search_bar.send_keys(Keys.ENTER)
    
    time.sleep(5)

    # Wait for products to load
    # wait.until(
    #     EC.presence_of_all_elements_located(
    #         (By.CSS_SELECTOR, ".RGLWAk")
    #     )
    # )

    cards = driver.find_elements(By.CSS_SELECTOR, "div[data-id]")
    # print(cards[0].get_attribute("outerHTML"))
    print(f"Cards found: {len(cards)}")

    names = []
    prices = []
    ratings = []
    urls = []
    skus = []
    rating_counts = []
    is_sponsoreds = []

    for card in cards:

        # SKU
        sku = card.get_attribute("data-id")

        # Name
        try:
            product_name = card.find_element(By.CSS_SELECTOR, ".RG5Slk").text
        except:
            product_name = ""

        # Price
        try:
            product_price = card.find_element(By.CSS_SELECTOR, ".hZ3P6w").text.replace('â‚¹' , '₹')
        except:
            product_price = ""

        # Rating
        try:
            product_rating = card.find_element(By.CSS_SELECTOR, ".MKiFS6").text
        except:
            product_rating = ""

        # URL
        try:
            product_url = card.find_element(By.TAG_NAME, "a").get_attribute("href")
        except:
            product_url = ""
            
        # Rating Count 
        
        try:
            rating_count = card.find_element(By.CSS_SELECTOR , ".PvbNMB").text
        except:
            rating_count = ""    
            
        try:
            card.find_element(By.CSS_SELECTOR, ".t7gRps")
            is_sponsored = "yes"
        except :
            is_sponsored ="no"
            
        
        # print(card.find_elements(By.CSS_SELECTOR, ".t7gRps"))

        skus.append(sku)
        names.append(product_name)
        prices.append(product_price)
        ratings.append(product_rating)
        urls.append(product_url)
        rating_counts.append(rating_count)
        is_sponsoreds.append(is_sponsored)

    df = pd.DataFrame({
        "Is_Sponsored": is_sponsoreds,
        "SKU": skus,
        "Name": names,
        "Price": prices,
        "Rating": ratings,
        "URL": urls,
        "Rating_counts" : rating_counts
    })
    df.insert(0, "Rank", range(1, len(df) + 1))

    filename = f"flipkart-{today}.csv"
    final_path = os.path.join(folder_path, filename)

    df.to_csv(final_path, index=False, encoding="utf-8-sig")

    print(df.head())
    print(f"\nCSV saved successfully at:\n{final_path}")
    
    
    # sending email 
    
    
    sender_email = ""
    reciever_email = ""    

    msg = MIMEMultipart()
    
    msg["From"] = sender_email
    msg["To"] = reciever_email
    msg["Subject"] = f"Flipkart category"
    
    body = f"""
            this is my flipkart project
            """
    msg.attach(MIMEText(body , 'plain'))
    
    with open (final_path ,'rb') as attachment:
        part = MIMEBase('application' , 'octet-stream')
        part.set_payload(attachment.read())
        
    encoders.encode_base64(part)
    
    part.add_header(
        "Content-Disposition",
        f'attachment; filename="{filename}"'
        )
    
    msg.attach(part)
    
    try:
        server = smtplib.SMTP('smtp.gmail.com',587)
        server.starttls()
        server.login(sender_email,"")
        server.sendmail(sender_email , reciever_email , msg.as_string())
        
        print("Email Sent Successfully")
        server.quit()

        
    except Exception as e:
        print(f"Email failed . Error {e}")
    
    
finally:
    driver.quit()