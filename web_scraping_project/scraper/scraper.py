import requests
import pandas as pd
import time
import os
import sys
from bs4 import BeautifulSoup

# Add current directory to path to import parser
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from parser import BookParser

BASE_URL = "http://books.toscrape.com/"

def scrape_books(limit=50):
    """
    Scrapes books from books.toscrape.com.
    """
    books_data = []
    page = 1
    
    # Create data directory if not exists
    os.makedirs(os.path.join(os.path.dirname(__file__), '../data'), exist_ok=True)

    while len(books_data) < limit:
        url = f"{BASE_URL}catalogue/page-{page}.html" if page > 1 else f"{BASE_URL}index.html"
        print(f"Fetching {url}...")
        
        try:
            response = requests.get(url)
            response.raise_for_status()
            
            # Save raw HTML of the first page
            if page == 1:
                with open(os.path.join(os.path.dirname(__file__), '../data/raw_data.html'), 'w', encoding='utf-8') as f:
                    f.write(response.text)

            soup = BeautifulSoup(response.text, 'html.parser')
            articles = soup.find_all('article', class_='product_pod')

            if not articles:
                print("No more books found.")
                break

            for article in articles:
                if len(books_data) >= limit:
                    break
                
                basic_info = BookParser.parse_book_listing(article)
                if not basic_info:
                    continue

                # Fetch detail page
                # Handle relative URL
                rel_link = basic_info['Product Link']
                # The link in listing is usually like "catalogue/a-light-in-the-attic_1000/index.html" or "a-light-in-the-attic_1000/index.html"
                # We need to construct full URL.
                # On index page: "catalogue/..."
                # On page 2: "../..."
                
                # Simplest way: resolve relative to current page URL or just fix it knowning the structure
                # books.toscrape structure is a bit tricky with relative paths.
                # Let's clean the link.
                if "catalogue/" in rel_link:
                    detail_url = BASE_URL + rel_link
                elif rel_link.startswith("../"):
                     detail_url = BASE_URL + "catalogue/" + rel_link.replace("../", "")
                else:
                    detail_url = BASE_URL + "catalogue/" + rel_link

                # print(f"Fetching details from {detail_url}")
                try:
                    detail_resp = requests.get(detail_url)
                    if detail_resp.status_code == 200:
                        detail_info = BookParser.parse_detail_page(detail_resp.text, BASE_URL)
                        basic_info.update(detail_info)
                except Exception as e:
                    print(f"Failed to fetch details: {e}")

                # Clean data immediately or later? 
                # Requirement says "Cleaning rules... Clean price values... Normalize rating".
                # I'll do it here to have clean data in the list.
                basic_info['Price'] = BookParser.clean_price(basic_info['Price'])
                basic_info['Rating'] = BookParser.normalize_rating(basic_info['Rating'])
                
                # Clean whitespace
                for k, v in basic_info.items():
                    if isinstance(v, str):
                        basic_info[k] = v.strip()

                books_data.append(basic_info)
                try:
                    print(f"Scraped: {basic_info['Title']}")
                except UnicodeEncodeError:
                    print(f"Scraped: {basic_info['Title'].encode('ascii', 'ignore').decode('ascii')}")

            page += 1
            time.sleep(1) # Be polite

        except requests.RequestException as e:
            print(f"Error fetching page {page}: {e}")
            break

    return books_data

def save_data(data):
    """
    Saves data to CSV and JSON.
    """
    df = pd.DataFrame(data)
    
    # Final cleaning check
    # Remove duplicates
    df.drop_duplicates(inplace=True)
    
    # Handle missing values (convert to NaN, though pandas does this mostly)
    # Requirement: "Convert all missing values to NaN"
    # If I have None in list, pandas makes it NaN or None.
    
    # Save
    data_dir = os.path.join(os.path.dirname(__file__), '../data')
    csv_path = os.path.join(data_dir, 'cleaned_data.csv')
    json_path = os.path.join(data_dir, 'cleaned_data.json')
    
    df.to_csv(csv_path, index=False, encoding='utf-8')
    df.to_json(json_path, orient='records', indent=4, force_ascii=False)
    
    print(f"Data saved to {csv_path} and {json_path}")
    print("Cleaning Summary:")
    print(f"- Total records: {len(df)}")
    print(f"- Columns: {list(df.columns)}")
    print("- Removed duplicates")
    print("- Normalized ratings and prices")

if __name__ == "__main__":
    print("Starting scraper...")
    data = scrape_books(limit=60) # Scrape a bit more to ensure 50 valid
    save_data(data)
    print("Scraping completed.")
