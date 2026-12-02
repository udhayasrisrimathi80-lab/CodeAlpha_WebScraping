# CodeAlpha_WebScraping

Web scraping project using Python, requests and BeautifulSoup.
CodeAlpha Data Analytics Internship - Task 1 (Web Scraping).

## Website
books.toscrape.com (a practice website made for learning web scraping)

## What the code does
1. Sends a request to each catalogue page (pages 1 to 50) with `requests`.
2. Parses the HTML with `BeautifulSoup`.
3. Reads each book card and extracts the title, price, star rating and availability.
4. Loops through all 50 pages (pagination) with a short delay of 0.5 seconds between requests, so the server is not overloaded.
5. Saves everything into a CSV file using pandas.

## Output
- 50 pages scraped, 20 books per page
- Total: 1,000 books saved in `scraped_books.csv`
- 5 columns: `title`, `price`, `rating`, `availability`, `page`

Sample rows:

| title | price | rating | availability | page |
|---|---|---|---|---|
| A Light in the Attic | 51.77 | 3 | In stock | 1 |
| Tipping the Velvet | 53.74 | 1 | In stock | 1 |
| Soumission | 50.10 | 1 | In stock | 1 |
| Sharp Objects | 47.82 | 4 | In stock | 1 |
| Sapiens: A Brief History of Humankind | 54.23 | 5 | In stock | 1 |

## Files
- `scraper.py` -
