# =====================================================
# Books Dataset - Analysis & Visualization
# CodeAlpha Data Analytics Internship - Task 2
# Author: <Your Name>
# =====================================================

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")
plt.rcParams["figure.figsize"] = (10, 6)

# Setup output folder for charts
IMG_DIR = "images"
os.makedirs(IMG_DIR, exist_ok=True)


# -------- 1. Load Dataset --------
df = pd.read_csv("data/books_dataset.csv", encoding="utf-8-sig")
print("Dataset loaded successfully.")
print("Shape:", df.shape)


# -------- 2. Data Cleaning --------
# Remove currency symbol from Price and convert to float
df["Price_Numeric"] = (
    df["Price"]
    .str.replace("£", "", regex=False)
    .str.replace("Â", "", regex=False)
    .astype(float)
)

# Map ratings (word -> number)
rating_map = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
df["Rating_Numeric"] = df["Rating"].map(rating_map)

print("\nCleaned Dataset Sample:")
print(df.head())

print("\nStatistical Summary:")
print(df[["Price_Numeric", "Rating_Numeric"]].describe())


# -------- 3. Price Distribution --------
plt.figure()
sns.histplot(df["Price_Numeric"], bins=20, kde=True, color="steelblue")
plt.title("Distribution of Book Prices")
plt.xlabel("Price (£)")
plt.ylabel("Number of Books")
plt.savefig(f"{IMG_DIR}/price_distribution.png", bbox_inches="tight")
plt.close()


# -------- 4. Rating Distribution --------
plt.figure()
rating_counts = df["Rating"].value_counts().reindex(
    ["One", "Two", "Three", "Four", "Five"]
)
sns.barplot(x=rating_counts.index, y=rating_counts.values, palette="viridis")
plt.title("Book Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Number of Books")
plt.savefig(f"{IMG_DIR}/rating_distribution.png", bbox_inches="tight")
plt.close()


# -------- 5. Availability --------
plt.figure()
avail_counts = df["Availability"].value_counts()
plt.pie(
    avail_counts.values,
    labels=avail_counts.index,
    autopct="%1.1f%%",
    colors=sns.color_palette("Set2"),
)
plt.title("Book Availability")
plt.savefig(f"{IMG_DIR}/availability_chart.png", bbox_inches="tight")
plt.close()


# -------- 6. Price vs Rating --------
plt.figure()
sns.boxplot(x="Rating_Numeric", y="Price_Numeric", data=df, palette="magma")
plt.title("Price vs Rating")
plt.xlabel("Rating (Stars)")
plt.ylabel("Price (£)")
plt.savefig(f"{IMG_DIR}/price_vs_rating.png", bbox_inches="tight")
plt.close()


# -------- 7. Top 10 Most Expensive Books --------
top_10 = df.nlargest(10, "Price_Numeric")[["Book Name", "Price_Numeric"]]
print("\nTop 10 Most Expensive Books:")
print(top_10)

plt.figure(figsize=(12, 6))
sns.barplot(
    x="Price_Numeric",
    y="Book Name",
    data=top_10,
    palette="rocket",
)
plt.title("Top 10 Most Expensive Books")
plt.xlabel("Price (£)")
plt.ylabel("Book Name")
plt.savefig(f"{IMG_DIR}/top_10_expensive.png", bbox_inches="tight")
plt.close()


# -------- 8. Key Insights --------
print("\n========== KEY INSIGHTS ==========")
print(f"Total Books Scraped     : {len(df)}")
print(f"Average Price           : £{df['Price_Numeric'].mean():.2f}")
print(f"Minimum Price           : £{df['Price_Numeric'].min():.2f}")
print(f"Maximum Price           : £{df['Price_Numeric'].max():.2f}")
print(f"Most Common Rating      : {df['Rating'].mode()[0]}")
print(f"Books In Stock          : {(df['Availability'] == 'In stock').sum()}")
print("==================================")

print("\nAnalysis completed. All charts saved in 'images/' folder.")
