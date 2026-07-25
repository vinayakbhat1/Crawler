from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC

import pandas as pd
import time


def crawl_blinkit(driver, wait, category):

    print("\nStarting Blinkit Crawler...")

    driver.get("https://blinkit.com/")

    # Detect Location
    detect_location = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "button.location-box")
        )
    )
    detect_location.click()

    time.sleep(5)

    # Open Search
    search_button = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "a[href='/s/']")
        )
    )
    search_button.click()

    # Search Bar
    search_bar = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "input")
        )
    )

    search_bar.clear()
    search_bar.send_keys(category)
    search_bar.send_keys(Keys.ENTER)

    time.sleep(5)

    # Product Cards
    cards = driver.find_elements(
        By.CSS_SELECTOR,
        "div[id][role='button']"
    )

    print(f"Blinkit Products Found : {len(cards)}")

    names = []
    prices = []
    ratings = []
    urls = []
    skus = []
    rating_counts = []
    is_sponsoreds = []

    for card in cards:

        # SKU
        try:
            sku = card.get_attribute("id")
        except:
            sku = ""

        # Product Name
        try:
            product_name = card.find_element(
                By.CSS_SELECTOR,
                ".tw-text-300.tw-font-semibold.tw-line-clamp-2"
            ).text
        except:
            product_name = ""

        # Price
        try:
            product_price = card.find_element(
                By.CSS_SELECTOR,
                ".tw-text-200.tw-font-semibold"
            ).text
        except:
            product_price = ""

        # Blinkit doesn't show ratings
        product_rating = ""

        # Blinkit doesn't show rating counts
        rating_count = ""

        # Product URL
        # try:
        #     slug = (
        #         product_name.lower()
        #         .replace(",", "")
        #         .replace("(", "")
        #         .replace(")", "")
        #         .replace("/", "-")
        #         .replace(" ", "-")
        #     )

        #     product_url = (
        #         f"https://blinkit.com/prn/{slug}/prid/{sku}"
        #     )

        # except:
        #     product_url = ""

        # Sponsored
        sponsored = "No"

        names.append(product_name)
        prices.append(product_price)
        ratings.append(product_rating)
        # urls.append(product_url)
        skus.append(sku)
        rating_counts.append(rating_count)
        is_sponsoreds.append(sponsored)

    df = pd.DataFrame({
        "Platform": "Blinkit",
        "Rank": range(1, len(names) + 1),
        "Is_Sponsored": is_sponsoreds,
        "SKU": skus,
        "Name": names,
        "Price": prices,
        "Rating": ratings,
        "Rating_Count": rating_counts,
        # "URL": urls
    })

    print("Blinkit Crawling Completed.")

    return df