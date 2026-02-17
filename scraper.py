import requests
from bs4 import BeautifulSoup
import pandas as pd

def scrape_books():
    url = "http://books.toscrape.com/"
    print(f"📡 Connecting to {url}...")
    
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # Create lists to store our data
    titles = []
    prices = []
    availability = []

    # Find all books on the page
    books = soup.find_all('article', class_='product_pod')

    for book in books:
        # Get Title
        title = book.h3.a['title']
        titles.append(title)
        
        # Get Price
        price = book.find('p', class_='price_color').text
        prices.append(price)
        
        # Get Availability
        stock = book.find('p', class_='instock availability').text.strip()
        availability.append(stock)

    # Convert the data into a clean Table (DataFrame)
    data = {
        'Book Title': titles,
        'Price': prices,
        'In Stock': availability
    }
    
    df = pd.DataFrame(data)

    # Save to a CSV file (Excel compatible)
    df.to_csv('book_data.csv', index=False)
    print("✅ Success! Data saved to 'book_data.csv'.")
    print(df.head()) # Show the first few rows in terminal

scrape_books()