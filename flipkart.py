from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC

import pandas as pd
import time


def crawl_flipkart(driver, wait, category):

    print("\nStarting Flipkart Crawler...")

    driver.get("https://www.flipkart.com")

    # Close login popup
    try:
        close_button = wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, ".b3wTlE")
            )
        )
        close_button.click()
    except:
        pass

    # Search Bar
    search_bar = wait.until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, "input[name='q']")
        )
    )

    search_bar.clear()
    search_bar.send_keys(category)
    search_bar.send_keys(Keys.ENTER)

    time.sleep(5)

    cards = driver.find_elements(
        By.CSS_SELECTOR,
        "div[data-id]"
    )

    print(f"Flipkart Products Found : {len(cards)}")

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

        # Product Name
        try:
            product_name = card.find_element(
                By.CSS_SELECTOR,
                "a.pIpigb"
            ).text.strip()
        except:
            try:
                product_name = card.find_element(
                    By.CSS_SELECTOR,
                    ".RG5Slk"
                ).text.strip()
            except:
                product_name = ""

        # Price
        try:
            product_price = card.find_element(
                By.CSS_SELECTOR,
                ".hZ3P6w"
            ).text.replace("â‚¹", "₹")
        except:
            product_price = ""

        # Rating
        try:
            product_rating = card.find_element(
                By.CSS_SELECTOR,
                ".MKiFS6"
            ).text
        except:
            product_rating = ""

        # Rating Count
        try:
            rating_count = card.find_element(
                By.CSS_SELECTOR,
                ".PvbNMB"
            ).text
        except:
            rating_count = ""

        # URL
        try:
            product_url = card.find_element(
                By.CSS_SELECTOR,
                "a.pIpigb"
            ).get_attribute("href")
        except:
            try:
                product_url = card.find_element(
                    By.TAG_NAME,
                    "a"
                ).get_attribute("href")
            except:
                product_url = ""

        # Sponsored
        try:
            card.find_element(
                By.CSS_SELECTOR,
                ".t7gRps"
            )
            sponsored = "Yes"
        except:
            sponsored = "No"

        names.append(product_name)
        prices.append(product_price)
        ratings.append(product_rating)
        rating_counts.append(rating_count)
        urls.append(product_url)
        skus.append(sku)
        is_sponsoreds.append(sponsored)

    df = pd.DataFrame({
        "Platform": "Flipkart",
        "Rank": range(1, len(names) + 1),
        "Is_Sponsored": is_sponsoreds,
        "SKU": skus,
        "Name": names,
        "Price": prices,
        "Rating": ratings,
        "Rating_Count": rating_counts,
        "URL": urls
    })

    print("Flipkart Crawling Completed.")

    return df