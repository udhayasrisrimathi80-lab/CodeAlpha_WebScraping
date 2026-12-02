import time
import requests
import pandas as pd
from bs4 import BeautifulSoup

BASE = "https://books.toscrape.com/catalogue/page-{}.html"
RATINGS = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}

books = []

for page in range(1, 51):
    url = BASE.format(page)
    response = requests.get(url, timeout=15)
    response.encoding = "utf-8"

    if response.status_code != 200:
        print("Page", page, "failed:", response.status_code)
        continue

    soup = BeautifulSoup(response.text, "html.parser")

    for item in soup.find_all("article", class_="product_pod"):
        title = item.h3.a["title"]
        price = float(item.find("p", class_="price_color").text.replace("£", "").replace("Â", ""))
        rating_word = item.find("p", class_="star-rating")["class"][1]
        stock = item.find("p", class_="instock").text.strip()
        books.append({
            "title": title,
            "price": price,
            "rating": RATINGS[rating_word],
            "availability": stock,
            "page": page,
        })

    print("Page", page, "done, total books:", len(books))
    time.sleep(0.5)

df = pd.DataFrame(books)
df.to_csv("scraped_books.csv", index=False)
print("\nSaved", len(df), "books to scraped_books.csv")
print(df.head())