import requests
from bs4 import BeautifulSoup

# Website URL
url = "https://books.toscrape.com/"

# Send request to the website
response = requests.get(url)

# Check if request was successful
if response.status_code == 200:

    # Parse HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # Find all books
    books = soup.find_all("article", class_="product_pod")

    # Extract information
    for book in books:
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text

        print("Book:", title)
        print("Price:", price)
        print("-" * 30)

else:
    print("Failed to access the website")