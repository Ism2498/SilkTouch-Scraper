# Book Scraper

A Python script that scrapes book data from [books.toscrape.com](https://books.toscrape.com) and saves it to a CSV file.

Built this to practice web scraping properly — handling pagination, cleaning messy data, and saving output in a usable format.

---

## What it does

- Scrapes book titles, prices, star ratings, and availability
- Goes through multiple pages automatically (you control how many)
- Cleans up the data as it goes (ratings are stored as words on the site for some reason, converts them to numbers)
- Saves everything to `books.csv`
- Prints a preview in the terminal so you can see it's working

---

## How to run it

**1. Install dependencies**
```bash
pip install requests beautifulsoup4
```

**2. Run the script**
```bash
python scraper.py
```

By default it scrapes 5 pages (~100 books). To change that, edit this line at the bottom of the file:
```python
results = scrape(max_pages=5)  # change 5 to however many you want
```

The site has 50 pages total if you want everything.

---

## Output

A file called `books.csv` with columns:

| Title | Price (GBP) | Rating (out of 5) | Availability |
|-------|-------------|-------------------|--------------|
| A Light in the Attic | £51.77 | 3 | In stock |
| Tipping the Velvet | £53.74 | 1 | In stock |
| ... | ... | ... | ... |

---

## Stack

- `requests` — fetching the pages
- `beautifulsoup4` — parsing the HTML
- `csv` — saving the output
- `time` — small delay between requests so we're not hammering the server

---

## What I learned

- How HTML is structured and how to navigate it with BeautifulSoup
- Handling pagination (finding the "next" button and following it)
- Cleaning data that comes in weird formats before saving it
- Basic error handling so the script doesn't just crash silently
