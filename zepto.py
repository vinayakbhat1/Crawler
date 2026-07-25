from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC

import pandas as pd
import time


def crawl_zepto(driver, wait, category):

    print("\nStarting Zepto Crawler...")

    driver.get("https://www.zeptonow.com/")

    # Let homepage finish loading
    time.sleep(8)

    # Open Search
    search_button = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "a[aria-label='Search for products']")
        )
    )

    driver.execute_script("arguments[0].click();", search_button)

    time.sleep(3)

    # Search Bar
    search_bar = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "input")
        )
    )

    driver.execute_script("arguments[0].click();", search_bar)

    time.sleep(2)

    # Clear existing text
    search_bar.send_keys(Keys.CONTROL + "a")
    search_bar.send_keys(Keys.DELETE)

    time.sleep(1)

    # Type slowly
    for letter in category:
        search_bar.send_keys(letter)
        time.sleep(0.3)

    time.sleep(2)

    print("Typed Value :", search_bar.get_attribute("value"))

    # Click first suggestion if available
    try:

        suggestions = wait.until(
            EC.presence_of_all_elements_located(
                (
                    By.CSS_SELECTOR,
                    "a[href*='search'], a[href*='product']"
                )
            )
        )

        driver.execute_script(
            "arguments[0].click();",
            suggestions[0]
        )

    except:

        search_bar.send_keys(Keys.ENTER)

    # Wait for products
    time.sleep(5)

    try:
        wait.until(
            EC.presence_of_all_elements_located(
                (
                    By.CSS_SELECTOR,
                    "a.B4vNQ"
                )
            )
        )
    except:
        pass

    # Scroll until all products load
    previous = 0

    while True:

        driver.execute_script(
            "window.scrollTo(0, document.body.scrollHeight);"
        )

        time.sleep(2)

        cards = driver.find_elements(
            By.CSS_SELECTOR,
            "a.B4vNQ"
        )

        print("Loaded :", len(cards))

        if len(cards) == previous:
            break

        previous = len(cards)

    cards = driver.find_elements(
        By.CSS_SELECTOR,
        "a.B4vNQ"
    )

    print(f"Zepto Products Found : {len(cards)}")

    names = []
    prices = []
    ratings = []
    urls = []
    skus = []
    rating_counts = []
    is_sponsoreds = []

    for card in cards:

        try:
            product_url = card.get_attribute("href")
        except:
            product_url = ""

        try:
            sku = product_url.split("/pvid/")[-1]
        except:
            sku = ""

        try:
            product_name = card.find_element(
                By.CSS_SELECTOR,
                ".cQAjo6.ch5GgP"
            ).text
        except:
            product_name = ""

        try:
            product_price = card.find_element(
                By.CSS_SELECTOR,
                "div[data-slot-id='EdlpPrice'] span"
            ).text
        except:
            product_price = ""

        try:
            product_rating = card.find_element(
                By.CSS_SELECTOR,
                "div[data-slot-id='RatingInformation'] .cPdMhv"
            ).text
        except:
            product_rating = ""

        try:
            rating_count = card.find_element(
                By.CSS_SELECTOR,
                "div[data-slot-id='RatingInformation'] .cuNaP7"
            ).text
        except:
            rating_count = ""

        try:
            card.find_element(
                By.CSS_SELECTOR,
                "div[data-slot-id='SponsorTag']"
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
        "Platform": "Zepto",
        "Rank": range(1, len(names) + 1),
        "Is_Sponsored": is_sponsoreds,
        "SKU": skus,
        "Name": names,
        "Price": prices,
        "Rating": ratings,
        "Rating_Count": rating_counts,
        "URL": urls
    })

    print("Zepto Crawling Completed.")

    return df