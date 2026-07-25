from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC

import pandas as pd
import time


def crawl_instamart(driver, wait, category):

    print("\nStarting Instamart Crawler...")

    driver.get("https://www.instamart.in")

    time.sleep(5)

    # Detect Location
    try:
        detect_button = wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, ".sc-cwHptR.legbXC")
            )
        )
        detect_button.click()
        time.sleep(5)

    except:
        print("Detect Location button not found.")

    # Search Button
    search_button = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "button[data-testid='search-container']")
        )
    )

    driver.execute_script("arguments[0].click();", search_button)

    # Search Input
    search_bar = wait.until(
        EC.visibility_of_element_located(
            (
                By.CSS_SELECTOR,
                "input[data-testid='search-page-header-search-bar-input']"
            )
        )
    )

    driver.execute_script("arguments[0].focus();", search_bar)

    time.sleep(1)

    search_bar.send_keys(category)

    search_bar.send_keys(Keys.ENTER)


    wait.until(
        EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, "div[data-testid='item-collection-card-full']")
        )
    )

    cards = driver.find_elements(
        By.CSS_SELECTOR,
        "div[data-testid='item-collection-card-full']"
    )

    print(f"Instamart Products Found : {len(cards)}")

    names = []
    prices = []
    ratings = []
    urls = []
    skus = []
    rating_counts = []
    is_sponsoreds = []

    for card in cards:

        sku = ""

        try:
            product_name = card.find_element(
                By.CSS_SELECTOR,
                "div._1lbNR"
            ).text
        except:
            product_name = ""

        try:
            product_price = card.find_element(
                By.CSS_SELECTOR,
                "._2enD- sc-gEvEer.iQcBUp._2jn41"
            ).text
        except:
            product_price = ""

        product_rating = ""
        rating_count = ""
        product_url = ""

        try:
            card.find_element(
                By.CSS_SELECTOR,
                "div[data-testid='badge-wrapper']"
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
        "Platform": "Instamart",
        "Rank": range(1, len(names) + 1),
        "Is_Sponsored": is_sponsoreds,
        "SKU": skus,
        "Name": names,
        "Price": prices,
        "Rating": ratings,
        "Rating_Count": rating_counts,
        "URL": urls
    })

    print("Instamart Crawling Completed.")

    return df