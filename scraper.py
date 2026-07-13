import requests
from bs4 import BeautifulSoup

def get_books():

    url = "https://books.toscrape.com"

    response = requests.get(url)
    response.encoding = "utf-8"

    soup = BeautifulSoup(response.text, "lxml")

    books = soup.find_all("article")

    ratings = {
        "One": "⭐",
        "Two": "⭐⭐",
        "Three": "⭐⭐⭐",
        "Four": "⭐⭐⭐⭐",
        "Five": "⭐⭐⭐⭐⭐"
    }

    books_data = []

    for i, book in enumerate(books):

        title = book.h3.a["title"]

        price = book.find("p", class_="price_color").text

        rating_text = book.find("p", class_="star-rating")["class"][1]

        rating = ratings[rating_text]

        image = "https://books.toscrape.com/" + book.find("img")["src"]

        books_data.append({
            "id": i,
            "title": title,
            "price": price,
            "rating": rating,
            "image": image
        })

    return books_data