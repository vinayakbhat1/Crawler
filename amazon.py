from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC

import pandas as pd
import time


def crawl_amazon(driver, wait, category):

    print("\nStarting Amazon Crawler...")

    driver.get("https://www.amazon.in/")

    # Search Bar
    search_bar = wait.until(
        EC.element_to_be_clickable(
            (By.ID, "twotabsearchtextbox")
        )
    )

    search_bar.clear()
    search_bar.send_keys(category)
    search_bar.send_keys(Keys.ENTER)

    # Wait for search results
    wait.until(
        EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, "div[data-component-type='s-search-result']")
        )
    )

    time.sleep(2)

    # Product Cards
    cards = driver.find_elements(
        By.CSS_SELECTOR,
        "div[data-component-type='s-search-result']"
    )

    print(f"Amazon Products Found : {len(cards)}")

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
            sku = card.get_attribute("data-asin")
        except:
            sku = ""

        # Product Name
        try:
            product_name = card.find_element(
                By.CSS_SELECTOR,
                "h2 span"
            ).text
        except:
            product_name = ""

        # Price
        try:
            product_price = card.find_element(
                By.CSS_SELECTOR,
                ".a-price-whole"
            ).text
        except:
            product_price = ""

        # Rating
        try:
            product_rating = card.find_element(
                By.CSS_SELECTOR,
                "span.a-icon-alt"
            ).get_attribute("innerHTML").split(" ")[0]
        except:
            product_rating = ""

        # Rating Count
        try:
            rating_count = card.find_element(
                By.CSS_SELECTOR,
                "span.a-size-base.s-underline-text"
            ).text
        except:
            rating_count = ""

        # Product URL
        try:
            product_url = card.find_element(
                By.CSS_SELECTOR,
                "a.a-link-normal.s-line-clamp-2.s-link-style.a-text-normal"
            ).get_attribute("href")
        except:
            product_url = ""

        # Sponsored
        try:
            card.find_element(
                By.XPATH,
                ".//span[contains(text(),'Sponsored')]"
            )
            sponsored = "Yes"
        except:
            sponsored = "No"

        names.append(product_name)
        prices.append(product_price)
        ratings.append(product_rating)
        urls.append(product_url)
        skus.append(sku)
        rating_counts.append(rating_count)
        is_sponsoreds.append(sponsored)

    df = pd.DataFrame({
        "Platform": "Amazon",
        "Rank": range(1, len(names) + 1),
        "Is_Sponsored": is_sponsoreds,
        "SKU": skus,
        "Name": names,
        "Price": prices,
        "Rating": ratings,
        "Rating_Count": rating_counts,
        "URL": urls
    })

    print("Amazon Crawling Completed.")

    return df