import requests
from bs4 import BeautifulSoup
import pandas as pd
import os
import datetime
import time

def run_scraper():
    url = 'http://books.toscrape.com/'
    file_path = 'data/books_data.csv'
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    try:
        print(f"Scraping started at: {datetime.datetime.now()}")
        
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.content, 'html.parser')
        
        books = []
        articles = soup.find_all('article', class_='product_pod')

        for article in articles:
            title = article.h3.a['title']
            price = article.find('p', class_='price_color').text
            stock = article.find('p', class_='instock availability').text.strip()

            books.append({
                'Title': title,
                'Price': price,
                'Stock': stock
            })

        # Create DataFrame
        df = pd.DataFrame(books)

        # Add current date and time
        df['Date'] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Check if folder exists
        if not os.path.exists('data'):
            os.makedirs('data')

        # Save data in append mode
        file_exists = os.path.isfile(file_path)

        df.to_csv(
            file_path,
            mode='a',
            index=False,
            header=not file_exists
        )

        print(f"Success! Data for {len(books)} books has been saved.")

    except Exception as e:
        print(f"An error occurred: {e}")


# Main Automation Loop
if __name__ == "__main__":
    print("Scraper automation has started...")

    while True:
        run_scraper()

        # Wait for 24 hours (86400 seconds)
        print("Next update will happen after 24 hours. Keep the terminal open.")

        time.sleep(86400)