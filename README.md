# 🛒 Multi-Platform E-Commerce Web Crawler

A Selenium-based web crawler that searches products across multiple e-commerce platforms, extracts product information, consolidates the results into a single CSV report, and automatically emails the report.

---

## Features

- Search products using a single keyword.
- Crawl multiple e-commerce websites:
  - Flipkart
  - Amazon
  - Blinkit
  - Zepto
  - Instamart
- Extract:
  - Product Rank
  - Product Name
  - SKU
  - Price
  - Rating
  - Rating Count
  - Sponsored Status
  - Product URL
- Merge data from all platforms into one CSV file.
- Automatically email the generated report.
- Structured code with separate crawler modules for each platform.

---

## Tech Stack

- Python
- Selenium
- Pandas
- SMTP (Email Automation)
- ChromeDriver

---

## Project Structure

```
multiplatformcrawler/
│
├── main.py
├── flipkart.py
├── amazon.py
├── blinkit.py
├── zepto.py
├── instamart.py
├── email_sender.py
├── requirements.txt
└── Reports/
```

---

## Installation

Clone the repository

```bash
git clone https://github.com/vinayakbhat1/Crawler.git
```

Move into the project directory

```bash
cd Crawler
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Configure ChromeDriver

Download the ChromeDriver version matching your Chrome browser.

Update the path inside `main.py`:

```python
driver_path = r"PATH_TO_CHROMEDRIVER"
```

---

## Run the Project

```bash
python main.py
```

Example:

```
Enter Category : laptop
```

The crawler will

- Search every platform
- Collect product data
- Generate a combined CSV
- Send the CSV via email

---

## Output

Example CSV format

| Platform | Rank | Sponsored | SKU | Name | Price | Rating | Rating Count | URL |
|----------|-----:|-----------|-----|------|------:|-------:|--------------:|-----|
| Flipkart | 1 | No | ABC123 | HP Laptop | ₹54,999 | 4.4 | 1,253 | Link |
| Amazon | 1 | Yes | XYZ456 | HP Laptop | ₹55,499 | 4.3 | 894 | Link |

---

## Libraries Used

- selenium
- pandas
- smtplib
- email
- os
- datetime
- time

---

## Future Improvements

- Export to Excel
- Store results in SQL database
- Scheduled crawling using Task Scheduler/Cron
- Streamlit dashboard
- Price comparison analytics
- Historical price tracking
- Docker support
- Logging and exception monitoring

---

## Author

**Vinayak Bhat**

GitHub: https://github.com/vinayakbhat1

---

## Disclaimer

This project is developed for educational and learning purposes. Website structures may change over time, requiring updates to the scraping selectors.
