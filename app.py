from flask import Flask, render_template, request
from scraper import get_books

app = Flask(__name__)

@app.route("/")
def home():

    books = get_books()

    search = request.args.get("search", "")

    if search:
        books = [
            book for book in books
            if search.lower() in book["title"].lower()
        ]

    return render_template(
        "index.html",
        books=books,
        search=search
    )

@app.route("/book/<int:id>")
def detail(id):

    books = get_books()

    if id >= len(books):
        return "Kitap bulunamadı."

    book = books[id]

    return render_template("detail.html", book=book)

if __name__ == "__main__":
    app.run(debug=True)