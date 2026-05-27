import requests
from bs4 import BeautifulSoup
import pandas as pd

# Step 1: Define the website URL from where data needs to be extracted
url = "http://books.toscrape.com/"

# Step 2: Send an HTTP request to the website to fetch the page content
print("Connecting to the website...")
response = requests.get(url)

# Step 3: Parse the raw HTML content into a readable structure using BeautifulSoup
soup = BeautifulSoup(response.text, 'html.parser')

# Step 4: Create empty lists to store the extracted data automatically
all_titles = []
all_prices = []

# Step 5: Find all book elements within the website's HTML structure
books = soup.find_all('article', class_='product_pod')

print("Data extraction (Scraping) process has started...")

# Step 6: Loop through each book to automatically extract the title and price
for book in books:
    title = book.h3.a['title']                         
    price = book.find('p', class_='price_color').text  
    
    all_titles.append(title)                          
    all_prices.append(price)                           

# Step 7: Organize the collected data into a structured dictionary template
data = {
    'Book Title': all_titles,
    'Price': all_prices
}
df = pd.DataFrame(data)

# Step 8: Convert the structured table and save it automatically as a CSV file
df.to_csv('CodeAlpha_Books_Data.csv', index=False)

print("Congratulations!'CodeAlpha_Books_Data.csv' file has been successfully created in your folder!")