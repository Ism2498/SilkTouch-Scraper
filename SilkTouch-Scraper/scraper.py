import requests
from bs4 import BeautifulSoup
import csv
import time

BASE_URL = "https://books.toscrape.com/catalogue/"

def get_page(url):
    response = requests.get(url)
    if response.status_code != 200:
        print(f"Something went wrong fetching: {url}")
        return None
    return BeautifulSoup(response.text, "html.parser")

def parse_books(soup):
    books = []
    for article in soup.find_all("article", class_="product_pod"):
        title = article.h3.a["title"]
        price = article.find("p", class_="price_color").text.strip()
        rating_word = article.p["class"][1]  # comes as a word like "Three"
        rating = word_to_number(rating_word)
        availability = article.find("p", class_="instock availability").text.strip()

        books.append({
            "Title": title,
            "Price (GBP)": price.replace("Â", "").replace("£", "£"),
            "Rating (out of 5)": rating,
            "Availability": availability
        })
    return books

def word_to_number(word):
    # the site stores ratings as words for some reason
    mapping = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
    return mapping.get(word, "Unknown")

def get_next_page(soup):
    next_btn = soup.find("li", class_="next")
    if next_btn:
        return BASE_URL + next_btn.a["href"]
    return None

def save_to_csv(data, filename="books.csv"):
    if not data:
        print("No data to save.")
        return
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)
    print(f"Saved {len(data)} books to {filename}")

def scrape(max_pages=5):
    all_books = []
    url = BASE_URL + "page-1.html"
    page_num = 1

    print(f"Scraping up to {max_pages} pages...\n")

    while url and page_num <= max_pages:
        print(f"  Page {page_num}: {url}")
        soup = get_page(url)
        if not soup:
            break

        books = parse_books(soup)
        all_books.extend(books)

        url = get_next_page(soup)
        page_num += 1
        time.sleep(0.5)  # be polite, don't hammer the server

    return all_books

if __name__ == "__main__":
    print("=== Book Scraper ===")
    results = scrape(max_pages=5)

    if results:
        # show a quick preview
        print(f"\nPreview (first 5 results):")
        for book in results[:5]:
            print(f"  {book['Title']} | {book['Price (GBP)']} | {book['Rating (out of 5)']}/5")

        save_to_csv(results)
    else:
        print("Nothing scraped. Check your connection.")
