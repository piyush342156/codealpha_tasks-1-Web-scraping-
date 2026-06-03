# =====================================================
# Web Scraping Project - Books to Scrape
# CodeAlpha Data Analytics Internship - Task 2
# Author: <Your Name>
# =====================================================

import os
import requests
from bs4 import BeautifulSoup
import pandas as pd

# Base URL for scraping
BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"

# Lists to store scraped data
book_names = []
prices = []
ratings = []
availability = []

# Make sure data folder exists
os.makedirs("data", exist_ok=True)


def scrape_books(num_pages=5):
    """Scrape book data from the given number of pages."""

    for page in range(1, num_pages + 1):
        url = BASE_URL.format(page)
        print(f"Scraping page {page} ...")

        try:
            response = requests.get(url, timeout=10)
            response.encoding = "utf-8"  # Fix the encoding issue
            response.raise_for_status()
        except requests.exceptions.RequestException as e:
            print(f"Error on page {page}: {e}")
            continue

        soup = BeautifulSoup(response.text, "lxml")
        books = soup.find_all("article", class_="product_pod")

        for book in books:
            # Book name
            name = book.h3.a["title"]

            # Price (clean encoding)
            price = book.find("p", class_="price_color").text
            price = price.replace("Â", "").strip()

            # Rating (class like 'star-rating Three')
            rating = book.p["class"][1]

            # Stock availability
            stock = book.find("p", class_="instock availability").text.strip()

            book_names.append(name)
            prices.append(price)
            ratings.append(rating)
            availability.append(stock)

    return pd.DataFrame({
        "Book Name": book_names,
        "Price": prices,
        "Rating": ratings,
        "Availability": availability
    })


if __name__ == "__main__":
    df = scrape_books(num_pages=5)

    # Save dataset
    output_file = "data/books_dataset.csv"
    df.to_csv(output_file, index=False, encoding="utf-8-sig")

    print("\n--- First 5 Rows ---")
    print(df.head())
    print(f"\nTotal books scraped: {len(df)}")
    print(f"Dataset saved successfully at: {output_file}")
