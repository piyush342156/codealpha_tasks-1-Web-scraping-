# Web Scraping - Books Dataset Project

A complete **Web Scraping** project built as part of the **CodeAlpha Data Analytics Internship**. This project scrapes book information from [Books to Scrape](https://books.toscrape.com/) using Python, BeautifulSoup, and Requests, then performs data analysis and visualization.

---

## Project Description
This project demonstrates real-world web scraping by collecting:
- Book Names
- Prices
- Ratings (1–5 stars)
- Availability

The scraped data is cleaned, analyzed, and visualized to extract meaningful insights about book pricing, ratings, and availability.

---

## Objectives
- Scrape data from a real website
- Clean and structure raw HTML data
- Convert text-based fields into numerical formats
- Generate visualizations for analysis
- Document business-friendly insights

---

## Dataset Information
- **Source:** https://books.toscrape.com/
- **Pages Scraped:** 5
- **Total Records:** ~100 books
- **Fields:** Book Name, Price, Rating, Availability

---

## Technologies Used
- Python
- Requests
- BeautifulSoup4
- LXML
- Pandas
- Matplotlib
- Seaborn

---

## Folder Structure

```
Web_Scraping/
│
├── data/
│   └── books_dataset.csv
│
├── images/
│   ├── price_distribution.png
│   ├── rating_distribution.png
│   ├── availability_chart.png
│   ├── price_vs_rating.png
│   └── top_10_expensive.png
│
├── src/
│   ├── scraper.py
│   └── analysis.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation
```bash
git clone https://github.com/<your-username>/CodeAlpha_WebScraping.git
cd CodeAlpha_WebScraping
pip install -r requirements.txt
```

---

## Usage

### Step 1: Run the Scraper
```bash
python src/scraper.py
```
Generates `data/books_dataset.csv`.

### Step 2: Run the Analysis
```bash
python src/analysis.py
```
Generates 5 visualization charts inside the `images/` folder.

---

## Visualizations
- `price_distribution.png` – How book prices are spread
- `rating_distribution.png` – Most common book ratings
- `availability_chart.png` – Stock availability breakdown
- `price_vs_rating.png` – Relationship between price and rating
- `top_10_expensive.png` – Top 10 highest priced books

---

## Key Insights
1. Total ~100 books scraped from 5 pages
2. Average book price is around £35
3. Prices range from £10 to over £55
4. Most common rating is **One Star**, indicating mixed reviews
5. All books listed are **In Stock**
6. Higher-rated books are NOT always priced higher
7. The most expensive book is over £55
8. Ratings are evenly distributed across 1–5 stars
9. No clear correlation between price and rating
10. The dataset is great for practicing EDA and ML

---

## Future Improvements
- Scrape all 50 pages (~1000 books)
- Add genre and category extraction
- Build a Streamlit dashboard
- Save data to a database (SQLite/PostgreSQL)
- Schedule automatic scraping with cron jobs

---

## Author
**<Your Name>**
Data Analytics Intern @ CodeAlpha
[LinkedIn](https://linkedin.com/in/<your-id>) | [GitHub](https://github.com/<your-username>)
